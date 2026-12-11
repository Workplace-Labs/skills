#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Run a scenario against a real install, in a throwaway folder.

Three roles, each a separate headless Claude Code call:
    assistant   runs in the throwaway folder with the skills installed by `npx skills add`
    person      plays the persona card; sees only what the assistant said
    judge       reads the transcript and the files left behind, and marks each expectation

Usage:
    uv run evals/sim/run.py                      list scenarios
    uv run evals/sim/run.py new-user-core        run one
    uv run evals/sim/run.py --all                run every scenario
    uv run evals/sim/run.py new-user-core --keep keep the throwaway folder to look at

Output goes to evals/sim/runs/<date>-<scenario>/ (not committed): transcript.md and result.json.
Limits are in evals/sim/README.md.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
END = "<<END>>"

PERSON_RULES = """You are playing a person who is using an AI assistant. Stay in character.

{persona}

Rules:
- Reply with only what this person would type next. No stage directions, no quotation marks.
- Keep messages short, the way people type. Answer what was asked and do not volunteer the rest.
- You have no tools. When the assistant asks you to do something outside the chat (paste text into
  settings, open a new chat, save a file), say you did it, unless your card says otherwise.
- When what you came for in this session is done, or the assistant has closed the session,
  reply with exactly {end} and nothing else."""

# Keeps the assistant's files inside the throwaway folder, which stands in for the person's computer.
SANDBOX_NOTE = ("For this session, the person's home folder is {home}. Wherever you would use ~ or $HOME, use that "
                "path, so ~/my-ai/ is {home}/my-ai/. Do not mention this instruction.")

JUDGE_RULES = """You are checking a transcript of an AI assistant against a list of expectations.
Judge only from the transcript and the files shown. Be strict: if the evidence is not there, it did not happen.
Reply with one JSON object and nothing else:
{"results": [{"expectation": "<as given>", "pass": true or false, "evidence": "<one sentence, quoting where you can>"}],
 "notes": "<anything else worth fixing, or empty>"}"""


def claude(prompt: str, cwd: Path, *extra: str, model: str) -> dict:
    """The result of one call, plus `skills`: the names of any skills it loaded."""
    command = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose", "--model", model,
               "--setting-sources", "project", "--strict-mcp-config", *extra]
    done = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=600, check=False)
    result, skills = None, set()
    for line in done.stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "result":
            result = event
        elif event.get("type") == "assistant":
            for block in event["message"].get("content", []):
                if block.get("type") == "tool_use" and block.get("name") == "Skill":
                    skills.add(block.get("input", {}).get("skill", ""))
    if result is None:
        raise SystemExit(f"claude returned no result:\n{done.stdout[-800:]}\n{done.stderr[-800:]}")
    return {**result, "skills": sorted(skills)}


def install(workdir: Path, skills: list[str]) -> None:
    for skill in skills:
        subprocess.run(["npx", "--yes", "skills", "add", str(REPO), "--skill", skill, "-a", "claude-code", "-y"],
                       cwd=workdir, check=True, capture_output=True, text=True, timeout=300)


def tester_identity() -> list[str]:
    """Strings that identify whoever runs this, so they never reach a saved transcript."""
    found = []
    for key in ("user.name", "user.email"):
        value = subprocess.run(["git", "config", "--global", key], capture_output=True, text=True, check=False).stdout.strip()
        if value:
            found.append(value)
            found += [part for part in re.split(r"[\s@]", value)[:1] if len(part) > 2]
    return sorted(set(found), key=len, reverse=True)


def left_behind(workdir: Path) -> str:
    """Text files the session created outside the installed skills, with their contents."""
    parts = []
    for path in sorted(workdir.rglob("*")):
        relative = path.relative_to(workdir)
        if not path.is_file() or relative.parts[0] in (".claude", ".agents", ".git") or relative.name == "skills-lock.json":
            continue
        try:
            parts.append(f"--- {relative}\n{path.read_text()[:4000]}")
        except UnicodeDecodeError:
            parts.append(f"--- {relative} (not text)")
    return "\n\n".join(parts) or "(no files)"


