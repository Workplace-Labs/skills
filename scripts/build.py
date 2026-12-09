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

Generated outputs (never edit by hand):
    catalog.json                    the one list of skills and blueprints
    skills/wl-pip/catalog.json      the copy Pip carries when he cannot fetch
    skills/wl-pip/blueprints/       the blueprints Pip carries when he cannot fetch
    skills/wl-pip/library/          the other skills Pip carries, with SKILL.md renamed
                                    to SKILL.source.md so installers do not find them
    dist/<name>.zip                 upload packages (only with --zip)

Usage:
    uv run scripts/build.py            validate and regenerate
    uv run scripts/build.py --check    validate and fail if generated files are stale
    uv run scripts/build.py --zip      also write dist/<name>.zip for every skill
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

PIP_SKILL = "wl-pip"
FLAT_DOWNLOAD_URL = REPOSITORY + "/releases/latest/download/{name}-flat.zip"
PLUGIN_NAME = "workplace-labs-toolkit"
MARKETPLACE_NAME = "workplace-labs"
PLUGIN_DESCRIPTION = "Pip, the personal AI toolkit mentor, and the Workplace Labs skills he helps people adopt."
BUNDLED_SKILL_FILE = "SKILL.source.md"
BUNDLE_FOLDERS = ("blueprints", "library")
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
MAX_SKILL_LINES = 500
BLUEPRINT_HEADINGS = ("## Outcome", "## When it fits", "## Facilitation", "## Done when", "## Never")
ZIP_TIMESTAMP = (2026, 1, 1, 0, 0, 0)
RESEARCH_HEADINGS = ("## Sources", "## Validation")
EVALUATED_VALUES = ("none", "simulated", "piloted")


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
        for key in ("title", "author", "version"):
            if not extra.get(key):
                problems.append(f"{skill_file}: metadata.{key} is required")
        author_url = extra.get("author-url", "")
        if author_url and not author_url.startswith("https://"):
            problems.append(f"{skill_file}: metadata.author-url must start with https://")
        name = folder.name
        skills.append(
            {
                "id": name,
                "name": extra.get("title", name),
                "description": " ".join(str(meta.get("description", "")).split()),
                "version": extra.get("version", ""),
                "author": extra.get("author", ""),
                "author_url": author_url,
                "path": f"skills/{name}",
                "source_url": f"{REPOSITORY}/tree/main/skills/{name}",
                "download_url": DOWNLOAD_URL.format(name=name),
                "download_url_flat": FLAT_DOWNLOAD_URL.format(name=name),
                "research": load_research(folder, root, problems),
            }
        )
    return skills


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
                "prerequisites": list(meta.get("prerequisites") or []),
                "installs": list(installs),
                "path": f"blueprints/{folder.name}/BLUEPRINT.md",
                "url": f"{RAW_BASE}/blueprints/{folder.name}/BLUEPRINT.md",
                "research": load_research(folder, root, problems),
            }
        )
    known = {b["id"] for b in blueprints}
    for blueprint in blueprints:
        for needed in blueprint["prerequisites"]:
            if needed not in known:
                problems.append(f"blueprints/{blueprint['id']}: prerequisite {needed!r} is not a blueprint")
    return blueprints


def build_catalog(root: Path) -> dict:
    problems: list[str] = []
    skills = load_skills(root, problems)
    blueprints = load_blueprints(root, {s["id"] for s in skills}, problems)
    if problems:
        raise LibraryError("\n".join(problems))
    return {
        "schema": 1,
        "publisher": "Workplace Labs",
        "repository": REPOSITORY,
        "catalog_url": f"{RAW_BASE}/catalog.json",
        "plugin": {
            "name": PLUGIN_NAME,
            "marketplace": MARKETPLACE_NAME,
            "download_url": DOWNLOAD_URL.format(name=f"{PLUGIN_NAME}-plugin"),
        },
        "skills": skills,
        "blueprints": blueprints,
    }


