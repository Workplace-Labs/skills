# Workplace Labs skills and blueprints

Public library behind Pip, the personal AI toolkit mentor. Design and decisions: `docs/architecture.md`.

## Commands

```
uv run scripts/build.py            # validate, regenerate catalog.json and Pip's bundled copy
uv run scripts/build.py --check    # what CI runs: validate, fail if generated files are stale
uv run scripts/build.py --zip      # also write dist/<skill>.zip upload packages
uv run --with pyyaml --with pytest pytest scripts
```

Run `uv run scripts/build.py` after any change under `skills/` or `blueprints/`, and commit the result.

## Two kinds of resource

| | Skill | Blueprint |
|---|---|---|
| What it is | A capability an assistant loads | A guided session Pip facilitates |
| Lives in | `skills/<name>/SKILL.md` | `blueprints/<id>/BLUEPRINT.md` |
| Installed? | Yes | Never |
| Format | Agent Skills specification | The convention below |

## Generated files: do not edit

- `catalog.json`
- `skills/wl-pip/catalog.json`
- `skills/wl-pip/blueprints/**`
- `skills/wl-pip/library/**` (every other skill, with `SKILL.md` renamed to `SKILL.source.md` so installers do not find a second skill)

They are built from the frontmatter of every `SKILL.md` and `BLUEPRINT.md`. The catalog is the only list of resources. Do not add a second list to the README, to Pip's instructions, or anywhere else. Pip's bundled copy exists because most chat apps block a skill from fetching files at runtime.

## Adding a skill

1. Create `skills/<name>/SKILL.md`. The folder name and `name` must match. Name it `my-<job>`, for example `my-meeting-partner`. One skill per job: the published folder is the Workplace Labs starting point and becomes the person's own skill once they personalize it, so there is never a `wl-` copy beside a `my-` copy. Only Pip is `wl-pip`, because he is the steward and not a template.
2. Frontmatter: `name`, `description` (what it does, when to use it, what it is not for; 1024 characters at most), `license: Apache-2.0`, and `metadata` with `title`, `author` and `version` (all strings).
3. Keep `SKILL.md` under 500 lines. Put detail in `references/`, one level deep.
4. If the skill can be personalized, end it with a `## My preferences` section. That section belongs to the user and survives updates.
5. Prefer instructions over scripts. Most target platforms block network access, and some do not run scripts.

## Adding a blueprint

1. Create `blueprints/<id>/BLUEPRINT.md`. Supporting files go in `blueprints/<id>/references/`.
2. Frontmatter:

   ```yaml
   ---
   id: example-id            # must match the folder
   name: Human Readable Name
   description: What the session is and who it is for.
   outcome: What the person has at the end, in one sentence.
   prerequisites: []         # ids of other blueprints
   installs: []              # names of skills this blueprint installs
   ---
   ```

3. Required sections: `## Outcome`, `## When it fits`, `## Facilitation`, `## Done when`, `## Never`. Recommended: `## Look first`, `## Outputs`.
4. Write it for Pip to follow in conversation: one question at a time, look before asking, do the work in the conversation instead of handing over prompts to paste.
5. A blueprint needs a meaningful outcome the person can recognize. Installing something is not an outcome. Using it on real work is.

## Gotchas

- Never put a file named `SKILL.md` anywhere under `blueprints/`. Installers find skills by that file name, and it would make the blueprint installable. The build fails if one exists.
- Do not edit a blueprint under `skills/wl-pip/blueprints/`. Edit the original in `blueprints/` and rebuild.
- When a skill's content changes, bump its `metadata.version`. When a blueprint or any other skill changes, bump Pip's version too, because Pip carries a copy.
- A skill folder may contain exactly one file named `SKILL.md`, at its top level.
- No client names, internal tools, personal details or secrets. This repository is public.
- Writing style for anything a user reads: plain words, short sentences, no em dashes, no horizontal rules.

## Releasing

Pushing a tag `v*` runs `.github/workflows/release.yml`, which builds `dist/*.zip` and attaches the files to a GitHub release. The `download_url` values in the catalog point at the latest release. The workflow ran successfully for `v0.2.0`. While the repository is private, those links return 404 to anyone not signed in with access.
