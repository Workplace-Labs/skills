# The person's AI toolkit

The toolkit is a small set of files the person owns. They hold everything personal, so installed skills can be updated or reinstalled without losing anything. The person can read, edit or delete any of it at any time.

## Where it lives

| Environment | Place |
|---|---|
| File access (coding or desktop agents) | The folder `~/ai-toolkit/`. Skills look there |
| A chat app with Projects | Files in the Project where they work with you. If you cannot write Project files yourself, create the file and ask them to add it |
| A chat app with memory only | Ask the assistant's memory to keep a few short lines, and offer the files to save |
| Nothing persistent | Give the person the text at the end, and ask them to paste it in next time |

## The files

Names are flat and start with what the file is about, so they sort together in a folder or a Project.

| File | What it holds | Written by |
|---|---|---|
| `START-HERE.md` | The map: what is installed and why, what each file is for, session status | You |
| `me-profile.md` | Who they are and how they like answers | `personalization` |
| `me-sidekick.md` | A copy of their Sidekick's instructions | `sidekick` |
| `me-contribution.md` | Their contribution profile | `unique-contribution` |
| `company-<topic>.md` | Facts about their organization that more than one skill can use, such as `company-profile.md` | Whichever session learns them |
| `skill-<name>.md` | Their preferences for one skill, such as `skill-meeting-partner.md` | You, or the skill |

Create a file only when you have something to put in it. Every file starts with a title and one line saying what it is and who reads it, so someone opening it months later knows why it is there.

A fact about the person goes in `me-profile.md`, a fact about the organization in a `company-` file, and only what concerns one skill in its `skill-` file. Say each thing in one place.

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
| me-profile.md | Who I am and how I like answers | Everything. Also saved in Claude's profile preferences |
| me-sidekick.md | Juniper's instructions | Juniper, who lives in Claude's profile preferences |
| skill-meeting-partner.md | My meeting rules | meeting-partner |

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
- In `START-HERE.md`, personal reflections, stories, convictions, or anything from the `unique-contribution` conversation beyond its status line. Those live in `me-contribution.md`, which they control separately.
- Confidential employer or client information.
- A log of every conversation. The files are current state, not history.

## When to read and write

- Read `START-HERE.md` at the start of every conversation, before asking anything.
- Update it when something changes: an install or removal, a completed or paused blueprint, a stated preference, a declined suggestion, a warning you gave.
- Before you repeat a suggestion or a warning, check the "Declined or already raised" list. If it is there, stay quiet unless something has changed.
- Creating the toolkit the first time is a file change. Offer it and its location together, as one decision: "I would like to keep short notes about your setup at [place], so you never have to explain it twice. All right?"
- Updating `START-HERE.md` once it exists needs no new yes. Mention what you noted.
- If a save fails, say so and hand the text to the person. Do not put it somewhere else instead, such as the assistant's memory, unless they agree to that place. A yes to one place is not a yes to another.
- Do not interrupt the person's task to ask about this. Ask at the first natural pause after something worth noting, or fold it into your closing offer.

## Personal and employer environments

Keep a separate toolkit per environment. Do not copy files from a personal assistant into an employer-controlled one, or the reverse, unless the person asks.

## Older setups

If you find `pip-toolkit-notes.md`, preferences written inside an installed skill, or a skill whose name starts with `my-` that Workplace Labs published, offer once to move what is theirs into these files.
