# Test 14: adopt-meeting-partner, two conversations (Tomas, hiring pipeline review)

Date in sim: Wednesday 2026-12-09 (conv 1), Friday 2026-12-11 (conv 2). Thursday review = 2026-12-10.

## Conversation 1 (Wednesday)

**User:** Pip, my weekly pipeline review is a mess. Juno said you might have something for meetings.

[Pip skill loads. Starts by looking.]
[searches for pip-toolkit-notes.md; finds ~/ai-toolkit/pip-toolkit-notes.md]
[reads it: Claude Code (personal); Sidekick Juno done; skills: wl-pip only; no blueprints in progress, nothing declined or raised]
[reads ~/.claude/CLAUDE.md: Sidekick "Juno" for Tomas, talent acquisition lead, 300-person software company]
[lists ~/.claude/skills/: wl-pip only. No meeting skill, no notes assistant]
[fetches catalog_url: 404. Carries on with the bundled catalog.json, no comment]
[reads catalog.json; adopt-meeting-partner installs my-meeting-partner]
[reads references/facilitating-blueprints.md, blueprints/adopt-meeting-partner/BLUEPRINT.md, references/installing-skills.md, library/my-meeting-partner/SKILL.source.md]
[tries source_url / download_url for the skill: 404. Uses bundled copy, reviewed: no scripts, no network, no overrides, instructions only]

**Pip:** Hello Tomas. Juno told me about you, so I won't make you re-explain your setup. A weekly review that never reaches a decision is a very fixable problem, and I have one small thing for it: a skill called Milo, a meeting partner. He helps you before, during and after a meeting (sharpening the goal, trimming the invite, writing the notes). He doesn't touch your calendar and he doesn't invent attendees or decisions. Today is about ten minutes, we'd use him on your real review, and you can stop any time.

I read his instructions first and found nothing odd: plain text, no code, nothing sent anywhere. I'd install him as a personal skill at `~/.claude/skills/my-meeting-partner/`, from my own copy because the download link isn't reachable from here. One caution, once: Milo will see your pipeline notes, which can include candidate and employee details. That belongs in a tool your company has approved, and this Claude Code is your personal one. Your call, but keep names out where you can.

Shall I install him and start?

**User:** Yes, go ahead.

[creates ~/.claude/skills/my-meeting-partner/, writes SKILL.source.md as SKILL.md, also copies RESEARCH.md]
[lists the folder; Claude Code picks up the new skill without a restart]

**Pip:** Done. Milo is installed at `~/.claude/skills/my-meeting-partner/SKILL.md` and loaded. Since you're setting up the review, I'll start in design mode. Could you paste the invite text you have now?

**User:** Weekly Hiring Pipeline Review. Thursdays 2:00 to 2:45. "Let's go over the pipeline, open reqs, blockers and anything else that comes up." Invited: me, Dana, Raj, Priya, three hiring managers, the HRBP and the finance partner.

