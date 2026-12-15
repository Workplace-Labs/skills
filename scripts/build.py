#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Validate the library, then generate everything derived from it.

Canonical sources (edit these):
    skills/<name>/SKILL.md          installable skills
    blueprints/<id>/BLUEPRINT.md    guided experiences Pip facilitates
    <either>/RESEARCH.md            optional: what informed the resource and how it was checked
    packs/<id>.md                   cards for skill packs and prompt kits Pip may recommend
    packs/<id>.json                 the prompts themselves, for our own kits (copied from Keypop
                                    by scripts/sync_prompts.py)

Generated outputs (never edit by hand):
    catalog.json                    the one list of skills, blueprints and packs
    skills/pip-mentor/catalog.json      the copy Pip carries when he cannot fetch
    skills/pip-mentor/blueprints/       the blueprints Pip carries when he cannot fetch
    skills/pip-mentor/library/          the other skills Pip carries, with SKILL.md renamed
                                    to SKILL.source.md so installers do not find them
    skills/pip-mentor/packs/            the pack cards and prompts Pip carries
    docs/library.md                 the library as a page for people: Core first, then the rest
    dist/<name>.zip                 upload packages, SKILL.md at the top (only with --zip)
    dist/<name>-plugin.zip          the same skill as a plugin, for ChatGPT and Claude (only with --zip)

Usage:
    uv run scripts/build.py            validate and regenerate
    uv run scripts/build.py --check    validate and fail if generated files are stale
    uv run scripts/build.py --zip      also write both ZIPs for every skill
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml

REPOSITORY = "https://github.com/Workplace-Labs/skills"
RAW_BASE = "https://raw.githubusercontent.com/Workplace-Labs/skills/main"
DOWNLOAD_URL = REPOSITORY + "/releases/latest/download/{name}.zip"
PLUGIN_DOWNLOAD_URL = REPOSITORY + "/releases/latest/download/{name}-plugin.zip"

MARKETPLACE_NAME = "workplace-labs"
MARKETPLACE_FILE = Path(".claude-plugin") / "marketplace.json"
PUBLISHER_URL = "https://workplacelabs.io"

PIP_SKILL = "pip-mentor"
BUNDLED_SKILL_FILE = "SKILL.source.md"
BUNDLE_FOLDERS = ("blueprints", "library", "packs")
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
MAX_SUMMARY = 200  # the plugin listing's text; claude.ai rejects or warns above 500
MAX_SKILL_LINES = 500
BLUEPRINT_HEADINGS = ("## Outcome", "## When it fits", "## Facilitation", "## Done when", "## Never")
ZIP_TIMESTAMP = (2026, 1, 1, 0, 0, 0)
RESEARCH_HEADINGS = ("## Sources", "## Validation")
EVALUATED_VALUES = ("none", "simulated", "piloted")
PACK_HEADINGS = ("## What you get", "## Recommend when", "## Skip when", "## Watch out", "## Start with")
PACK_KINDS = ("skills", "prompts")
PACK_VERDICTS = ("recommend", "with-care", "reference-only")
MAX_PACK_LINES = 30  # a card is read into the conversation, so it stays short
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Tags every skill and blueprint carries. Pip uses them to choose what to suggest next.
LIBRARY_FILE = Path("docs") / "library.md"

