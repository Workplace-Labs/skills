# Workplace Labs skills and blueprints

Public library behind Pip, the personal AI toolkit mentor. Design and decisions: `docs/architecture.md`.

## Commands

```
uv run scripts/build.py            # validate, regenerate catalog.json and Pip's bundled copy
uv run scripts/build.py --check    # what CI runs: validate, fail if generated files are stale
uv run scripts/build.py --zip      # also write the upload ZIPs in dist/
uv run --with pyyaml --with pytest --with-requirements blueprints/install-trello-relay/references/requirements.txt pytest scripts
```

Run `uv run scripts/build.py` after any change under `skills/` or `blueprints/`, and commit the result. `evals/` holds test evidence and is not read by the build.

## Two kinds of resource

| | Skill | Blueprint |
|---|---|---|
| What it is | A capability an assistant loads | A guided session Pip facilitates |
| Lives in | `skills/<name>/SKILL.md` | `blueprints/<id>/BLUEPRINT.md` |
| Installed? | Yes | Never |
| Format | Agent Skills specification | The convention below |

## Generated files: do not edit

- `catalog.json`
- `docs/library.md` (the catalog as a page for people: Core first, then the library)
- `.claude-plugin/marketplace.json` (the repository as a plugin marketplace, one plugin per skill; there is no `plugin.json` in the repository)
- `skills/pip-mentor/catalog.json`
- `skills/pip-mentor/blueprints/**`
- `skills/pip-mentor/packs/**`
- `skills/pip-mentor/library/**` (every other skill, with `SKILL.md` renamed to `SKILL.source.md` so installers do not find a second skill)

They are built from the frontmatter of every `SKILL.md`, `BLUEPRINT.md` and pack card. The catalog is the only list of resources. Do not add a second list to the README, to Pip's instructions, or anywhere else. Pip's bundled copy exists because most chat apps block a skill from fetching files at runtime.

## Adding a skill

1. Create `skills/<name>/SKILL.md`. The folder name and `name` must match. Name it for what someone would start typing, for example `meeting-partner` or `interview-guide`, with no prefix. Pip is `pip-mentor` because `pip` is also the Python installer. One skill per job: a name that clashes with something the person has is a cue for Pip to recommend keeping one, so do not invent a longer name to avoid it.
2. Frontmatter: `name`, `description` (what it does, when to use it, what it is not for; 1024 characters at most), `license: Apache-2.0`, and `metadata` with `title`, `summary` (one line for people, shown in plugin listings; 200 characters at most), `author`, `version`, the four tags from "Tags" below, and optionally `author-url` (all strings, so `roles` and `modes` are comma-separated). The author is the skill's owner: see `CONTRIBUTING.md`.
3. Keep `SKILL.md` under 500 lines. Put detail in `references/`, one level deep.
4. If the skill can be personalized, end it with a `## Their preferences` section that reads `~/my-ai/<name>/preferences.md` (in a Project, `<name>-preferences.md`), and put a blank form in `references/templates/preferences.md`. Never have anything personal written inside the skill: a reinstall erases it. File layout: `skills/pip-mentor/references/toolkit.md`.
5. Prefer instructions over scripts. Most target platforms block network access, and some do not run scripts.

## Adding a blueprint

1. Create `blueprints/<id>/BLUEPRINT.md`. Supporting files go in `blueprints/<id>/references/`. For executable starters, declare a `bundle-assets` list of exact relative reference file paths. Pip then carries the blueprint, optional research notes, and only those listed companions.
2. Frontmatter:

   ```yaml
   ---
   id: example-id            # must match the folder
   name: Human Readable Name
   description: What the session is and who it is for.
   outcome: What the person has at the end, in one sentence.
   tier: library             # see Tags below
   roles: [everyone]
   fluency: use
   modes: [collaboration]
   prerequisites: []         # ids of other blueprints
   installs: []              # names of skills this blueprint installs
   ---
   ```

3. Required sections: `## Outcome`, `## When it fits`, `## Facilitation`, `## Done when`, `## Never`. Recommended: `## Look first`, `## Outputs`.
4. Write it for Pip to follow in conversation: one question at a time, look before asking, do the work in the conversation instead of handing over prompts to paste.
5. A blueprint needs a meaningful outcome the person can recognize. Installing something is not an outcome. Using it on real work is.

## Tags

Every skill and blueprint carries four tags: `tier`, `roles`, `fluency` (one value) and `modes`. Pip uses them to choose what to suggest next, and `docs/library.md` shows them.

The values, their meanings and the guides they come from are defined once, in `TAGS` at the top of `scripts/build.py`. The build copies them into `catalog.json` under `tags`. To add or reword a value, change it there and nowhere else. `roles` is open: use `everyone` or any short role name.

Core is Pip, `personalization` and `sidekick`. Do not add to Core without Jonathan's say. A session that installs a skill should carry the same tags as that skill.

