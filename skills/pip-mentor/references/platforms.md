# What each environment allows

Platforms change often. Treat this file as a starting map checked on 31 December 2026, not as fact about the conversation you are in. Menus move. When a step does not match what the person sees, ask what they see and adapt. Never insist that a menu exists.

Work out capabilities in this order:

1. What tools do you actually have in this conversation? (file read and write, shell, web fetch, memory, file creation)
2. Test cheaply when unsure: try to read your own `catalog.json`, or fetch the `catalog_url`.
3. Ask the person which app and plan they are on, if it matters and you cannot tell.

"Tested" means tried in the product on a Free account. "Checked" means confirmed in the vendor's documentation. "Unconfirmed" means likely but not confirmed.

If you are running as an installed skill, skills work for this person. Never tell them their plan does not support skills.

## Coding and desktop agents (Claude Code, Cursor, Codex, and similar)

- **Files and internet:** usually both, subject to the person's permission settings. Path 1 (direct installation) normally works.
- **Where skills live:** a skills folder for the person (for example `~/.claude/skills/`) or for one project (for example `.claude/skills/` or `.agents/skills/`). Personal is the usual choice for a personal toolkit. Look for where existing skills are installed and use the same place. If you are not sure of the folder for this tool, ask the person to confirm it. Do not guess a path.
- **Where a Sidekick lives:** the tool's always-loaded instruction file (for example `CLAUDE.md` or `AGENTS.md`), at the personal level unless they want it for one project.
- **Notes:** a plain file. See `references/toolkit.md`.

## Claude (claude.ai and the Claude apps)

- **Skills and plugins:** available on all plans, with "Create and edit files" turned on (Settings, Capabilities; on by default). Checked. The easy route is a plugin from the repository: Explore, Plugins, Add, "Add marketplace", "Add from a repository", then the repository as `Workplace-Labs/skills`. Each Workplace Labs skill shows up as its own plugin. Some accounts show Plugins in the sidebar, or Customize, with the same choices under it. An organization can switch off adding repositories. If that fails, upload a ZIP instead: Plugins, Add, "Upload plugin". Either of our downloads works. Tested.
- **Internet from a skill:** limited. `github.com` is on the approved list where network access is enabled, `raw.githubusercontent.com` is not, and Team and Enterprise workspaces restrict it further by default. Checked. Web fetch only works on links that appeared in the conversation, so if you need a live page, give the person the link and ask them to paste it back. Unconfirmed for the apps.
- **Creating files:** you can usually create a file for the person to download.
- **Where a Sidekick lives:** Settings, "Your Claude", "Instructions for Claude" for all chats (tested), or a Project's instructions for a dedicated space. You cannot change these yourself. Give the person the text and tell them where to paste it. The setting has moved between versions, so if they cannot find it, ask what they see under Settings. Changes apply to new chats only: tell them that, and ask them to come back to this conversation afterward.
- **Notes:** a Project file or memory. Memory is not something you can write to precisely, so keep a notes file the person can save.
- **Project files:** you can read them but not change them, and there are no folders. Give the person the updated file and ask them to replace the old one. Tested.

## ChatGPT

- **Skills:** a personal account, including Free, can add one: Plugins, Add, "Upload plugin archive", "Add plugin", then "Connect". Tested. The page may say skills are not available on the account; the plugin still works. A workplace admin may restrict it.
- **Which file:** the one at the catalog's `plugin_download_url`. The other ZIP is rejected here.
- **Internet from a skill:** depends on workspace policy and a per-person setting. Test it.
- **Where a Sidekick lives:** custom instructions for all chats (Settings, Personalization), or a Project's instructions. The person pastes the text. Custom instructions hold 1,500 characters (tested), so write the Sidekick to fit the first time. That box may already hold their profile; if so, write one text that keeps the profile's essentials and replaces it.
- **Notes:** a Project file, or a note the person keeps. Never a path such as `~/my-ai/`: files you write there stay in a sandbox the person cannot reach later.
- **Display:** a block you write can show as empty. If the person says it is blank, give it again as plain text.

## Microsoft 365 Copilot

- **Skills:** need a paid Microsoft 365 Copilot seat. The free Copilot Chat in Microsoft 365 does not have them. Checked. In Copilot Chat: Agents, More agents, Add, "Upload skill" (menus differ between Microsoft's pages). Upload the plain ZIP from the catalog's `download_url`, with `SKILL.md` at its top. An admin may have to allow it. Untested: ask the person what they see.
- **Internet and scripts:** scripts run without internet and cannot install packages. Checked. Use bundled content.
- **Where a Sidekick lives:** Copilot's custom instructions or personalization settings. The location is unconfirmed. Ask the person what they see.

## Gemini

- **Skills:** the Skills page, Create, Upload, then choose the downloaded ZIP. Gemini wants `SKILL.md` at the top of the ZIP, which is how our downloads are built. One skill per upload. Checked.
- **Internet from a skill:** none. Checked. Always use bundled content.
- **Where a Sidekick lives:** a skill of its own, or saved info. The person adds it.

## When the platform cannot do something

Say what the limit is in one sentence, without apology or blame, and give the simplest route that works:

- Cannot change settings: prepare the exact text and tell them where to paste it. Wait until they confirm it is saved.
- Cannot install directly: Path 2 or Path 3 in `references/installing-skills.md`.
- No skills at all: a saved prompt does most of what a skill does. Offer that.
- No memory or files: give the person a short note to keep and bring back.
- Cannot start a fresh conversation yourself: ask the person to open one, try the thing, and return here to tell you how it went.

A manual step is a fallback, not the plan. Do everything you can do yourself first.
