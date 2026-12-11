# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6", "pytest>=9"]
# ///
"""End-to-end checks for build.py against a small throwaway library.

Run: uv run --with pyyaml --with pytest --with-requirements blueprints/install-trello-relay/references/requirements.txt pytest scripts
"""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

import build

SKILL = """---
name: {name}
description: Does a thing. Use when the thing is needed.
metadata:
  title: A Thing
  summary: A thing.
  author: Dana Smith
  author-url: https://example.com/dana
  version: "1.0.0"
  tier: {tier}
  roles: everyone
  fluency: use
  modes: collaboration, preparation
---

# A thing
"""

BLUEPRINT = """---
id: {id}
name: Do The Thing
description: Guides the person through the thing.
outcome: The thing is done.
tier: {tier}
roles: [everyone]
fluency: use
modes: [collaboration]
prerequisites: {prerequisites}
installs: {installs}
---

# Do the thing

## Outcome

## When it fits

## Facilitation

## Done when

## Never
"""


def make_library(root: Path) -> Path:
    for name in ("pip-mentor", "wl-thing"):
        (root / "skills" / name).mkdir(parents=True)
        (root / "skills" / name / "SKILL.md").write_text(
            SKILL.format(name=name, tier="core" if name == "pip-mentor" else "library")
        )
    (root / "blueprints" / "first" / "references").mkdir(parents=True)
    (root / "blueprints" / "first" / "BLUEPRINT.md").write_text(
        BLUEPRINT.format(id="first", tier="library", prerequisites="[]", installs="[wl-thing]")
    )
    (root / "blueprints" / "first" / "references" / "notes.md").write_text("notes\n")
    (root / "blueprints" / "second").mkdir()
    (root / "blueprints" / "second" / "BLUEPRINT.md").write_text(
        BLUEPRINT.format(id="second", tier="library", prerequisites="[first]", installs="[]")
    )
    return root


def test_build_writes_catalog_and_pip_bundle(tmp_path):
    root = make_library(tmp_path)

    assert build.main([], root) == 0

    catalog = json.loads((root / "catalog.json").read_text())
    assert [s["id"] for s in catalog["skills"]] == ["pip-mentor", "wl-thing"]
    assert [b["id"] for b in catalog["blueprints"]] == ["first", "second"]
    assert catalog["blueprints"][1]["prerequisites"] == ["first"]
    assert catalog["skills"][1]["download_url"].endswith("/wl-thing.zip")
    assert (root / "skills/pip-mentor/catalog.json").read_text() == (root / "catalog.json").read_text()
    assert (root / "skills/pip-mentor/blueprints/first/references/notes.md").read_text() == "notes\n"
    bundled_skill = root / "skills/pip-mentor/library/wl-thing/SKILL.source.md"
    assert bundled_skill.read_text() == (root / "skills/wl-thing/SKILL.md").read_text()
    assert [p.parent.name for p in (root / "skills/pip-mentor").rglob("SKILL.md")] == ["pip-mentor"]
    assert not (root / "skills/pip-mentor/library/pip-mentor").exists()
    assert build.main(["--check"], root) == 0


RESEARCH = """---
research_informed: true
practitioner_informed: false
evaluated: {evaluated}
---

# Research

## Sources

## Validation
"""


def test_author_credit_reaches_the_catalog_and_a_skill_without_one_is_rejected(tmp_path, capsys):
    root = make_library(tmp_path)

    assert build.main([], root) == 0
    skill = json.loads((root / "catalog.json").read_text())["skills"][1]
    assert (skill["author"], skill["author_url"]) == ("Dana Smith", "https://example.com/dana")

    skill_file = root / "skills/wl-thing/SKILL.md"
    skill_file.write_text(skill_file.read_text().replace("  author: Dana Smith\n", ""))
    assert build.main([], root) == 1
    assert "metadata.author is required" in capsys.readouterr().err