# The one place the tag vocabulary is defined. It is copied into catalog.json as `tags`,
# which is where Pip and docs/library.md read it. To add a value, add it here.
# `roles` has no fixed list: use `everyone` or any short role name.
TAGS = {
    "tier": {
        "meaning": "Where it sits in the library.",
        "values": {
            "core": "What everyone sets up, in order: Pip, personalization, Sidekick.",
            "library": "Everything else, chosen to fit the person.",
        },
    },
    "roles": {
        "meaning": "Who it is for: `everyone`, or one or more role names such as `hr` or `hiring-manager`.",
    },
    "fluency": {
        "meaning": "The Workplace Labs AI Fluency Level at which this is a good next step.",
        "source": "https://docs.workplacelabs.io/doc/ai-fluency-levels-iDgbnCh7Wd",
        "values": {
            "understand": "Unsure what AI can do.",
            "use": "Uses AI for drafts and summaries, starting from scratch each time.",
            "guide": "Gives context, asks for options, pushes back on answers.",
            "integrate": "Has reusable prompts, assistants or skills, and thinks in workflows.",
            "expand": "Uses AI to take on harder work and improve their judgment.",
        },
    },
    "modes": {
        "meaning": "Which of the Three Ways to Work with AI it supports.",
        "source": "https://docs.workplacelabs.io/doc/three-ways-to-work-with-ai-a-framework-for-hr-professionals-LuJKXLM3mm",
        "values": {
            "delegation": "AI does it for me.",
            "collaboration": "AI does it with me.",
            "preparation": "AI helps me prepare and get better.",
        },
    },
}


class LibraryError(Exception):
    """One or more problems in the canonical sources."""


def read_frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise LibraryError(f"{path}: missing YAML frontmatter")
    try:
        _, raw, body = text.split("---\n", 2)
    except ValueError:
        raise LibraryError(f"{path}: frontmatter is not closed with ---") from None
    data = yaml.safe_load(raw)
    if not isinstance(data, dict):
        raise LibraryError(f"{path}: frontmatter must be a mapping")
    return data, body


def check_id(value: object, folder: Path, problems: list[str]) -> None:
    if not isinstance(value, str) or not NAME_PATTERN.match(value) or len(value) > MAX_NAME:
        problems.append(f"{folder}: id {value!r} must be lowercase letters, numbers and single hyphens")
    elif value != folder.name:
        problems.append(f"{folder}: id {value!r} must match the folder name")


def check_description(value: object, folder: Path, problems: list[str]) -> None:
    if not isinstance(value, str) or not value.strip():
        problems.append(f"{folder}: description is required")
    elif len(value) > MAX_DESCRIPTION:
        problems.append(f"{folder}: description is {len(value)} characters, limit is {MAX_DESCRIPTION}")


def as_list(value: object) -> list[str]:
    """A YAML list, or the comma-separated string that skill metadata requires."""
    if isinstance(value, str):
        return [item.strip() for item in value.split(",") if item.strip()]
    if isinstance(value, list):
        return [str(item) for item in value]
    return []


def load_tags(source: dict, where: Path, problems: list[str]) -> dict:
    """tier, roles, fluency and modes: required on every skill and blueprint."""
    tier = source.get("tier")
    if tier not in TAGS["tier"]["values"]:
        problems.append(f"{where}: tier must be one of {', '.join(TAGS['tier']['values'])}")
    return {"tier": tier, **load_fit_tags(source, where, problems)}


def load_fit_tags(source: dict, where: Path, problems: list[str]) -> dict:
    """roles, fluency and modes: who something suits. Packs carry these and no tier."""
    fluency = source.get("fluency")
    roles, modes = as_list(source.get("roles")), as_list(source.get("modes"))
    for label, values in (("fluency", [fluency]), ("modes", modes)):
        allowed = TAGS[label]["values"]
        if not values or any(v not in allowed for v in values):
            problems.append(f"{where}: {label} must be one of {', '.join(allowed)}")
    if not roles or not all(NAME_PATTERN.match(role) for role in roles):
        problems.append(f"{where}: roles must list `everyone` or one or more role names")
    return {"roles": roles, "fluency": fluency, "modes": modes}


def load_research(folder: Path, root: Path, problems: list[str]) -> dict | None:
    """Catalog entry for a resource's RESEARCH.md, or None when it has none.

    The three quality labels are independent. "evaluated" describes testing of
    this resource itself, never the research it draws on.
    """
    research_file = folder / "RESEARCH.md"
    if not research_file.exists():
        return None
    meta, body = read_frontmatter(research_file)
    for key in ("research_informed", "practitioner_informed"):
        if not isinstance(meta.get(key), bool):
            problems.append(f"{research_file}: {key} must be true or false")
    if meta.get("evaluated") not in EVALUATED_VALUES:
        problems.append(f"{research_file}: evaluated must be one of {', '.join(EVALUATED_VALUES)}")
    for heading in RESEARCH_HEADINGS:
        if f"\n{heading}\n" not in body:
            problems.append(f"{research_file}: missing section {heading!r}")
    relative = research_file.relative_to(root).as_posix()
    return {
        "path": relative,
        "url": f"{RAW_BASE}/{relative}",
        "research_informed": meta.get("research_informed"),
        "practitioner_informed": meta.get("practitioner_informed"),
        "evaluated": meta.get("evaluated"),
    }