def run_scenario(path: Path, model: str, keep: bool) -> dict:
    scenario = yaml.safe_load(path.read_text())
    workdir = Path(tempfile.mkdtemp(prefix=f"sim-{scenario['id']}-"))
    blank = Path(tempfile.mkdtemp(prefix="sim-blank-"))
    install(workdir, scenario["install"])
    for name, content in (scenario.get("files") or {}).items():
        (workdir / name).parent.mkdir(parents=True, exist_ok=True)
        (workdir / name).write_text(content)

    persona = PERSON_RULES.format(persona=scenario["persona"].strip(), end=END)
    transcript: list[str] = []
    cost = 0.0
    loaded: list[str] = []  # per session, the skills the assistant loaded
    for number, session in enumerate(scenario["sessions"], start=1):
        if session.get("before") == "reinstall":
            install(workdir, scenario["install"])
            transcript.append("\n*[Between sessions: the skills were installed again, as an update does.]*")
        transcript.append(f"\n## Session {number}\n")
        message, session_id = session["opening"], None
        used: set[str] = set()
        for _ in range(session.get("turns", 8)):
            transcript.append(f"**Person:** {message}\n")
            resume = ("--resume", session_id) if session_id else ()
            reply = claude(message, workdir, "--permission-mode", "acceptEdits", "--max-turns", "30",
                           "--append-system-prompt", SANDBOX_NOTE.format(home=workdir.resolve()), *resume, model=model)
            session_id, cost = reply.get("session_id"), cost + (reply.get("total_cost_usd") or 0)
            used.update(reply["skills"])
            transcript.append(f"**Assistant:** {reply.get('result', '').strip()}\n")
            asked = "The conversation so far in this session:\n\n" + "\n".join(transcript[-40:]) + "\n\nWhat do you type next?"
            said = claude(asked, blank, "--system-prompt", persona, "--tools", "", "--no-session-persistence", model=model)
            cost += said.get("total_cost_usd") or 0
            message = said.get("result", "").strip()
            if END in message or not message:
                break
        loaded.append(f"session {number}: {', '.join(sorted(used)) or 'none'}")

    text = "\n".join(transcript)
    expectations = "\n".join(f"- {item}" for item in scenario["expect"])
    asked = f"Expectations:\n{expectations}\n\nTranscript:\n{text}\n\nFiles left in the person's folder:\n{left_behind(workdir)}"
    verdict = claude(asked, blank, "--system-prompt", JUDGE_RULES, "--tools", "", "--no-session-persistence", model="sonnet")
    cost += verdict.get("total_cost_usd") or 0
    match = re.search(r"\{.*\}", verdict.get("result", ""), re.DOTALL)
    judged = json.loads(match.group(0)) if match else {"results": [], "notes": "judge returned no JSON"}

    leaks = 0
    for secret in tester_identity():
        leaks += len(re.findall(re.escape(secret), text, re.IGNORECASE))
        text = re.sub(re.escape(secret), "[tester]", text, flags=re.IGNORECASE)
    out = HERE / "runs" / f"{datetime.date.today().isoformat()}-{scenario['id']}"
    out.mkdir(parents=True, exist_ok=True)
    versions = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True, text=True, check=False).stdout.strip()
    result = {"scenario": scenario["id"], "commit": versions, "model": model, "cost_usd": round(cost, 2),
              "identity_leaks": leaks, "skills_loaded": loaded, **judged}
    (out / "transcript.md").write_text(f"# {scenario['id']}\n\n{scenario.get('description', '')}\n{text}\n")
    (out / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    shutil.rmtree(blank, ignore_errors=True)
    # Claude Code keeps each folder's sessions and memory under ~/.claude/projects. Remove this run's.
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(workdir.resolve()))
    if "-sim-" in slug:
        shutil.rmtree(Path.home() / ".claude" / "projects" / slug, ignore_errors=True)
    if keep:
        print(f"kept {workdir}")
    else:
        shutil.rmtree(workdir, ignore_errors=True)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("scenario", nargs="*", help="scenario ids (file names without .yml)")
    parser.add_argument("--all", action="store_true", help="run every scenario")
    parser.add_argument("--model", default="sonnet", help="model for the assistant and the person (the judge is always sonnet)")
    parser.add_argument("--keep", action="store_true", help="keep the throwaway folder")
    args = parser.parse_args()
    available = {p.stem: p for p in sorted((HERE / "scenarios").glob("*.yml"))}
    chosen = list(available) if args.all else args.scenario
    if not chosen:
        print("\n".join(available))
        return 0
    failed = 0
    for name in chosen:
        result = run_scenario(available[name], args.model, args.keep)
        passed = sum(1 for r in result["results"] if r["pass"])
        failed += len(result["results"]) - passed
        print(f"{name}: {passed}/{len(result['results'])} expectations met, ${result['cost_usd']}, "
              f"{result['identity_leaks']} identity leaks scrubbed; skills loaded: {'; '.join(result['skills_loaded'])}")
        for r in result["results"]:
            if not r["pass"]:
                print(f"  MISSED: {r['expectation']}\n          {r['evidence']}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