def test_research_file_is_listed_in_the_catalog_and_carried_by_pip(tmp_path):
    root = make_library(tmp_path)
    (root / "skills/wl-thing/RESEARCH.md").write_text(RESEARCH.format(evaluated="simulated"))

    assert build.main([], root) == 0

    catalog = json.loads((root / "catalog.json").read_text())
    research = catalog["skills"][1]["research"]
    assert research["path"] == "skills/wl-thing/RESEARCH.md"
    assert (research["research_informed"], research["practitioner_informed"]) == (True, False)
    assert research["evaluated"] == "simulated"
    assert catalog["skills"][0]["research"] is None
    assert (root / "skills/pip-mentor/library/wl-thing/RESEARCH.md").exists()


def test_research_file_with_an_unknown_evaluated_value_is_rejected(tmp_path, capsys):
    root = make_library(tmp_path)
    (root / "blueprints/first/RESEARCH.md").write_text(RESEARCH.format(evaluated="proven"))

    assert build.main([], root) == 1
    assert "evaluated must be one of" in capsys.readouterr().err


def test_check_fails_when_a_blueprint_changes_after_the_build(tmp_path):
    root = make_library(tmp_path)
    build.main([], root)

    with (root / "blueprints/first/BLUEPRINT.md").open("a") as handle:
        handle.write("\nA new line.\n")

    assert build.main(["--check"], root) == 1


def test_check_fails_when_a_removed_blueprint_is_still_bundled(tmp_path):
    root = make_library(tmp_path)
    build.main([], root)

    (root / "blueprints/second/BLUEPRINT.md").unlink()
    (root / "blueprints/second").rmdir()

    assert build.main(["--check"], root) == 1


def test_a_skill_file_inside_blueprints_is_rejected(tmp_path, capsys):
    root = make_library(tmp_path)
    (root / "blueprints/first/SKILL.md").write_text(SKILL.format(name="first", tier="library"))

    assert build.main([], root) == 1
    assert "must never contain SKILL.md" in capsys.readouterr().err


def test_unknown_prerequisite_and_mismatched_name_are_rejected(tmp_path, capsys):
    root = make_library(tmp_path)
    (root / "blueprints/second/BLUEPRINT.md").write_text(
        BLUEPRINT.format(id="second", tier="library", prerequisites="[missing]", installs="[]")
    )
    (root / "skills/wl-thing/SKILL.md").write_text(SKILL.format(name="other-name", tier="library"))

    assert build.main([], root) == 1
    errors = capsys.readouterr().err
    assert "prerequisite 'missing' is not a blueprint" in errors
    assert "must match the folder name" in errors


def test_zip_puts_skill_md_at_the_archive_root(tmp_path):
    root = make_library(tmp_path)

    assert build.main(["--zip"], root) == 0

    with zipfile.ZipFile(root / "dist/pip-mentor.zip") as archive:
        names = archive.namelist()
    assert "SKILL.md" in names
    assert "blueprints/first/BLUEPRINT.md" in names
    assert not any(name.startswith("pip-mentor/") for name in names)


def test_plugin_zip_holds_a_manifest_and_the_skill_in_its_folder(tmp_path):
    root = make_library(tmp_path)

    assert build.main(["--zip"], root) == 0

    with zipfile.ZipFile(root / "dist/pip-mentor-plugin.zip") as archive:
        names = archive.namelist()
        manifest = json.loads(archive.read(".claude-plugin/plugin.json"))
    assert manifest["name"] == "pip-mentor"
    assert "skills/pip-mentor/SKILL.md" in names
    assert "SKILL.md" not in names
    skill = json.loads((root / "catalog.json").read_text())["skills"][0]
    assert skill["plugin_download_url"].endswith("/pip-mentor-plugin.zip")