def load_skills(root: Path, problems: list[str]) -> list[dict]:
    skills = []
    for folder in sorted(p for p in (root / "skills").iterdir() if p.is_dir()):
        skill_file = folder / "SKILL.md"
        if not skill_file.exists():
            problems.append(f"{folder}: no SKILL.md")
            continue
        for nested in folder.rglob("SKILL.md"):
            if nested != skill_file:
                problems.append(f"{nested}: a skill folder may hold only one SKILL.md (installers would find a second skill)")
        meta, body = read_frontmatter(skill_file)
        check_id(meta.get("name"), folder, problems)
        check_description(meta.get("description"), folder, problems)
        lines = skill_file.read_text(encoding="utf-8").count("\n")
        if lines > MAX_SKILL_LINES:
            problems.append(f"{skill_file}: {lines} lines, keep it under {MAX_SKILL_LINES} and move detail to references/")
        extra = meta.get("metadata") or {}
        if not all(isinstance(v, str) for v in extra.values()):
            problems.append(f"{skill_file}: metadata values must be strings")
        for key in ("title", "summary", "author", "version"):
            if not extra.get(key):
                problems.append(f"{skill_file}: metadata.{key} is required")
        summary = str(extra.get("summary", ""))
        if len(summary) > MAX_SUMMARY:
            problems.append(f"{skill_file}: metadata.summary is {len(summary)} characters, limit is {MAX_SUMMARY}")
        author_url = extra.get("author-url", "")
        if author_url and not author_url.startswith("https://"):
            problems.append(f"{skill_file}: metadata.author-url must start with https://")
        name = folder.name
        skills.append(
            {
                "id": name,
                "name": extra.get("title", name),
                "description": " ".join(str(meta.get("description", "")).split()),
                "summary": summary,
                "version": extra.get("version", ""),
                "author": extra.get("author", ""),
                "author_url": author_url,
                **load_tags(extra, skill_file, problems),
                "path": f"skills/{name}",
                "source_url": f"{REPOSITORY}/tree/main/skills/{name}",
                "download_url": DOWNLOAD_URL.format(name=name),
                "plugin_download_url": PLUGIN_DOWNLOAD_URL.format(name=name),
                "research": load_research(folder, root, problems),
            }
        )
    return skills


def load_bundle_assets(folder: Path, assets: object, problems: list[str]) -> list[str]:
    """Validate an explicit list of blueprint companion files."""
    if not isinstance(assets, list):
        problems.append(f"{folder}: bundle-assets must be a list of reference file paths")
        return []
    selected = []
    for entry in assets:
        path = Path(entry) if isinstance(entry, str) else Path()
        source = folder / path
        if (
            len(path.parts) < 2
            or path.parts[0] != "references"
            or ".." in path.parts
            or path.as_posix() != entry
            or not source.is_file()
            or source.resolve() != folder.resolve() / path
            or entry in selected
        ):
            problems.append(f"{folder}: invalid or duplicate bundle asset {entry!r}")
        else:
            selected.append(entry)
    return sorted(selected)


