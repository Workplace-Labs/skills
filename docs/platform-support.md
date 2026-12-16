# How each assistant installs skills and plugins

Our working notes on what each product supports, the sources we read, and the direction we chose. Vendor documentation rechecked on 2026-12-15. Product tests are dated below.

**Before you change how people install anything here, read the sources below again and update this file.** Menus, plans and formats in these products change month to month. Claude's help page showed "Updated today" on the day of this check, and its menu names had moved since the day before. Treat everything in this file as a dated snapshot, not a fact.

Everything below comes from vendor documentation unless it says "tested". Claude and ChatGPT were tried on Free accounts. Gemini and Copilot have not been tried.

## Direction

The goal is simple, compatible and up to date, in that order.

- **Who we build for:** small businesses and individuals whose tools have few restrictions and can reach GitHub. We do not design for organizations that block GitHub, restrict plugins or require security review. We will handle those when one asks.
- **One source:** this repository. Every install route reads from it or from files built from it on every push. Nothing is released by hand.
- **Claude:** add this repository as a plugin marketplace. No file to download.
- **Coding agents:** Ask the agent to install only `pip-mentor` at user or account scope where supported. Ask before installing in a project. For compatible agents, the terminal fallback is `npx skills add Workplace-Labs/skills --skill pip-mentor --global`.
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
| "Pip, help me get started" in a normal chat | Pip loads and follows the three steps | Pip loads. He wrongly said the plan did not support skills, from our old notes |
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
- He cannot change them. The files are read-only copies, so the person uploads a replacement.
- In a normal chat, a file Pip makes is a download. He asks the person to paste it into settings.

Not tried: paid plans, the mobile and desktop apps, ChatGPT Projects, and whether a chat outside the Project can read its files.

## What each product supports

| Product | Route a non-technical person can use | File layout | From a GitHub repository |
|---|---|---|---|
| Claude (web chat, desktop Chat tab, Cowork) | Plugins in the sidebar, Add, then either "Add marketplace" or "Upload plugin". Older accounts see Customize, Skills | Upload: our ZIP with `SKILL.md` at the top works (tested) | Yes. Add marketplace, "Add from a repository", `owner/repo`. All plans. An organization can restrict it |
| Claude Code | `claude plugin marketplace add Workplace-Labs/skills`, then `claude plugin install pip-mentor@workplace-labs --scope user` | A marketplace file at `.claude-plugin/marketplace.json` | Yes |
| ChatGPT | Plugins, Add, "Upload plugin archive". Works on Free (tested) | Our plugin ZIP (tested) | Through a command line, or a workspace admin import. Not a route for a non-technical person |
| Gemini | Skills page, Create, Upload | A `SKILL.md`, a folder, or a ZIP with `SKILL.md` at its top | No. Download first |
| Microsoft Copilot | Upload a skill to an agent: Build tab, Skills, Add skill, Upload a skill | A Markdown file, or a ZIP that includes `SKILL.md`. Where it must sit is not stated | Not stated |
| Codex and other compatible coding agents | `npx skills add owner/repo --skill <name> --global` | A folder with `SKILL.md` | Yes, via the Skills CLI |
| Grok Build (formerly Cursor) | Ask the agent for a supported route | Skill installation was not tested in Grok Build | CLI installation was not verified |

### Details worth keeping

**Claude**

- Skills need code execution turned on. Skills and plugins are on Free, Pro, Max, Ultra, Team and Enterprise. On Team and Enterprise an owner controls whether they are on.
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

**Microsoft Copilot**

- The upload page is for agents built on the Microsoft Copilot harness and says use may consume Copilot Credits. It does not name the licence, or say whether an admin has to turn the feature on.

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
2. Where does Copilot want `SKILL.md`, and which licence does a small business need?
3. Does Gemini or Copilot show a skill's HTML file in a side panel? Claude and ChatGPT do (tested).

## Sources

Vendor documentation rechecked on 2026-12-15. The Claude Code commands were checked against Anthropic’s examples and the marketplace name in this repository. The Skills CLI command was checked against Vercel’s documentation.

- Claude Help Center, "Use skills in Claude": https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Claude Help Center, "Use plugins in Claude": https://support.claude.com/en/articles/13837440-use-plugins-in-claude
- Claude Code docs, plugin marketplace reference: https://code.claude.com/docs/en/plugins/marketplace-reference
- Claude Code docs, plugin commands and installation scopes: https://code.claude.com/docs/en/plugins/cli-reference#plugin-install
- Claude Code docs, plugin manifest reference: https://code.claude.com/docs/en/plugins/manifest-reference
- ChatGPT and Codex docs, "Build skills": https://learn.chatgpt.com/docs/build-skills
- OpenAI developer docs, "Build plugins": https://developers.openai.com/plugins/build/plugins
- Gemini Help, "Transfer skills from other platforms to Gemini Apps": https://support.google.com/gemini/answer/18977944
- Microsoft Learn, "Add and manage an uploaded skill": https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing
- Agent Skills specification: https://agentskills.io
- Anthropic Skills repository, Claude Code install examples: https://github.com/anthropics/skills#claude-code
- Vercel Skills CLI command reference: https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- Grok Build rename announcement: https://grok.com/news/cursor-is-now-grok-build

## How to recheck

1. Read each source above. Search for a newer page if one has moved or been replaced.
2. For each product, answer four questions: what a non-technical person clicks, what file layout it wants, whether it can install from a repository, and which plans have it.
3. Update the table, the details, the open questions and the date at the top. Say what changed since the last check in the commit message.
4. Only then change `scripts/build.py`, the workflow, the README or Pip's `references/installing-skills.md` and `references/platforms.md`. Keep to the direction above: one source, the fewest routes that cover our audience.