def test_marketplace_lists_one_plugin_per_skill_with_pip_first(tmp_path):
    root = make_library(tmp_path)

    assert build.main([], root) == 0

    marketplace = json.loads((root / ".claude-plugin/marketplace.json").read_text())
    plugins = marketplace["plugins"]
    assert [p["name"] for p in plugins][0] == "pip-mentor"
    assert {p["name"] for p in plugins} == {s["id"] for s in json.loads((root / "catalog.json").read_text())["skills"]}
    for plugin in plugins:
        assert plugin["source"] == "./"
        assert plugin["skills"] == [f"./skills/{plugin['name']}"]
    assert not (root / "plugin.json").exists()


def test_tags_reach_the_catalog_and_unknown_values_fail(tmp_path, capsys):
    root = make_library(tmp_path)
    assert build.main([], root) == 0
    catalog = json.loads((root / "catalog.json").read_text())
    thing = next(s for s in catalog["skills"] if s["id"] == "wl-thing")
    assert (thing["tier"], thing["roles"], thing["fluency"]) == ("library", ["everyone"], "use")
    assert thing["modes"] == ["collaboration", "preparation"]
    assert catalog["blueprints"][0]["modes"] == ["collaboration"]

    blueprint = root / "blueprints" / "second" / "BLUEPRINT.md"
    blueprint.write_text(blueprint.read_text().replace("fluency: use", "fluency: wizard"))
    assert build.main([], root) == 1
    assert "fluency must be one of understand, use" in capsys.readouterr().err
    assert set(catalog["tags"]) == {"tier", "roles", "fluency", "modes"}


def test_blueprints_are_listed_core_first_and_after_what_they_need(tmp_path):
    root = make_library(tmp_path)
    for name, tier, needs in (("zeta", "core", "[]"), ("alpha", "core", "[zeta]"), ("early", "library", "[second]")):
        (root / "blueprints" / name).mkdir()
        (root / "blueprints" / name / "BLUEPRINT.md").write_text(
            BLUEPRINT.format(id=name, tier=tier, prerequisites=needs, installs="[]")
        )

    assert build.main([], root) == 0

    catalog = json.loads((root / "catalog.json").read_text())
    assert [b["id"] for b in catalog["blueprints"]] == ["zeta", "alpha", "first", "second", "early"]
    page = (root / "docs" / "library.md").read_text()
    assert page.index("1. **Install Pip.**") < page.index("2. **Do The Thing.**")
    assert "| Do The Thing |" in page


def test_core_cannot_depend_on_the_library(tmp_path, capsys):
    root = make_library(tmp_path)
    (root / "blueprints" / "base").mkdir()
    (root / "blueprints" / "base" / "BLUEPRINT.md").write_text(
        BLUEPRINT.format(id="base", tier="core", prerequisites="[first]", installs="[]")
    )
    assert build.main([], root) == 1
    assert "a core blueprint cannot need" in capsys.readouterr().err


def test_marketplace_entries_declare_themselves_the_manifest(tmp_path):
    root = make_library(tmp_path)
    assert build.main([], root) == 0
    plugins = json.loads((root / ".claude-plugin" / "marketplace.json").read_text())["plugins"]
    assert plugins and all(p["strict"] is False for p in plugins)


def test_the_summary_is_the_plugin_description_and_has_a_limit(tmp_path, capsys):
    root = make_library(tmp_path)
    assert build.main([], root) == 0
    plugins = json.loads((root / ".claude-plugin" / "marketplace.json").read_text())["plugins"]
    skills = {s["id"]: s for s in json.loads((root / "catalog.json").read_text())["skills"]}
    assert all(p["description"] == skills[p["name"]]["summary"] for p in plugins)

    skill = root / "skills" / "wl-thing" / "SKILL.md"
    skill.write_text(skill.read_text().replace("summary: ", "summary: " + "y" * 200))
    assert build.main([], root) == 1
    assert "metadata.summary is" in capsys.readouterr().err


