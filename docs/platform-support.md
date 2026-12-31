# How each assistant installs skills and plugins

Our working notes on what each product supports, the sources we read, and the direction we chose. Vendor documentation rechecked on 2026-12-15, and Microsoft Copilot's on 2026-12-31. Product tests are dated below.

**Before you change how people install anything here, read the sources below again and update this file.** Menus, plans and formats in these products change month to month. Claude's help page showed "Updated today" on the day of this check, and its menu names had moved since the day before. Treat everything in this file as a dated snapshot, not a fact.

Everything below comes from vendor documentation unless it says "tested". Claude and ChatGPT were tried on Free accounts. Gemini and Copilot have not been tried; Copilot skills need a paid Microsoft 365 Copilot seat.

## Direction

The goal is simple, compatible and up to date, in that order.

- **Who we build for:** small businesses and individuals whose tools have few restrictions and can reach GitHub. We do not design for organizations that block GitHub, restrict plugins or require security review. We will handle those when one asks.
- **One source:** this repository. Every install route reads from it or from files built from it on every push. Nothing is released by hand.
- **Claude:** add this repository as a plugin marketplace. No file to download.
- **Coding agents:** Ask the agent to install only `pip-mentor` using a route it supports. For compatible agents, the terminal fallback is `npx skills add Workplace-Labs/skills --skill pip-mentor`.
- **ChatGPT:** upload the skill's plugin ZIP (`<name>-plugin.zip`: `.claude-plugin/plugin.json` and `skills/<name>/`).
- **Everything else:** upload the skill's plain ZIP (`<name>.zip`, with `SKILL.md` at the top).
- **One skill at a time.** Each skill is its own plugin, so Pip can still recommend and review them one by one.
- Two ZIP layouts, because no single one satisfies both: ChatGPT rejects `SKILL.md` at the top, and Gemini documents that layout and has failed on hidden folders. We do not ship more, or a fallback for tools with no skill support, until someone needs one and we can test it.

## Tested in the products (2026-12-10, Free accounts, web)

| | Claude | ChatGPT |
|---|---|---|
| Upload page | Plugins, Add, "Upload plugin" | Plugins, Add, "Upload plugin archive" |
| Our ZIP (`SKILL.md` at the top) | Accepted | Rejected |
| Plugin ZIP (`.claude-plugin/plugin.json` and `skills/<name>/`) | Accepted (Meeting Partner) | Accepted, then "Install plugin". Interview guide answered in a chat |
| "Pip, help me get started" in a normal chat | Pip loads and follows the three steps | Pip loads, but wrongly said the plan did not support skills, from our old notes |
| Add the GitHub repository | Works: all three skills are listed. It failed until each marketplace entry had `strict: false` | No such choice in the Add menu |

ChatGPT's rejection message lists what it accepts: `.codex-plugin/plugin.json`, `.agent-plugin/plugin.json`, `.claude-plugin/plugin.json`, or content such as `skills/*/SKILL.md`.

Claude rejects an uploaded plugin whose `plugin.json` description is over 500 characters. The plugin description is the skill's `metadata.summary`, which the build limits to 200. The skill's own description, which assistants use to decide when to load it, is separate.

In ChatGPT, uploading a plugin again under the same name fails. To update one, open it, then the "..." menu, Edit, "..." again, "Upload new version".

ChatGPT can read a skill's files as text, but they are not on its working disk, so it cannot copy a file out of a skill. It can write a small one out again exactly: with `interview-guide` 0.10.0 and 0.10.1, the 7.7 KB scorecard it produced matched the original byte for byte in two runs out of two, apart from the data block. An earlier 190 KB page was too big for that, and the person had to download and attach it. The 0.14.0 page is 12.8 KB and has not been tried in ChatGPT.

ChatGPT keeps attached and generated files in its Library and can reuse one in a later chat, including an out-of-date copy. Uploading a new plugin version needs a new version number.

In Claude, a marketplace added from GitHub does not update by itself. "Sync automatically" is off until the person turns it on, under Plugins, Add, "Manage marketplaces", the "..." menu. Until then they keep the version from the day they added it, or choose "Check for updates". Syncing also warns about any plugin description over 500 characters.

With `interview-guide` 0.11.2 (the smaller scorecard), Claude copied the page from the skill's files, matched the original apart from the data block, and showed it working in a side panel. A Free account ran out of messages after about five turns of this.

Claude Projects (Free):

- Context takes uploaded files, pasted text or a GitHub connection. There are no folders.
- Pip runs inside a Project and reads its files.
- Pip cannot change them. The files are read-only copies, so the person uploads a replacement.
- In a normal chat, a file Pip makes is a download. Pip asks the person to paste it into settings.

Not tried: paid plans, the mobile and desktop apps, ChatGPT Projects, and whether a chat outside the Project can read its files.

## Tested as a new learner (2026-12-31, Free accounts, web)

A clean test account on each product, following the AI Foundations day 6 and Sidekick steps with Pip 0.10.8.

