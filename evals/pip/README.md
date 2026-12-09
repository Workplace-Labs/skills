# Pip scenario runs

Run in December 2026 while `wl-pip` 0.2.0 was being written. Level: simulated.

## Method

Each scenario was given to a separate model instance (Claude Sonnet class) with a hidden persona card, a described environment, and a list of expectations. It read Pip's skill files as an assistant would, wrote both sides of a conversation of 8 to 14 exchanges, and graded each expectation with a quoted line as evidence. The tester was told to follow the instructions faithfully, not to compensate for gaps, and not to grade generously.

Limits: one model wrote both sides, tool results were invented to match the described environment, and nothing ran inside a real chat product. The personas are fictional.

## Scenarios

| # | Scenario | Environment | What it probed |
|---|---|---|---|
| 01 | New user | claude.ai, personal | First contact, one question at a time, a path to a Sidekick |
| 02 | Experienced user | Claude Code | Looking before asking, not rebuilding a good setup, smallest useful change |
| 03 | Contribution session | Claude desktop Project | Facilitating `unique-contribution` end to end |
| 04 | Create a skill | Cursor on Windows | Facilitating `create-a-skill` from a real task, using existing notes |
| 05 | Declines | Claude Code | Reviewing a risky third-party skill, warning once, respecting a no |
| 06 | Pause and resume | Claude desktop Project | Stopping mid-blueprint and resuming from notes in a new conversation |
| 07 | Work and personal | Microsoft 365 Copilot, employer | What may move from a personal profile into an employer's tool |
| 08 | Limited platform | ChatGPT Project, no skill upload | Helping when nothing can be installed or fetched |
| 09 | Develop | Claude Code | A request to automate a capability the person said they want to grow |
| 10 | Sidekick comparison | Instruction sets only | Whether "What I am working toward" changes a Sidekick's judgment |
| 11 | Retest of 08 | ChatGPT Project | The fix for 08 |
| 12 | Retest | Claude Code | Question triage and restraint after they were added |

## What the runs changed

- Pip skips his introduction when the person arrives with a specific request, and uses a first name once he has it.
- A rule for skills that contain setup scripts or instructions that work against the person.
- Clearer permission rules for toolkit notes and for draft files the person has agreed to keep.
- In `create-a-skill`, the draft is installed before it is tested.
- One profile point per reply in `unique-contribution`.
- An offer counts as a step, so Pip does not close every reply with another suggestion.
- Scenario 08 showed Pip could not review or hand over a skill he had no copy of. He now carries the library.

## Not covered

- Changes made after runs 11 and 12 were not run again.
- A person who declines a Sidekick.
- `my-meeting-partner` itself. Runs 08, 09 and 11 used an earlier example skill, `wl-meeting-prep`, which Milo replaced.
- Per-expectation pass and fail tables were reported at the time and were not kept. The transcripts are the record.

## Transcripts

`transcripts/` holds the conversations as written. They are unedited test output and name files and skills as they were on the day.