PACK = """---
id: {id}
name: A Pack
kind: prompts
summary: Prompts for a thing.
by: Dana Smith
url: https://example.com/pack
license: MIT
roles: [hr]
fluency: use
modes: [collaboration]
verdict: {verdict}
reviewed: "2026-01-31"
---

## What you get

## Recommend when

## Skip when

## Watch out

## Start with
"""


def add_pack(root: Path, verdict: str = "recommend") -> Path:
    (root / "packs").mkdir(exist_ok=True)
    (root / "packs" / "a-pack.md").write_text(PACK.format(id="a-pack", verdict=verdict))
    return root


def test_packs_reach_the_catalog_and_pip_with_their_prompts(tmp_path):
    root = add_pack(make_library(tmp_path))
    (root / "packs" / "a-pack.json").write_text("[]\n")

    assert build.main([], root) == 0

    pack = json.loads((root / "catalog.json").read_text())["packs"][0]
    assert (pack["id"], pack["verdict"], pack["prompts"]) == ("a-pack", "recommend", "packs/a-pack.json")
    carried = root / "skills" / "pip-mentor" / "packs"
    assert sorted(p.name for p in carried.iterdir()) == ["a-pack.json", "a-pack.md"]
    assert "[A Pack](../packs/a-pack.md)" in (root / "docs" / "library.md").read_text()
    assert build.main(["--check"], root) == 0


def test_a_removed_pack_leaves_nothing_behind(tmp_path):
    root = add_pack(make_library(tmp_path))
    assert build.main([], root) == 0
    (root / "packs" / "a-pack.md").unlink()

    assert build.main(["--check"], root) == 1
    assert build.main([], root) == 0
    assert not (root / "skills" / "pip-mentor" / "packs" / "a-pack.md").exists()


def test_a_bad_card_fails(tmp_path, capsys):
    root = add_pack(make_library(tmp_path), verdict="amazing")
    (root / "packs" / "orphan.json").write_text("[]\n")

    assert build.main([], root) == 1

    errors = capsys.readouterr().err
    assert "verdict must be one of" in errors
    assert "prompts without a card" in errors


def test_blueprint_asset_list_excludes_runtime_files_from_both_pip_archives(tmp_path):
    root = make_library(tmp_path)
    folder = root / "blueprints/first"
    blueprint = folder / "BLUEPRINT.md"
    blueprint.write_text(blueprint.read_text().replace(
        "installs: [wl-thing]\n", "installs: [wl-thing]\nbundle-assets: [references/notes.md]\n"
    ))
    for name in ("relay.env", "relay.sqlite3", "relay-checkpoint.json", "__pycache__/relay.pyc"):
        path = folder / "references" / name
        path.parent.mkdir(exist_ok=True)
        path.write_text("synthetic runtime data")

    assert build.main(["--zip"], root) == 0
    assert build.main(["--check"], root) == 0
    for name, prefix in (("pip-mentor.zip", ""), ("pip-mentor-plugin.zip", "skills/pip-mentor/")):
        with zipfile.ZipFile(root / "dist" / name) as archive:
            base = prefix + "blueprints/first/"
            assert {path.removeprefix(base) for path in archive.namelist() if path.startswith(base)} == {
                "BLUEPRINT.md", "references/notes.md",
            }


def test_blueprint_asset_list_rejects_missing_traversal_and_symlink_paths(tmp_path, capsys):
    root = make_library(tmp_path)
    folder = root / "blueprints/first"
    (folder / "references/linked.md").symlink_to(folder / "references/notes.md")
    blueprint = folder / "BLUEPRINT.md"
    blueprint.write_text(blueprint.read_text().replace(
        "installs: [wl-thing]\n",
        "installs: [wl-thing]\nbundle-assets: "
        "[references/linked.md, references/missing.md, references/../BLUEPRINT.md]\n",
    ))

    assert build.main([], root) == 1
    errors = capsys.readouterr().err
    for name in ("linked.md", "missing.md", "../BLUEPRINT.md"):
        assert name in errors