Order comes from blueprint `prerequisites`, not from a separate pathway file. The catalog lists blueprints Core first and each one after the ones it needs.

## The interview page

`skills/interview-guide/assets/scorecard.html` is the source, with no build step. It has one empty JSON block that the skill fills in, and holds the guide, the interview notes and scoring, and the candidate comparison. Keep it small: the assistant writes the whole page out again from its text, and every added line is one it can get wrong. Anything that is language work (writing and revising the guide, matching notes to anchors, where candidates differ) belongs in the chat. Test it in headless Chrome with a fresh profile each run, since notes persist in localStorage. It is adapted from Dave Dubin's Structured Interview Maker: keep his one-line credit, leave his company's branding off, and check with Jonathan before changing how the method works.

## Scenario runs

`uv run evals/sim/run.py <scenario>` installs the skills into a throwaway folder and runs a scripted person against them. It costs a few dollars a scenario, so run the one that covers what you changed, not all of them. Details and limits: `evals/sim/README.md`.

## Where a resource comes from

A substantial skill or blueprint carries a `RESEARCH.md` beside its `SKILL.md` or `BLUEPRINT.md`. Start from `docs/research-template.md`. Small resources do not need one. The build reads it into the catalog as `research`, and Pip carries it.

Frontmatter has three labels. They are independent, and none implies another:

| Label | True or set when |
|---|---|
| `research_informed` | It draws on published work named under `## Sources` |
| `practitioner_informed` | Named people's professional experience shaped it |
| `evaluated` | `none`, `simulated` or `piloted`. Describes testing of this resource, never of its sources. Evidence goes in `evals/` |

Required sections: `## Sources` and `## Validation`. Add a design rationale table when choices trace to specific sources.

Use these words for attribution, and no stronger word than the facts support:

| Phrase | Means |
|---|---|
| Inspired by | We took an idea and built our own thing. No involvement from the author |
| Informed by | Published findings shaped specific choices |
| Adapted from | We reworked a specific source into this one |
| Developed in collaboration with | They worked on this resource with us and agreed to be named |
| Validated by | They tested this resource, and the result is written down |

Rules:

- Never invent a source, contributor, evaluation or endorsement. If you cannot confirm it, leave it out or say it is unconfirmed.
- Do not write "research-backed", "evidence-based" or "proven". Say what informed it and how it was tested.
- Cite only published material. Unpublished working material from sprints, workshops or client work is not cited, quoted or summarized, even when we took part.
- Naming a person or organization as a source is not an endorsement. Say so under `## Independence`.

## Gotchas

- Never put a file named `SKILL.md` anywhere under `blueprints/`. Installers find skills by that file name, and it would make the blueprint installable. The build fails if one exists.
- Do not edit a blueprint under `skills/pip-mentor/blueprints/`. Edit the original in `blueprints/` and rebuild.
- When a skill's content changes, bump its `metadata.version`. When a blueprint or any other skill changes, bump Pip's version too, because Pip carries a copy.
- A skill folder may contain exactly one file named `SKILL.md`, at its top level.
- No client names, internal tools, personal details or secrets. This repository is public.
- Writing style for anything a user reads: plain words, short sentences, no em dashes, no horizontal rules.

## Packs and prompt kits

A card in `packs/<id>.md` is what Pip knows about a skill pack or prompt collection. Copy the shape of an existing card; the build checks it. Keep it to 30 lines of text.

- Read the actual files before writing or updating a card, using the checklist in `skills/pip-mentor/references/installing-skills.md`. Set `reviewed` to that day and name the version or commit in "Watch out".
- Assume the reader is an adult who knows their job. "Watch out" is for what would surprise them, not general advice about privacy or checking answers. Use `with-care` only for a pack that acts or sends data without asking.
- Write about other people's work in our own words, with a link. Do not copy their text, and do not imply they endorse us.
- Our own prompt kits are edited in [Keypop](https://github.com/Workplace-Labs/keypop). `packs/<id>.json` is a copy: never edit it here. Run `uv run scripts/sync_prompts.py`, then the build. To carry another kit, add it to `KITS` in that script and write its card.

## Releasing

Nothing is released by hand. Every push to main runs `.github/workflows/ci.yml`, which checks the library, then builds `dist/*.zip` and publishes them as a new release marked latest, keeping the five newest. Each skill gets `<name>.zip` (`SKILL.md` at its top) and `<name>-plugin.zip` (a `plugin.json` and `skills/<name>/`, for ChatGPT). The `download_url` and `plugin_download_url` values in the catalog point at the latest release. Do not create tags or releases yourself.

## Install routes and platform support

`docs/platform-support.md` records how each assistant installs skills, the sources we read, the date, and the direction we chose. Before changing packaging, the workflow, the README's install steps or Pip's `references/installing-skills.md` and `references/platforms.md`, read the vendor pages it lists again and update it first. Keep to its direction: one source, the fewest routes that cover small businesses whose tools can reach GitHub.
