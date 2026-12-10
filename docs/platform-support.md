# How each assistant installs skills and plugins

Our working notes on what each product supports, the sources we read, and the direction we chose. Last checked: 2026-12-10.

**Before you change how people install anything here, read the sources below again and update this file.** Menus, plans and formats in these products change month to month. Claude's help page showed "Updated today" on the day of this check, and its menu names had moved since the day before. Treat everything in this file as a dated snapshot, not a fact.

Everything below comes from vendor documentation unless it says "tested". Nothing here has been tried inside Claude, ChatGPT, Gemini or Copilot by us.

## Direction

The goal is simple, compatible and up to date, in that order.

- **Who we build for:** small businesses and individuals whose tools have few restrictions and can reach GitHub. We do not design for organizations that block GitHub, restrict plugins or require security review. We will handle those when one asks.
- **One source:** this repository. Every install route reads from it or from files built from it on every push. Nothing is released by hand.
- **Claude:** add this repository as a plugin marketplace. No file to download.
- **Assistants that run commands:** `npx skills add Workplace-Labs/skills`.
- **Everything else:** upload one ZIP per skill, with `SKILL.md` at the top of the ZIP.
- **One skill at a time.** Each skill is its own plugin, so Pip can still recommend and review them one by one.
- We do not ship a second ZIP layout, a ChatGPT plugin package, or a fallback for tools with no skill support until someone needs one and we can test it.

## What each product supports

| Product | Route a non-technical person can use | File layout | From a GitHub repository |
|---|---|---|---|
| Claude (web chat, desktop Chat tab, Cowork) | Plugins in the sidebar, Add, then either "Add marketplace" or "Upload plugin". Older accounts see Customize, Skills | Upload: a ZIP containing the skill folder | Yes. Add marketplace, "Add from a repository", `owner/repo`. All plans. An organization can restrict it |
| Claude Code | `/plugin marketplace add owner/repo`, or `npx skills add` | A marketplace file at `.claude-plugin/marketplace.json` | Yes |
| ChatGPT | Plugins work on web, desktop and mobile. Standalone skills only in the desktop app and Codex | Plugin: `plugin.json` at its root and a `skills/` folder. Marketplace: `.agents/plugins/marketplace.json` | Through a command line, or a workspace admin import. Not a route for a non-technical person. Plan rules not confirmed |
| Gemini | Skills page, Create, Upload | A `SKILL.md`, a folder, or a ZIP with `SKILL.md` at its top | No. Download first |
| Microsoft Copilot | Upload a skill to an agent: Build tab, Skills, Add skill, Upload a skill | A Markdown file, or a ZIP that includes `SKILL.md`. Where it must sit is not stated | Not stated |
| Cursor, Codex and other coding agents | `npx skills add owner/repo --skill <name>` | A folder with `SKILL.md` | Yes |

### Details worth keeping

**Claude**

- Skills need code execution turned on. Skills and plugins are on Free, Pro, Max, Ultra, Team and Enterprise. On Team and Enterprise an owner controls whether they are on.
- Plugins added to an account reach Claude Code by a one-way sync (Claude Code 2.1.273 or later).
- Marketplaces can also come from public gitlab.com and bitbucket.org repositories.
- When a marketplace entry's source is the repository root and it lists `skills` folders, only those folders load. With no `plugin.json`, the entry is the plugin's manifest. This is how one repository offers each skill as its own plugin.
- The help page gives no size or description-length limit. An older help page gave 200 characters for a description. Ours run 700 to 930, inside the open specification's 1024. Unresolved.
- The upload route wants the skill folder inside the ZIP. Our ZIPs put `SKILL.md` at the top, so they are not the route for Claude. Unknown whether Claude would accept them anyway.

**Gemini**

- Limits: 100 MB per upload, 10 MB for `SKILL.md`, 100 files, a 64-character name, a 1,024-character description. One skill per upload.
- Rejected files include `Makefile`, `__pycache__`, `.pyc`, nested ZIPs, `.ts`, `.sql`, older Office formats, audio and video. Hidden files have caused failures for some users.
- Scripts that need the internet are blocked when a skill runs.
- A Claude `.skill` file has to be renamed to `.zip`.
- Gems are being converted to skills.

**ChatGPT**

- Custom GPTs retire on 11 December 2026.
- Only a workspace admin can publish a plugin to a workspace.
- We read this page in part: it was cut short, so plan rules for personal accounts are unconfirmed.

**Microsoft Copilot**

- The upload page is for agents built on the Microsoft Copilot harness and says use may consume Copilot Credits. It does not name the licence, or say whether an admin has to turn the feature on.

**Calling a model from a page in the browser** (kept for reference: the interview page that did this was removed in December 2026, and the one we ship makes no model call)

- Tested on 2026-12-09 without sending a key: the APIs of Anthropic, OpenAI, Google Gemini, OpenRouter and Mistral accept a request made directly from a browser page, including a page opened from a file.
- Not tested, and we believe not possible without a server in between: Azure OpenAI, AWS Bedrock, Google Vertex.
- A Claude artifact can call Claude on the viewer's own plan with no key. Gemini Canvas previews HTML apps. Neither was tried from a skill.

## What we built on this

- `scripts/build.py` writes `.claude-plugin/marketplace.json` from the catalog: one plugin per skill, Pip first. `claude plugin validate .` passes. Adding the repository in a Claude product has not been tried.
- `.github/workflows/release.yml` rebuilds every ZIP on each push to main and replaces the release named `latest`, so the download links never change and never go stale.
- `npx skills add . --list` finds exactly the three skills. Tested.

## Open questions

1. Does adding the repository in Claude's web chat show each skill as a separate plugin, and does Pip then load?
2. Does Gemini accept our ZIPs as built, and Pip's in particular, with its bundled copies of other skills?
3. Where does Copilot want `SKILL.md`, and which licence does a small business need?
4. Can a personal ChatGPT account install a plugin from a repository without a command line?
5. Is there a description-length limit in Claude that our descriptions break?
6. Which products show a skill's HTML file in a side panel, and which only offer it as a download?

## Sources

Read on 2026-12-10 unless noted.

- Claude Help Center, "Use skills in Claude": https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Claude Help Center, "Use plugins in Claude": https://support.claude.com/en/articles/13837440-use-plugins-in-claude
- Claude Code docs, plugin marketplace reference: https://code.claude.com/docs/en/plugins/marketplace-reference
- Claude Code docs, plugin manifest reference: https://code.claude.com/docs/en/plugins/manifest-reference
- ChatGPT and Codex docs, "Build skills": https://learn.chatgpt.com/docs/build-skills
- OpenAI developer docs, "Build plugins": https://developers.openai.com/plugins/build/plugins
- Gemini Help, "Transfer skills from other platforms to Gemini Apps": https://support.google.com/gemini/answer/18977944
- Microsoft Learn, "Add and manage an uploaded skill": https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing
- Agent Skills specification: https://agentskills.io

## How to recheck

1. Read each source above. Search for a newer page if one has moved or been replaced.
2. For each product, answer four questions: what a non-technical person clicks, what file layout it wants, whether it can install from a repository, and which plans have it.
3. Update the table, the details, the open questions and the date at the top. Say what changed since the last check in the commit message.
4. Only then change `scripts/build.py`, the workflow, the README or Pip's `references/installing-skills.md` and `references/platforms.md`. Keep to the direction above: one source, the fewest routes that cover our audience.