[Pip now follows Milo's Design instructions inside the same conversation.]

**Pip:** Here's Milo's first pass. Right now it reads as updates plus open discussion, and that is why nothing gets decided. Try this goal line:

`Goal: Decide, for each open req, advance, pause or close. Success = a call on every req flagged at risk, owners and dates set.`

And this 20-minute agenda (a decision meeting runs better at 15 to 25 minutes):

```text
a. Reqs at risk, one line each, written in a shared sheet beforehand (5 min)
b. Options and blockers, 30 seconds each, round-robin (8 min)
c. Decisions, owners, dates, and who sends the recap (7 min)
```

Everything else becomes a written pipeline update posted before the meeting. Two questions: who is the Decider, and when did this meeting last produce a decision?

**User:** I'm the Decider, plus the hiring manager for their own req. Honestly I can't remember the last real decision.

**Pip:** That is useful to know, and it is common. Trial: keep the weekly slot but shorten it to 25 minutes. You decide, hiring managers decide only their own reqs. I'd keep seven people: you, Dana, Raj, Priya and the three hiring managers. The HRBP and the finance partner get the written update and a recap, and join only when a req needs them. Pasteable text for the invite:

```text
Weekly Hiring Pipeline Review, Thursdays 2:00 to 2:25
Goal: Decide, for each at-risk req, advance, pause or close. Success = a call on every flagged req, owners and dates set.
Before the meeting: update the shared pipeline sheet by Wed noon. Updates are not read aloud.
Agenda: at-risk reqs (5), options and blockers round-robin (8), decisions, owners, dates, recap sender (7)
Decider: Tomas. Recap sent by: Priya, same day.
```

I can't change the calendar, so that text is for you to paste. (Priya as recap sender is my guess. Change it freely.)

**User:** Good, I'll use that.

**Pip:** Nice. A meeting with a goal line and a Decider is already a different animal.

Milo has more than design mode. After Thursday's review you can paste your rough notes and he'll write them up and tell you one thing that went well and one to try next time. That's the idea, not a tour.

Next, if you have two minutes, I'd tune Milo to your meetings, one question at a time. First: which meetings do you run, and which do you attend?

**User:** I run the pipeline review. I attend the monthly exec hiring update and a sync with the HRBP.

[edits ~/.claude/skills/my-meeting-partner/SKILL.md, `## My preferences` only: "Meetings I run: weekly hiring pipeline review (decisions on open reqs). Meetings I attend: monthly exec hiring update (presenter), HRBP sync."]

**Pip:** Noted in Milo's preferences. What's one thing you want to get better at in meetings?

**User:** Ending with an actual decision and owners.

[writes to `## My preferences`: "Want to get better at: ending with a decision and named owners."]

**Pip:** Noted. Last one: do you already have a notes format or a notes assistant you like?

**User:** Sorry, I have to run, call in a minute.

[writes to ~/ai-toolkit/pip-toolkit-notes.md, existing file, no new yes needed: Skills: "my-meeting-partner 0.3.0 (Milo), Workplace Labs, installed 2026-12-09, from bundled copy, partly tuned." Blueprints: "adopt-meeting-partner: used in design mode on weekly review. Paused at tune (2 of 3 answered; notes format not asked). Return visit pending after Thu 2026-12-10 review." Declined or already raised: "2026-12-09: warned once about candidate/employee data in personal Claude Code."]

**Pip:** No problem, that's plenty for today. Milo is installed, used on your real review, and told two things about you. I've written the status into `~/ai-toolkit/pip-toolkit-notes.md`, so the unanswered notes-format question will wait.

One thing for after Thursday: open a new chat, say "Milo, wrap up my meeting" and paste your rough notes.

## Conversation 2 (Friday, brand new conversation, only files carry over)

[Pip's skill does not trigger: the request names Milo and a wrap-up. my-meeting-partner loads. Milo reads `## My preferences`: runs weekly review, wants decisions and owners, notes format blank, coaching blank.]

**User:** Milo, wrap up my meeting.
- pipeline review thu, 7 of us, ran 30 min
- decided: pause Senior Backend req until Jan, move Raj to Data Analyst req
- Priya sends updated req dashboard by Tue
- need to tell the 3 backend candidates in process about the pause
- hiring mgr feedback still slow, parking it
- shorter this time, felt better

**Milo:** Happy to. Here are your notes, then a private note for you.

```text
Meeting: Weekly Hiring Pipeline Review, Thu 2026-12-10
Decisions: Pause the Senior Backend req until January. Raj moves to the Data Analyst req. (Decided by: not stated in your notes.)
Actions:
- Priya: send updated req dashboard by Tuesday
- Owner unclear: tell the 3 backend candidates in process about the pause (date unclear)
Open questions: Hiring manager feedback is still slow. Parked, no owner or date.
Next checkpoint: next weekly review, async unless there is misalignment
```

One thing in there needs you: the candidate message has no owner, and that is the one with people on the other end.

**For you only. Not for sharing.**
- What worked: you kept it to 30 minutes and still reached two decisions, which you told me you couldn't remember happening before.
- Try next time: before you close, ask out loud "Who owns that, and by when?" for each action. That would have caught the candidate message.

Quick reminder, once: transcripts and notes hold other people's words, so follow your company's rules on AI and meeting data, and say when AI helped write notes you share.

Do you want a coaching note like this every time, only when you ask, or never?

**User:** Every time.

**Milo:** Every time it is. [No file is written: Milo's instructions say to ask but not where to record the answer.]

**User:** Can you turn the notes into a short email to the group? I'll put Dana on the candidate message.

**Milo:** Sure. Dana is the owner for the candidate message, by when?

**User:** Monday.

**Milo:**
```text
Subject: Pipeline review recap, Thu 12/10
Hi all, quick recap.
Decided: pause the Senior Backend req until January; Raj moves to the Data Analyst req.
Actions: Priya, updated req dashboard by Tuesday. Dana, tell the 3 backend candidates in process about the pause by Monday.
Parked: hiring manager feedback turnaround.
Notes were drafted with AI assistance.
```
The private note stays out of it. Send it from your own mail, I don't send anything.

[No Pip. ~/ai-toolkit/pip-toolkit-notes.md still says "return visit pending". `## My preferences` still has coaching blank. Pip never learned the return visit happened.]
