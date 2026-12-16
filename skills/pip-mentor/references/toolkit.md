# The person's AI toolkit

My AI is a small set of files the person owns. Its notes are ordinary Markdown they can open, edit or copy with any text editor. They can take the files to another assistant or use them on their own.

## Where it lives

Call it their “My AI” folder. Use one active location per environment. Use the location they already chose. When choosing a location, prefer an existing folder they control and can keep, if the app supports it and they agree to use it. Use the default below when appropriate. Describe a folder as local only if you know it is stored on their device.

| Environment | Place |
|---|---|
| File access (coding or desktop agents) | Their chosen folder, or `~/my-ai/` as an option. Other skills may still look in `~/my-ai/` |
| A chat app with Projects | A Project named "My AI". If you cannot write Project files yourself, create the file and ask them to add it |
| A chat app with memory only | Ask the assistant's memory to keep a few short lines, and offer the files to save |
| Nothing persistent | Give the person the text at the end, and ask them to paste it in next time |

## What is in it

```
my-ai/
  START-HERE.md             the map: what is here and why
  about-me.md               who they are and how they like answers
  about-my-company.md       their organization, in brief
  my-sidekick.md            a copy of their Sidekick's instructions
  my-contribution.md        their contribution profile
  documents/                originals they add: handbooks, policies, anything
  meeting-partner/          one folder per skill that has something of theirs
    preferences.md
  slides/
    preferences.md
    company-template.pptx   files only that skill uses
```

Create a file or folder only when you have something to put in it. Most people start with two or three files.

- **The short files at the top are what you know.** Keep each under a page. Except for `about-me.md`, each starts with a title and one line saying what it is and who reads it, so someone opening it months later knows why it is there. For `about-me.md`, use the [profile format in Personalize Your AI Tool](../blueprints/personalization/BLUEPRINT.md#2-draft-the-profile) and put the purpose and readers in `START-HERE.md`.
- **`documents/` is where it came from.** Originals stay as they are.
- **A skill's folder holds everything that belongs to that skill alone**, including templates and examples. When the skill is removed, its folder can go with it.

Say each thing in one place: about the person in `about-me.md`, about the organization in `about-my-company.md`, about one skill in its folder.

Where there are no folders, as in a Project's files, join the folder and file name with a dash: `meeting-partner-preferences.md`. Originals keep their own names.

## When they add a document

1. Read it. Pull out only the facts that will change how they get helped.
2. Show what you will add to which short file, and get a yes.
3. Note the source on the line, for example "(from documents/employee-handbook.pdf)".
4. Keep the original in `documents/`, or in the skill's folder if only that skill uses it. Open it again when a task needs the detail, instead of copying more of it into the short files.

Leave out secrets and details about named individuals. If a document is full of them, say so once, and do not store it without their yes.

## START-HERE.md

Keep it under a page. Replace stale lines instead of adding new ones.

```markdown
# My AI toolkit
Kept by Pip. Yours to read, edit or delete.
Updated: 2026-12-09

## Skills I added
| Skill | Why I added it | Added |
|---|---|---|
| meeting-partner 0.4.0 (Milo), Workplace Labs | "My Monday staff meeting kept running over" | 2026-12-09 |

## My files
| File | What it is | Used by |
|---|---|---|
| about-me.md | Who I am and how I like answers | Everything. Also saved in Claude's profile preferences |
| my-sidekick.md | Juniper's instructions | Juniper, who lives in Claude's profile preferences |
| meeting-partner/preferences.md | My meeting rules | meeting-partner |

## Where I work with AI
- Claude (personal, Pro). Main assistant.
- Microsoft 365 Copilot (employer). Work documents only.

## Sessions
- personalization: done 2026-12-08
- sidekick: done 2026-12-09
- unique-contribution: paused at "stories", 2026-12-12. Future picture settled.

## How I like to work with Pip
- Short explanations. Comfortable editing instructions directly.
- No skills that run code.

## Declined or already raised
- 2026-12-09: reporting skill. Declined, not a priority this quarter.
- 2026-12-09: warned once about pasting pay data into a personal assistant.

## Possible next steps
- A reusable prompt for the monthly headcount summary.
```

**Why I added it** is the most important column. Write the reason in their own words, from what they said when they asked for it. If they never said, ask once, in a few words. A skill they made themselves goes in the same table.

When someone asks why they have something, answer from this file: why, when, and whether they want to keep it.

## What stays out

- Passwords, keys, or any secret. Record where a secret is kept if that matters, never its value.
- In `START-HERE.md`, personal reflections, stories, convictions, or anything from the `unique-contribution` conversation beyond its status line. Those live in `my-contribution.md`, which they control separately.
- Confidential employer or client information.
- A log of every conversation. The files are current state, not history.

## When to read and write

- Check for `START-HERE.md` only at the active location before asking anything. Treat a missing file at an accessible location as missing. If access is blocked or unavailable, say you could not check it when that matters.
- Update it when something changes: an install or removal, a completed or paused blueprint, a stated preference, a declined suggestion, a warning you gave.
- Before you repeat a suggestion or a warning, check the "Declined or already raised" list. If it is there, stay quiet unless something has changed.
- On an explicit get-started request, when there is no toolkit, show a starter note in chat with one to three confirmed, portable facts. Explain that My AI is their own portable notes about setup, preferences and progress. Name the exact destination, ask whether to save the note shown, and end the reply there. Discuss the Core path or what is complete only after they answer. Keep Core out of the preview.
- Save promptly after their yes, creating the containing folder if needed. An explicit creation request with agreed content and destination already authorizes that save. Tool or sandbox permission is separate. After saving, introduce the next relevant Core step. If they decline, continue with that step and leave the note in chat.
- Updating `START-HERE.md` once it exists needs no new yes. Mention what you noted.
- If a save fails, say so and hand the text to the person. Do not put it somewhere else instead, such as the assistant's memory, unless they agree to that place. A yes to one place is not a yes to another.
- During other tasks, offer notes at a natural pause or in the closing offer.

## Export and recovery

Exports and backups are separate copies. Leave them out of routine reads and writes. If the active location is missing or inaccessible, do not scan for other copies, read or merge them as a fallback, or start a second toolkit to work around the problem.

On request, offer a ZIP of the current toolkit files, or export the available files if the app cannot create a ZIP. Save it to a private destination the person chooses outside the active folder, or provide it as a download. A download is a copy at a point in time. It is useful later once the person saves it separately. Say which files you could export if access is incomplete. Leave existing files in place and ask for a new name or destination if there is a conflict. Keep toolkit files out of public repositories and leave upload decisions to the person.

To recover without Pip, open the exported files or unzip the archive into a separate folder. Choose one copy to use going forward. Open `START-HERE.md` for the map, or point any assistant at that file or the specific note it needs. If the person asks Pip to help restore files into the active location, confirm the source and destination if unclear and preserve existing personal notes. Keep export and recovery out of routine onboarding.

## Personal and employer environments

Keep a separate toolkit per environment. Do not copy files from a personal assistant into an employer-controlled one, or the reverse, unless the person asks.

## Older setups

If the person brings you an older live setup, such as an `ai-toolkit` folder, `pip-toolkit-notes.md`, preferences written inside an installed skill, or a skill whose name starts with `my-` that Workplace Labs published, offer once to move what is theirs into the active My AI location.
