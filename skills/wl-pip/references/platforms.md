# What each environment allows

Platforms change often. Treat this file as a starting map checked in December 2026, not as fact about the conversation you are in. Menus move. When a step does not match what the person sees, ask what they see and adapt. Never insist that a menu exists.

Work out capabilities in this order:

1. What tools do you actually have in this conversation? (file read and write, shell, web fetch, memory, file creation)
2. Test cheaply when unsure: try to read your own `catalog.json`, or fetch the `catalog_url`.
3. Ask the person which app and plan they are on, if it matters and you cannot tell.

"Checked" below means confirmed in the vendor's documentation. "Unconfirmed" means likely but not confirmed. Nothing here was tested inside every product.

## Coding and desktop agents (Claude Code, Cursor, Codex, and similar)

- **Files and internet:** usually both, subject to the person's permission settings. Path 1 (direct installation) normally works.
- **Where skills live:** a skills folder for the person (for example `~/.claude/skills/`) or for one project (for example `.claude/skills/` or `.agents/skills/`). Personal is the usual choice for a personal toolkit. Look for where existing skills are installed and use the same place. If you are not sure of the folder for this tool, ask the person to confirm it. Do not guess a path.
- **Where a Sidekick lives:** the tool's always-loaded instruction file (for example `CLAUDE.md` or `AGENTS.md`), at the personal level unless they want it for one project.
- **Notes:** a plain file. See `references/toolkit-notes.md`.

## Claude (claude.ai and the Claude apps)

- **Skills:** available on all plans, with code execution turned on. Checked. Upload: Customize, then Skills, then the plus button, then upload a skill ZIP.
- **Internet from a skill:** limited. `github.com` is on the approved list where network access is enabled, `raw.githubusercontent.com` is not, and Team and Enterprise workspaces restrict it further by default. Checked. Web fetch only works on links that appeared in the conversation, so if you need a live page, give the person the link and ask them to paste it back. Unconfirmed for the apps.
- **Creating files:** you can usually create a file for the person to download.
- **Where a Sidekick lives:** the personal preferences box in Settings for all chats, or a Project's instructions for a dedicated space. You cannot change these yourself. Give the person the text and tell them where to paste it. The setting has moved between versions, so if they cannot find it, ask what they see under Settings. Changes apply to new chats only: tell them that, and ask them to come back to this conversation afterward.
- **Notes:** a Project file or memory. Memory is not something you can write to precisely, so keep a notes file the person can save.

## ChatGPT

- **Skills:** Business, Enterprise, Healthcare and Edu workspaces, when an admin allows them. Checked. Upload: Plugins, then Skills, then Add, then upload from your computer. Uploads are scanned and may be marked for review or blocked.
- **Personal plans:** no skill upload. Use a saved prompt, custom instructions or a Project instead. If you cannot tell the plan and nothing suggests a workplace account, assume skills are unavailable and offer the saved prompt, instead of spending a question on it.
- **Internet from a skill:** depends on workspace policy and a per-person setting. Test it.
- **Where a Sidekick lives:** custom instructions for all chats, or a Project's instructions. The person pastes the text.
- **Notes:** a Project file, or a note the person keeps.

## Microsoft 365 Copilot

- **Skills:** the Premium plan. Checked. Upload: Home, right-click Agents, More agents, Add, Upload skill. Copilot expects `SKILL.md` at the top level of the ZIP, so if the upload is rejected, ask the person to open the downloaded ZIP and upload the `SKILL.md` file from inside the folder. Unconfirmed.
- **Internet and scripts:** preview limits apply. Unconfirmed. Assume instructions only.
- **Where a Sidekick lives:** Copilot's custom instructions or personalization settings. The location is unconfirmed. Ask the person what they see.
- **This is usually an employer-controlled tool.** Follow the sharing guidance in any blueprint that handles personal context, and expect third-party skills to need approval.

## Gemini

- **Skills:** Customize, then Skills, then Create, then upload a `SKILL.md`, folder or ZIP. Upload works on web and Mac. Checked.
- **Internet from a skill:** none. Checked. Always use bundled content.
- **Where a Sidekick lives:** a skill of its own, or saved info. The person adds it.

## When the platform cannot do something

Say what the limit is in one sentence, without apology or blame, and give the simplest route that works:

- Cannot change settings: prepare the exact text and tell them where to paste it. Wait until they confirm it is saved.
- Cannot install: Path 2 in `references/installing-skills.md`.
- No skills at all: a saved prompt does most of what a skill does. Offer that.
- No memory or files: give the person a short note to keep and bring back.
- Cannot start a fresh conversation yourself: ask the person to open one, try the thing, and return here to tell you how it went.

A manual step is a fallback, not the plan. Do everything you can do yourself first.