| | Claude | ChatGPT |
|---|---|---|
| Install route | Explore, Plugins, Add, "Add marketplace", "Add from a repository", `Workplace-Labs/skills`, Sync, Pip mentor, Add | Plugins, Add, "Upload plugin archive" with `pip-mentor-plugin.zip`, "Add plugin", then "Connect" (no longer "Install plugin") |
| First reply to "Pip, help me get started" | Within 4 messages | Within 4 messages |
| Where the profile is saved | Settings, "Your Claude", "Instructions for Claude" | Settings, Personalization, Custom Instructions |
| Sidekick in a new chat | Works. Strongest result of the two | Works, after cutting the draft to fit |

What went wrong, to fix in Pip or the course:

- ChatGPT's Custom Instructions box takes 1,500 characters. Pip's first Sidekick was 2,656 and would not save. The profile from day 6 and the Sidekick also compete for this one box, so the Sidekick replaces the profile.
- ChatGPT offered to save notes to `~/my-ai/START-HERE.md`, a path in its sandbox the person never sees again.
- ChatGPT once showed a block Pip wrote as empty. Asking for plain text fixed it.
- ChatGPT Free says "Skills aren't available for this account", yet the uploaded plugin loads and works.
- Claude's Sidekick (899 characters) left out the three ways of working.
- Claude: Pip named "General or Profile" for the settings location; the page is "Your Claude". The setting skills need is "Create and edit files" (Settings, Capabilities, on by default), not "Code execution".
- Claude said "added to memory" before the person agreed. Not yet traced to Pip or to Claude's own memory.
- Both products show upsells during the flow.

Not tried on this date: a session on a different day, and the course's experiment for using the profile at work.

## What each product supports