def load_blueprints(root: Path, skill_ids: set[str], problems: list[str]) -> list[dict]:
    base = root / "blueprints"
    for stray in base.rglob("SKILL.md"):
        problems.append(f"{stray}: a blueprint folder must never contain SKILL.md (installers would treat it as a skill)")
    blueprints = []
    for folder in sorted(p for p in base.iterdir() if p.is_dir()):
        blueprint_file = folder / "BLUEPRINT.md"
        if not blueprint_file.exists():
            problems.append(f"{folder}: no BLUEPRINT.md")
            continue
        meta, body = read_frontmatter(blueprint_file)
        check_id(meta.get("id"), folder, problems)
        check_description(meta.get("description"), folder, problems)
        for key in ("name", "outcome"):
            if not isinstance(meta.get(key), str) or not meta[key].strip():
                problems.append(f"{blueprint_file}: {key} is required")
        for heading in BLUEPRINT_HEADINGS:
            if f"\n{heading}\n" not in body:
                problems.append(f"{blueprint_file}: missing section {heading!r}")
        installs = meta.get("installs") or []
        for skill in installs:
            if skill not in skill_ids:
                problems.append(f"{blueprint_file}: installs unknown skill {skill!r}")
        blueprints.append(
            {
                "id": folder.name,
                "name": meta.get("name", ""),
                "description": " ".join(str(meta.get("description", "")).split()),
                "outcome": " ".join(str(meta.get("outcome", "")).split()),
                **load_tags(meta, blueprint_file, problems),
                "prerequisites": list(meta.get("prerequisites") or []),
                **(
                    {"bundle_assets": load_bundle_assets(folder, meta["bundle-assets"], problems)}
                    if "bundle-assets" in meta
                    else {}
                ),
                "installs": list(installs),
                "path": f"blueprints/{folder.name}/BLUEPRINT.md",
                "url": f"{RAW_BASE}/blueprints/{folder.name}/BLUEPRINT.md",
                "research": load_research(folder, root, problems),
            }
        )
    by_id = {b["id"]: b for b in blueprints}
    for blueprint in blueprints:
        for needed in blueprint["prerequisites"]:
            if needed not in by_id:
                problems.append(f"blueprints/{blueprint['id']}: prerequisite {needed!r} is not a blueprint")
            elif blueprint["tier"] == "core" and by_id[needed]["tier"] != "core":
                problems.append(f"blueprints/{blueprint['id']}: a core blueprint cannot need {needed!r}, which is not core")
    return in_pathway_order(blueprints, problems)


def in_pathway_order(blueprints: list[dict], problems: list[str]) -> list[dict]:
    """Core first, and every blueprint after the ones it needs. Ties keep id order."""
    ordered: list[dict] = []
    placed: set[str] = set()
    waiting = sorted(blueprints, key=lambda b: (b["tier"] != "core", b["id"]))
    known = {b["id"] for b in blueprints}
    while waiting:
        ready = [b for b in waiting if all(n in placed or n not in known for n in b["prerequisites"])]
        if not ready:
            problems.append("blueprints: prerequisites form a loop: " + ", ".join(b["id"] for b in waiting))
            return ordered + waiting
        ordered.append(ready[0])
        placed.add(ready[0]["id"])
        waiting.remove(ready[0])
    return ordered