def to_json(data: dict) -> bytes:
    return (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode()


def plugin_version(catalog: dict) -> str:
    """The plugin moves with Pip, whose version is bumped whenever anything in the library changes."""
    return next((s["version"] for s in catalog["skills"] if s["id"] == PIP_SKILL), "0.0.0")


def plugin_manifest(catalog: dict) -> dict:
    """Root plugin.json: the whole repository is one portable plugin whose skills live in skills/."""
    return {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": PLUGIN_NAME,
        "version": plugin_version(catalog),
        "description": PLUGIN_DESCRIPTION,
        "author": {"name": catalog["publisher"], "url": "https://workplacelabs.io"},
        "homepage": REPOSITORY,
        "repository": REPOSITORY,
        "license": "Apache-2.0",
    }


def marketplace_manifest(catalog: dict) -> dict:
    """.claude-plugin/marketplace.json: read by Claude Code, the skills CLI and ChatGPT workspace import."""
    return {
        "name": MARKETPLACE_NAME,
        "owner": {"name": catalog["publisher"], "url": "https://workplacelabs.io"},
        "metadata": {"description": PLUGIN_DESCRIPTION, "version": plugin_version(catalog)},
        "plugins": [
            {
                "name": PLUGIN_NAME,
                "source": "./",
                "description": PLUGIN_DESCRIPTION,
                "version": plugin_version(catalog),
            }
        ],
    }


def generated_files(root: Path, catalog: dict) -> dict[Path, bytes]:
    """Every generated file, keyed by path relative to the repo root."""
    catalog_bytes = (json.dumps(catalog, indent=2, ensure_ascii=False) + "\n").encode()
    files = {
        Path("catalog.json"): catalog_bytes,
        Path("skills") / PIP_SKILL / "catalog.json": catalog_bytes,
        Path("plugin.json"): to_json(plugin_manifest(catalog)),
        Path(".claude-plugin") / "marketplace.json": to_json(marketplace_manifest(catalog)),
    }
    pip = Path("skills") / PIP_SKILL
    for source in sorted((root / "blueprints").rglob("*")):
        if source.is_file() and source.name != ".DS_Store":
            files[pip / "blueprints" / source.relative_to(root / "blueprints")] = source.read_bytes()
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


def write_zip(target: Path, entries: list[tuple[str, bytes]]) -> Path:
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in entries:
            info = zipfile.ZipInfo(name, ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    return target


def write_zips(root: Path, catalog: dict) -> list[Path]:
    """Upload packages. Platforms disagree on layout, so each skill gets two:

    <name>.zip        skill folder at the archive root (Claude)
    <name>-flat.zip   SKILL.md at the archive root (Microsoft 365 Copilot)

    plus <plugin>-plugin.zip: plugin.json and skills/ for ChatGPT plugin upload.
    """
    dist = root / "dist"
    dist.mkdir(exist_ok=True)
    written = []
    plugin_entries = [("plugin.json", to_json(plugin_manifest(catalog)))]
    for skill in catalog["skills"]:
        folder = root / skill["path"]
        files = [
            (source.relative_to(folder).as_posix(), source.read_bytes())
            for source in sorted(folder.rglob("*"))
            if source.is_file() and source.name != ".DS_Store"
        ]
        written.append(write_zip(dist / f"{skill['id']}.zip", [(f"{skill['id']}/{n}", d) for n, d in files]))
        written.append(write_zip(dist / f"{skill['id']}-flat.zip", files))
        plugin_entries += [(f"skills/{skill['id']}/{n}", d) for n, d in files]
    written.append(write_zip(dist / f"{PLUGIN_NAME}-plugin.zip", plugin_entries))
    return written


def main(argv: list[str] | None = None, root: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail if generated files are stale; write nothing")
    parser.add_argument("--zip", action="store_true", help="also write the upload packages to dist/")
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
    print(f"{len(catalog['skills'])} skills, {len(catalog['blueprints'])} blueprints: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