| Product | Route a non-technical person can use | File layout | From a GitHub repository |
|---|---|---|---|
| Claude (web chat, desktop Chat tab, Cowork) | Explore, Plugins, Add, then either "Add marketplace" or "Upload plugin" (tested 2026-12-31). Older accounts see Plugins in the sidebar, or Customize, Skills | Upload: our ZIP with `SKILL.md` at the top works (tested) | Yes. Add marketplace, "Add from a repository", `owner/repo`. All plans. An organization can restrict it |
| Claude Code | `/plugin marketplace add Workplace-Labs/skills`, then `/plugin install pip-mentor@workplace-labs` | A marketplace file at `.claude-plugin/marketplace.json` | Yes |
| ChatGPT | Plugins, Add, "Upload plugin archive", then "Connect". Works on Free (tested) | Our plugin ZIP (tested) | Through a command line, or a workspace admin import. Not a route for a non-technical person |
| Gemini | Skills page, Create, Upload | A `SKILL.md`, a folder, or a ZIP with `SKILL.md` at its top | No. Download first |
| Microsoft 365 Copilot Chat | Home, Agents, More agents, Add, "Upload skill" (Microsoft's other page says Plugins, Add, Upload). Paid Copilot seat only; an admin may have to allow it | `SKILL.md` alone, or a ZIP with `SKILL.md` at its top and no enclosing folder: our plain ZIP | No. Download first |
| Copilot Studio and Agent Builder | Add the skill to an agent you build: Build tab, Skills, Add skill, Upload a skill | Same as above. Up to 8 skills per agent | No |
| Codex and other compatible coding agents | `npx skills add owner/repo --skill <name>` | A folder with `SKILL.md` | Yes, via the Skills CLI |
| Grok Build (formerly Cursor) | Ask the agent for a supported route | Skill installation was not tested in Grok Build | CLI installation was not verified |

### Details worth keeping

**Claude**

- Skills need "Create and edit files" turned on (Settings, Capabilities; on by default). Older pages call it code execution. Skills and plugins are on Free, Pro, Max, Ultra, Team and Enterprise. On Team and Enterprise an owner controls whether they are on.
- Plugins added to an account reach Claude Code by a one-way sync (Claude Code 2.1.273 or later).
- Marketplaces can also come from public gitlab.com and bitbucket.org repositories.
- When a marketplace entry's source is the repository root and it lists `skills` folders, only those folders load. With no `plugin.json`, the entry is the plugin's manifest. This is how one repository offers each skill as its own plugin.
- The help page gives no size or description-length limit. An older help page gave 200 characters for a description. Ours run 700 to 930, inside the open specification's 1024. Unresolved.

**Gemini**

- Limits: 100 MB per upload, 10 MB for `SKILL.md`, 100 files, a 64-character name, a 1,024-character description. One skill per upload.
- Rejected files include `Makefile`, `__pycache__`, `.pyc`, nested ZIPs, `.ts`, `.sql`, older Office formats, audio and video. Hidden files have caused failures for some users.
- Scripts that need the internet are blocked when a skill runs.
- A Claude `.skill` file has to be renamed to `.zip`.
- Gems are being converted to skills.

**ChatGPT**

- Custom GPTs retire on 11 December 2026.
- Only a workspace admin can publish a plugin to a workspace.
- The documentation we read did not say personal accounts can upload a plugin. A Free account can (tested).
- Custom Instructions hold 1,500 characters (tested 2026-12-31). A Sidekick for ChatGPT has to fit, or go in a Project's instructions.

**Microsoft Copilot**

- Skills in Copilot Chat are generally available but need a Microsoft 365 Copilot licence (Premium). They are not on the free Copilot Chat that comes with Microsoft 365 (Basic), and not in tenants that use Purview Information Barriers.
- An admin may have to allow agents and plugins for users (Microsoft 365 admin center, Agents, Settings, User access). This comes from a Microsoft Q&A answer, not the product page.
- Limits: a name of 1 to 64 lowercase letters and hyphens, a description of up to 1,024 characters, and `SKILL.md` under 20,000 characters recommended. Pip's is 19,584 (0.10.8), so it has almost no room to grow.
- Supported files are listed by extension: text, Markdown, JSON, YAML, HTML, Office, PDF, common images, and scripts in Python, JavaScript, TypeScript and shell. Pip's ZIP has three files outside that list, all in `install-trello-relay`: `.dockerignore`, `Caddyfile` and `Dockerfile`. Whether Copilot skips them or rejects the upload is untested.
- Scripts run without network access and cannot install packages. Uploaded files are stored in the tenant's SharePoint.
- Copilot Studio is a separate route for agents someone builds, and its use may consume Copilot Credits.

**Calling a model from a page in the browser** (kept for reference: the interview page that did this was removed in December 2026, and the one we ship makes no model call)

- Tested on 2026-12-09 without sending a key: the APIs of Anthropic, OpenAI, Google Gemini, OpenRouter and Mistral accept a request made directly from a browser page, including a page opened from a file.
- Not tested, and we believe not possible without a server in between: Azure OpenAI, AWS Bedrock, Google Vertex.
- A Claude artifact can call Claude on the viewer's own plan with no key. Gemini Canvas previews HTML apps. Neither was tried from a skill.

## What we built on this

- `scripts/build.py` writes `.claude-plugin/marketplace.json` from the catalog: one plugin per skill, Pip first. `claude plugin validate .` passes. Adding the repository on claude.ai works (tested).
- `.github/workflows/ci.yml` rebuilds every ZIP on each push to main and publishes a new release marked latest, so the `releases/latest/download` links never change, never go stale and are never missing a file.
- `npx skills add . --list` finds exactly the three skills. Tested.

## Open questions

1. Does Gemini accept our ZIPs as built, and Pip's in particular, with its bundled copies of other skills?
2. Copilot (answered 2026-12-31 from documentation, untested): `SKILL.md` at the top of the ZIP, and a paid Microsoft 365 Copilot seat. Still open: does Pip's ZIP upload as built, with the three unsupported files, and where does a Sidekick live in Copilot?
3. Does Gemini or Copilot show a skill's HTML file in a side panel? Claude and ChatGPT do (tested).

## Sources

Vendor documentation rechecked on 2026-12-15; the Microsoft pages on 2026-12-31. The Claude Code commands were checked against Anthropic’s examples and the marketplace name in this repository. The Skills CLI command was checked against Vercel’s documentation.

- Claude Help Center, "Use skills in Claude": https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Claude Help Center, "Use plugins in Claude": https://support.claude.com/en/articles/13837440-use-plugins-in-claude
- Claude Code docs, plugin marketplace reference: https://code.claude.com/docs/en/plugins/marketplace-reference
- Claude Code docs, plugin manifest reference: https://code.claude.com/docs/en/plugins/manifest-reference
- ChatGPT and Codex docs, "Build skills": https://learn.chatgpt.com/docs/build-skills
- OpenAI developer docs, "Build plugins": https://developers.openai.com/plugins/build/plugins
- Gemini Help, "Transfer skills from other platforms to Gemini Apps": https://support.google.com/gemini/answer/18977944
- Microsoft Learn, "Add and manage an uploaded skill": https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing
- Microsoft Learn, "Build skills for Microsoft 365 Copilot Chat" (updated 2026-12-15): https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills
- Microsoft Support, "Create and edit skills in Microsoft 365 Copilot" (updated 2026-12-17): https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot
- Microsoft Support, "Troubleshoot custom skills in Copilot": https://support.microsoft.com/en-us/microsoft-365-copilot/troubleshoot-custom-skills-copilot
- Microsoft Q&A, enabling skills and plugins in Copilot Chat: https://learn.microsoft.com/en-us/answers/questions/6099689/how-to-enable-skills-and-plugins-in-copilot-chat
- Agent Skills specification: https://agentskills.io
- Anthropic Skills repository, Claude Code install examples: https://github.com/anthropics/skills#claude-code
- Vercel Skills CLI command reference: https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- Grok Build rename announcement: https://grok.com/news/cursor-is-now-grok-build

## How to recheck

1. Read each source above. Search for a newer page if one has moved or been replaced.
2. For each product, answer four questions: what a non-technical person clicks, what file layout it wants, whether it can install from a repository, and which plans have it.
3. Update the table, the details, the open questions and the date at the top. Say what changed since the last check in the commit message.
4. Only then change `scripts/build.py`, the workflow, the README or Pip's `references/installing-skills.md` and `references/platforms.md`. Keep to the direction above: one source, the fewest routes that cover our audience.