def load_packs(root: Path, problems: list[str]) -> list[dict]:
    """Skill packs and prompt kits from elsewhere, or from our other repositories."""
    base = root / "packs"
    for stray in base.glob("*.json"):
        if not stray.with_suffix(".md").exists():
            problems.append(f"{stray}: prompts without a card ({stray.stem}.md)")
    packs = []
    for card in sorted(base.glob("*.md")):
        meta, body = read_frontmatter(card)
        pack_id = card.stem
        if meta.get("id") != pack_id or not NAME_PATTERN.match(pack_id):
            problems.append(f"{card}: id must be lowercase with hyphens and match the file name")
        for key in ("name", "summary", "by", "license"):
            if not isinstance(meta.get(key), str) or not meta[key].strip():
                problems.append(f"{card}: {key} is required")
        summary = " ".join(str(meta.get("summary", "")).split())
        if len(summary) > MAX_SUMMARY:
            problems.append(f"{card}: summary is {len(summary)} characters, limit is {MAX_SUMMARY}")
        if not str(meta.get("url", "")).startswith("https://"):
            problems.append(f"{card}: url must start with https://")
        for key, allowed in (("kind", PACK_KINDS), ("verdict", PACK_VERDICTS)):
            if meta.get(key) not in allowed:
                problems.append(f"{card}: {key} must be one of {', '.join(allowed)}")
        reviewed = str(meta.get("reviewed", ""))
        if not DATE_PATTERN.match(reviewed):
            problems.append(f"{card}: reviewed must be a date, YYYY-MM-DD")
        for heading in PACK_HEADINGS:
            if f"\n{heading}\n" not in body:
                problems.append(f"{card}: missing section {heading!r}")
        lines = sum(1 for line in body.splitlines() if line.strip())
        if lines > MAX_PACK_LINES:
            problems.append(f"{card}: {lines} lines of text, keep it to {MAX_PACK_LINES}")
        prompts = card.with_suffix(".json")
        packs.append(
            {
                "id": pack_id,
                "name": meta.get("name", ""),
                "kind": meta.get("kind"),
                "summary": summary,
                "by": meta.get("by", ""),
                "url": meta.get("url", ""),
                "license": meta.get("license", ""),
                **load_fit_tags(meta, card, problems),
                "verdict": meta.get("verdict"),
                "reviewed": reviewed,
                "card": f"packs/{pack_id}.md",
                "prompts": f"packs/{pack_id}.json" if prompts.exists() else None,
            }
        )
    return packs


def build_catalog(root: Path) -> dict:
    problems: list[str] = []
    skills = load_skills(root, problems)
    blueprints = load_blueprints(root, {s["id"] for s in skills}, problems)
    packs = load_packs(root, problems)
    if problems:
        raise LibraryError("\n".join(problems))
    return {
        "schema": 1,
        "publisher": "Workplace Labs",
        "repository": REPOSITORY,
        "catalog_url": f"{RAW_BASE}/catalog.json",
        "tags": TAGS,
        "skills": skills,
        "blueprints": blueprints,
        "packs": packs,
    }


def plugin_info(skill: dict) -> dict:
    """What a plugin says about itself, in a marketplace entry or a plugin.json."""
    author = {"name": skill["author"]}
    if skill.get("author_url"):
        author["url"] = skill["author_url"]
    return {
        "name": skill["id"],
        "description": skill["summary"],
        "version": skill["version"],
        "author": author,
        "license": "Apache-2.0",
    }


def build_marketplace(catalog: dict) -> dict:
    """The repository as a plugin marketplace: one plugin per skill, so each installs by itself.

    Every plugin's source is the repository root, and its `skills` list names the one
    folder to load. The repository has no plugin.json, so each entry is its plugin's manifest,
    and says so with `strict: false`.
    """
    plugins = []
    for skill in sorted(catalog["skills"], key=lambda s: (s["id"] != PIP_SKILL, s["id"])):
        plugins.append({
            **plugin_info(skill),
            "source": "./",
            "strict": False,  # claude.ai rejects an entry without plugin.json unless this is set
            "skills": [f"./{skill['path']}"],
        })
    return {
        "name": MARKETPLACE_NAME,
        "owner": {"name": catalog["publisher"], "url": PUBLISHER_URL},
        "description": "Pip, the personal AI toolkit mentor, and the skills he helps people adopt.",
        "plugins": plugins,
    }


def tag_note(tag: str) -> str:
    """One line for people: what a tag means, its values, and the guide it comes from."""
    entry = TAGS[tag]
    values = " ".join(f"**{name}:** {note}" for name, note in entry["values"].items())
    return f"{entry['meaning']} {values} [Read the guide]({entry['source']})."


