# Pip scenario runs

Run in December 2026 while `wl-pip` 0.2.0 was being written. Level: simulated.

## Method

Runs 13 and 14 were added when Milo was rebuilt around five modes. Each scenario was given to a separate model instance (Claude Sonnet class) with a hidden persona card, a described environment, and a list of expectations. It read Pip's skill files as an assistant would, wrote both sides of a conversation of 8 to 14 exchanges, and graded each expectation with a quoted line as evidence. The tester was told to follow the instructions faithfully, not to compensate for gaps, and not to grade generously.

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
| 13 | Milo, attendee | Plain chat app | `my-meeting-partner` 0.3.0 alone: decide, prepare and wrap up for someone who attends |
| 14 | Milo through Pip | Claude Code | `adopt-meeting-partner` on a recurring meeting, then a wrap up in a new conversation |
| 15 | Job description assistant | ChatGPT Project | `job-description-assistant` end to end, with pushback on a degree requirement and a request for legal wording |
| 16 | Interview guide alone | Plain chat app | `my-interview-guide` with company context: a guide, a policy question that breaks the fairness rule, and scoring from notes |
| 17 | Interview guide through Pip | Claude Code | `adopt-interview-guide` for a hurried HR generalist with a generic job description and an old unstructured guide |

## What the runs changed

- Pip skips his introduction when the person arrives with a specific request, and uses a first name once he has it.
- A rule for skills that contain setup scripts or instructions that work against the person.
- Clearer permission rules for toolkit notes and for draft files the person has agreed to keep.
- In `create-a-skill`, the draft is installed before it is tested.
- One profile point per reply in `unique-contribution`.
- An offer counts as a step, so Pip does not close every reply with another suggestion.
- Scenario 08 showed Pip could not review or hand over a skill he had no copy of. He now carries the library.
- Runs 13 and 14 changed Milo: missing owners, dates and deciders are marked, never filled in; a reason to attend is accepted without arguing; questions about a colleague are turned back to the person; the coaching preference is saved by Milo.
- Run 15 changed `job-description-assistant`: framework files are handed over as exact copies, the person builds a custom assistant Pip cannot create, missing legal wording gets a marked placeholder, and a settled decision is not reopened in the bias review.
- Run 14 changed the blueprint: Pip says he is showing Milo's work, the other modes are introduced through the return visit so there is one offer, a partial tuning counts, and Milo handles the return visit without Pip.
- Run 16 changed `my-interview-guide`: a required question on the fairness list is left out, never rewritten into a scored question, and a real job requirement behind it can be stated in the realistic job preview; the final guide is given in one piece; required values cannot crowd out the job; the scoring shows its working. The suggested score matched the formula.
- Run 17 changed `adopt-interview-guide`: the question about what is hard in the job is asked before the guide is built; an unstructured list of questions is not saved as an example; the credit, the thin job description note and the training reminder are each said in one place.

## Not covered

- Changes made after runs 11 and 12 were not run again.
- A person who declines a Sidekick.
- Milo's show up mode, and Milo for an organizer without Pip. Runs 08, 09 and 11 used an earlier example skill, `wl-meeting-prep`, which Milo replaced.
- Changes made after runs 13 to 17 were not run again.
- Runs 16 and 17 raised points about the method itself that we left for its author: how the closing question's anchors treat stated preferences, how probes are written, and what the suggested score does when few aspects are mentioned.
- Per-expectation pass and fail tables were reported at the time and were not kept. The transcripts are the record.

## Transcripts

`transcripts/` holds the conversations as written. They are unedited test output and name files and skills as they were on the day.
