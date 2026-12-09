# Architecture

How the Workplace Labs skills and blueprints library is put together, why, and what has and has not been verified. Contributor rules are in [AGENTS.md](../AGENTS.md).

## The three things

| | What it is | Who it serves |
|---|---|---|
| **Pip** | A mentor, shipped as the skill `wl-pip`. Helps a person build and maintain their AI toolkit. | The toolkit |
| **Sidekick** | The person's own assistant, configured around them through a blueprint. Not a skill. | The person's work |
| **Deeper personalization** | The `unique-contribution` blueprint. Adds what the person wants to contribute and become to an existing Sidekick. | What that work means |

Pip's governing principle: recommend the smallest change that will make the greatest meaningful difference, one improvement at a time.

## Skills and blueprints

A **skill** is a capability an assistant loads. It follows the [Agent Skills specification](https://agentskills.io/specification) and lives in `skills/<name>/SKILL.md`.

A **blueprint** is a guided session with a meaningful outcome. Pip reads it and facilitates it in conversation. It is plain Markdown in `blueprints/<id>/BLUEPRINT.md`, with YAML frontmatter (`id`, `name`, `description`, `outcome`, `prerequisites`, `installs`) and required sections (Outcome, When it fits, Facilitation, Done when, Never). There is no execution engine. The sections are the contract, and Pip interprets them.

Blueprints stay out of installers because installers find skills by the file name `SKILL.md`. The build fails if that file name appears anywhere under `blueprints/`, or more than once inside a skill folder.

## One source of truth

`scripts/build.py` reads the frontmatter of every skill and blueprint and generates:

- `catalog.json`: the only list of resources, with skills and blueprints in separate arrays. Intended to feed Pip, the website resource library and LearnHouse links.
- Pip's bundled copy: `skills/wl-pip/catalog.json`, `skills/wl-pip/blueprints/` and `skills/wl-pip/library/`.
- `dist/<name>.zip`: upload packages, attached to GitHub releases.

`--check` fails when anything generated is stale. CI runs it.

## Why Pip carries a copy

The original plan was for Pip to fetch the catalog and blueprints from GitHub at runtime. Vendor documentation (December 2026) shows that this fails in the places most nontechnical users are:

- Claude's sandbox allows `github.com` but not `raw.githubusercontent.com`, and Team and Enterprise workspaces restrict network access by default.
- Gemini skills cannot make external requests.
- ChatGPT and Microsoft 365 Copilot depend on workspace policy.

So Pip carries a generated copy and works with no network at all. Where fetching does work, he prefers the live catalog. The cost: people on locked-down platforms get new blueprints only when they install a newer Pip.

Pip also carries the other Workplace Labs skills (as `SKILL.source.md`). A scenario test showed that without them he could not review a skill, or offer it as a saved prompt, on a platform with no network and no skill support. If the library grows large, bundle a marked subset instead of everything.

## Packaging for each platform

Platforms disagree on how a skill arrives, so the build produces every form from the same source:

| Platform | Form | Status |
|---|---|---|
| Coding agents (`skills` CLI) | The repository itself | Verified |
| Claude Code plugins | `.claude-plugin/marketplace.json` | Passes `claude plugin validate`. Install not tried |
| Claude apps | `<name>.zip`, skill folder inside | Per Claude's help center. Upload not tried |
| Microsoft 365 Copilot | `<name>-flat.zip`, `SKILL.md` at the top | Per Microsoft's docs. Upload not tried |
| ChatGPT | Workspace import of this repository as a marketplace, or `workplace-labs-toolkit-plugin.zip` | Per OpenAI's docs. Not tried |
| Gemini | `SKILL.md`, a folder, or a zip with `SKILL.md` in its main folder | Per Google's docs. Not tried |

The repository is one plugin: root `plugin.json` plus `skills/`. Its version follows Pip's. One plugin means a plugin install brings every skill. If the library grows past what one person wants, split it into one plugin per skill in the marketplace file.

Known risks, unresolved: Claude's help center gives a 200 character limit for a skill description, while the open specification allows 1024 and Pip's is longer. An installer update replaces the whole skill folder, so edits to `## My preferences` are lost (tested with the `skills` CLI).

## Installing skills: two paths

1. **Direct installation.** Where the assistant has internet and file access, Pip fetches the skill, reviews it, checks for overlap, asks for approval, and installs it. The person never sees GitHub or a ZIP.
2. **Direct download.** In restricted environments, Pip gives a download link from the catalog and walks the person through uploading it. If the link is unreachable and the platform lets him create files, he builds the file from his own copy. If the platform has no skills at all, he offers the skill's instructions as a saved prompt.

Every skill is reviewed before it goes in, including Workplace Labs skills. Pip recommends third-party resources when they fit better.

## What belongs to the person

Three small Markdown files, kept apart:

| File | Holds | Notes |
|---|---|---|
| `my-sidekick.md` | The Sidekick's instructions | Portable copy of what is installed in their assistant |
| `my-contribution.md` | The one-page contribution profile | The person chooses where it lives and what is shared |
| `pip-toolkit-notes.md` | Platforms, installed skills, blueprint status, preferences, declined suggestions | Toolkit facts only. Never session content |

Sharing follows three tests (secret, inner life, contribution at work). Professional conclusions may go into an employer-controlled assistant when the person selects them. The stories behind them do not. Nothing is copied between assistants automatically.

Personalization of an installed skill lives in its final `## My preferences` section, which Pip preserves on update.

## How Pip behaves

- **Look before asking.** Notes, instructions, memory and installed skills are read first.
- **Question triage.** Answer it yourself, look first and then check, or always ask (aspirations, convictions, the Sidekick's name, personality and autonomy).
- **Restraint.** One step, then stop. Warn once, note it, do not repeat.
- **Fluency.** The five Workplace Labs levels tune how much Pip explains. They are inferred, never tested.
- **Permission.** Before installs, setting changes, new files, and placing personal information anywhere new.

## Milo

`my-meeting-partner` is one skill for the whole life of a meeting, working in five modes: decide, design, prepare, show up and wrap up. It serves organizers and attendees. Sources are in `skills/my-meeting-partner/RESEARCH.md`: the published Dropbox design sprint findings, and two paid member guides whose use here is a deliberate decision.

Decisions:

- Notes and coaching share one after-meeting pass. Separate tools would mean two runs after every meeting on platforms that load one prompt at a time.
- The person's own notes format lives in `## My preferences`. If they already use a notes assistant, Milo skips notes and gives only the coaching tip.
- Milo never writes to a calendar. The member guide's calendar interview is left out.
- The blueprint includes a return visit after the meeting, and counts as done without it.

## Provenance

Substantial resources carry a `RESEARCH.md`: what informed them, why key choices were made, and how they were tested. Three independent labels (`research_informed`, `practitioner_informed`, `evaluated`) are copied into the catalog so the website can show them from the same file Pip reads. Test evidence lives in `evals/` at the repository root, so it is not shipped inside installed skills. Rules and the attribution vocabulary are in AGENTS.md.

Present for `wl-pip`, `my-meeting-partner`, `sidekick`, `unique-contribution` and `job-description-assistant`. Left out for `create-a-skill` and `adopt-meeting-partner`, which are small. Not added: `CITATION.cff`.

## Intellectual foundations

`unique-contribution` is a Workplace Labs synthesis inspired by Stephen R. Covey (talent, passion, need and conscience; the contribution statement), Todd Henry (identity, vision and mastery; development as a cycle; stability and challenge) and Daniel Miessler's TELOS (short, persistent, plain-text context). The three are kept distinct in `blueprints/unique-contribution/references/foundations.md`. We use "unique contribution", not "voice", in files and instructions.

Covey's four-part definition was confirmed from a publisher description. The per-element definitions in our files are our own wording. "The 8th Habit" is a registered FranklinCovey mark and is not used in any product name. Other marks were not searched. Get counsel review before launch.

## Verified, and not

Verified by running it:

- The `skills` CLI lists exactly `wl-pip` and `my-meeting-partner` from this repository, with and without `--full-depth`, and ignores `blueprints/` and Pip's bundled copies.
- Installing `wl-pip` with the CLI carries the bundled catalog, blueprints and library.
- Build, staleness check, ZIP layout and research files (eight tests), and the same check in GitHub Actions.
- The release workflow: tag `v0.4.0` produced `wl-pip.zip` and `my-meeting-partner.zip` as release files.
- The public links, checked without signing in on 2026-12-09: both release downloads and the raw `catalog.json` return 200, and the `skills` CLI lists both skills from `Workplace-Labs/skills`.

Verified in vendor documentation only: the platform capabilities in `skills/wl-pip/references/platforms.md`.

Tested by simulation only: twelve scenario runs in which a model played both Pip and a scripted user, recorded in `evals/pip/`. They found real gaps, since fixed, and they are not a substitute for trying Pip with people in the real products.

Not yet verified:

- Pip running inside Claude, ChatGPT, Copilot or Gemini.
- Whether Copilot accepts a ZIP with the skill folder at its top level.
- Runtime fetch from any platform.

## Deliberately not built

A blueprint execution engine, a dependency resolver, a packaging format, a memory service, a marketplace backend, a micro-app framework, a plugin marketplace file for ChatGPT or Claude Code, and Mia. A marketplace file is the likely next addition if workspace admins ask for one-click install: one `.claude-plugin/marketplace.json` would serve Claude Code, the `skills` CLI and ChatGPT workspaces, and it can be generated from the catalog.

Mia, a possible leadership mentor, would reuse `my-contribution.md` as it is. Nothing in the profile is specific to Sidekick.