def build_library_page(catalog: dict) -> str:
    """The library for people to read: what everyone sets up first, then the rest."""
    names = {b["id"]: b["name"] for b in catalog["blueprints"]}
    skills = {s["id"]: s for s in catalog["skills"]}

    def tags(item: dict) -> str:
        return f"{', '.join(item['roles'])} | {item['fluency']} | {', '.join(item['modes'])}"

    lines = [
        "# The library",
        "",
        "Generated from `catalog.json` by `scripts/build.py`. Do not edit by hand.",
        "",
        "## Core: what everyone sets up",
        "",
        "Do these first, in this order. Pip leads each session.",
        "",
        "1. **Install Pip.** See the [README](../README.md#get-pip).",
    ]
    core = [b for b in catalog["blueprints"] if b["tier"] == "core"]
    for number, blueprint in enumerate(core, start=2):
        lines.append(f"{number}. **{blueprint['name']}.** {blueprint['outcome']}")
    lines += [
        "",
        "## Library: pick what fits your work",
        "",
        "A session is a guided activity Pip leads toward a specific outcome. "
        "A skill is a reusable capability you can install in your AI assistant. "
        "Some sessions help you install and use a skill. You can also install a skill directly.",
        "",
        "Use **For** to find resources designed for your role or for everyone. "
        "**Fluency** describes how you work with AI and helps you choose a useful next step. "
        "**Prior sessions** lists any sessions to complete first. "
        "Read the session for technical or access requirements.",
        "",
        "For example, [Install a Trello Change Relay](../blueprints/install-trello-relay/BLUEPRINT.md) "
        "is an advanced developer session that requires an existing Linux VPS. "
        "Anyone can use [Trello Triage](../skills/trello-triage/SKILL.md) independently with a connector or pasted card content.",
        "",
        "Ask Pip for any of these by name. He suggests one new thing a day, and more only if you ask.",
        "",
        "| Session | What you end up with | For | Fluency | Way of working | Prior sessions | Installs |",
        "|---|---|---|---|---|---|---|",
    ]
    for blueprint in catalog["blueprints"]:
        if blueprint["tier"] == "core":
            continue
        needs = ", ".join(names[n] for n in blueprint["prerequisites"]) or "None"
        installs = ", ".join(skills[s]["name"] for s in blueprint["installs"]) or ""
        lines.append(f"| {blueprint['name']} | {blueprint['outcome']} | {tags(blueprint)} | {needs} | {installs} |")
    lines += [
        "",
        "## Skills",
        "",
        "| Skill | Install name | By | For | Fluency | Way of working |",
        "|---|---|---|---|---|---|",
    ]
    for skill in sorted(catalog["skills"], key=lambda s: (s["tier"] != "core", s["id"])):
        lines.append(f"| {skill['name']} | `{skill['id']}` | {skill['author']} | {tags(skill)} |")
    if catalog["packs"]:
        lines += [
            "",
            "## Packs and prompt kits",
            "",
            "Collections Pip knows about and may suggest. Most are other people's work. "
            "Each has a short card with when to use it and what to watch out for.",
            "",
            "| Pack | What it is | By | For | Our take |",
            "|---|---|---|---|---|",
        ]
        for pack in catalog["packs"]:
            lines.append(
                f"| [{pack['name']}](../{pack['card']}) | {pack['summary']} | {pack['by']} "
                f"| {', '.join(pack['roles'])} | {pack['verdict']} |"
            )
    lines += [
        "",
        f"Fluency: {tag_note('fluency')}",
        "",
        f"Way of working: {tag_note('modes')}",
        "",
    ]
    return "\n".join(lines)


def generated_files(root: Path, catalog: dict) -> dict[Path, bytes]:
    """Every generated file, keyed by path relative to the repo root."""
    catalog_bytes = (json.dumps(catalog, indent=2, ensure_ascii=False) + "\n").encode()
    files = {
        Path("catalog.json"): catalog_bytes,
        Path("skills") / PIP_SKILL / "catalog.json": catalog_bytes,
        MARKETPLACE_FILE: (json.dumps(build_marketplace(catalog), indent=2, ensure_ascii=False) + "\n").encode(),
        LIBRARY_FILE: build_library_page(catalog).encode(),
    }
    pip = Path("skills") / PIP_SKILL
    for blueprint in catalog["blueprints"]:
        folder = (root / blueprint["path"]).parent
        if "bundle_assets" in blueprint:
            sources = [folder / "BLUEPRINT.md"]
            research = folder / "RESEARCH.md"
            if research.is_file():
                sources.append(research)
            sources.extend(folder / asset for asset in blueprint["bundle_assets"])
        else:
            sources = sorted(folder.rglob("*"))
        for source in sources:
            if source.is_file() and source.name != ".DS_Store":
                files[pip / source.relative_to(root)] = source.read_bytes()
    for source in sorted((root / "packs").glob("*")):
        if source.suffix in (".md", ".json"):
            files[pip / "packs" / source.name] = source.read_bytes()
    for skill in catalog["skills"]:
        if skill["id"] == PIP_SKILL:
            continue
        folder = root / skill["path"]
        for source in sorted(folder.rglob("*")):
            if source.is_file() and source.name != ".DS_Store":
                relative = source.relative_to(folder)
                if relative == Path("SKILL.md"):
                    relative = Path(BUNDLED_SKILL_FILE)
                files[pip / "library" / skill["id"] / relative] = source.read_bytes()
    return files


def stale_files(root: Path, files: dict[Path, bytes]) -> list[str]:
    stale = [str(p) for p, data in files.items() if not (root / p).exists() or (root / p).read_bytes() != data]
    for name in BUNDLE_FOLDERS:
        bundle = root / "skills" / PIP_SKILL / name
        if bundle.exists():
            for existing in bundle.rglob("*"):
                if existing.is_file() and existing.relative_to(root) not in files:
                    stale.append(f"{existing.relative_to(root)} (should not exist)")
    return sorted(stale)


def write_files(root: Path, files: dict[Path, bytes]) -> None:
    for name in BUNDLE_FOLDERS:
        shutil.rmtree(root / "skills" / PIP_SKILL / name, ignore_errors=True)
    for relative, data in files.items():
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def write_zip(target: Path, entries: dict[str, bytes]) -> Path:
    """A ZIP that comes out byte for byte the same when nothing changed."""
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in entries.items():
            info = zipfile.ZipInfo(name, ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    return target


def write_zips(root: Path, catalog: dict) -> list[Path]:
    """Two upload packages per skill, because products want different layouts.

    <name>.zip has SKILL.md at its top (what Gemini and Copilot document).
    <name>-plugin.zip has a plugin.json and the skill under skills/<name>/ (what ChatGPT needs).
    """
    dist = root / "dist"
    dist.mkdir(exist_ok=True)
    written = []
    for skill in catalog["skills"]:
        folder = root / skill["path"]
        files = {
            source.relative_to(folder).as_posix(): source.read_bytes()
            for source in sorted(folder.rglob("*"))
            if source.is_file() and source.name != ".DS_Store"
        }
        manifest = (json.dumps(plugin_info(skill), indent=2, ensure_ascii=False) + "\n").encode()
        plugin = {".claude-plugin/plugin.json": manifest}
        plugin |= {f"skills/{skill['id']}/{name}": data for name, data in files.items()}
        written.append(write_zip(dist / f"{skill['id']}.zip", files))
        written.append(write_zip(dist / f"{skill['id']}-plugin.zip", plugin))
    return written


def main(argv: list[str] | None = None, root: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail if generated files are stale; write nothing")
    parser.add_argument("--zip", action="store_true", help="also write both upload ZIPs for every skill")
    args = parser.parse_args(argv)
    root = root or Path(__file__).resolve().parent.parent

    try:
        catalog = build_catalog(root)
    except LibraryError as error:
        print(error, file=sys.stderr)
        return 1
    files = generated_files(root, catalog)

    if args.check:
        stale = stale_files(root, files)
        if stale:
            print("Generated files are stale. Run: uv run scripts/build.py", file=sys.stderr)
            print("\n".join(f"  {name}" for name in stale), file=sys.stderr)
            return 1
    else:
        write_files(root, files)

    if args.zip:
        for path in write_zips(root, catalog):
            print(f"wrote {path.relative_to(root)}")
    counts = (f"{len(catalog[key])} {key}" for key in ("skills", "blueprints", "packs"))
    print(f"{', '.join(counts)}: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
