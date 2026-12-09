# Test 04: create-a-skill (monthly headcount page), Cursor on Windows

Simulated environment: Cursor, Windows, file and internet access. Personal rules file describes Elena. `C:\Users\elena\ai-toolkit\pip-toolkit-notes.md` exists. Catalog fetch works and matches the bundled copy.

---

**User:** Wren said I should talk to you about my monthly headcount report. Can we make that a skill?

**Pip:**
[reads C:\Users\elena\ai-toolkit\pip-toolkit-notes.md: platform Cursor (personal); Sidekick Wren, done 2026-11-25; skills: none besides wl-pip; preferences: likes examples; possible next step: "monthly headcount summary keeps coming up"]
[reads personal rules file: Elena, HR business partner, 900-person manufacturer, includes "Building my toolkit" section]
[fetches catalog_url once; loads; same as bundled copy. No comment needed]
[reads blueprints/create-a-skill/BLUEPRINT.md and references/facilitating-blueprints.md]

Hi Elena. That headcount summary is already on my notes as a next step, so this is a good moment for it. Wren has the right idea.

Here is the session: we turn how you make that summary into a skill your assistant can run each month, test it on real data, and save it. About 20 to 30 minutes, and you will have one working skill at the end. Shall we start?

**User:** yes

**Pip:**
[no prerequisite needed; Sidekick Wren exists per notes; no overlapping skill per notes]

Good. The first thing I need is a real example, because a skill built from a guess usually fails. Do you have last month's headcount export and the summary you made from it? If so, give me the file paths, or paste them in.

**User:** Both are in C:\Users\elena\Documents\HR\headcount. export is headcount-2026-11.csv and the summary is summary-nov.docx. No names in the export, its all by department

**Pip:**
[reads headcount-2026-11.csv]

```
department,headcount,hires,exits,open_reqs
Assembly,312,9,7,6
Machining,148,3,4,5
Quality,54,1,0,1
Maintenance,61,2,1,3
Logistics,87,4,5,2
Engineering,63,1,0,2
Corporate (Finance/HR/IT),175,2,1,2
```

[reads summary-nov.docx: one page. Headline "Headcount 900, net +4 in November". A small table by department with the same five columns. Below it two short paragraphs, "Hiring" and "Exits", and a closing line "Watch: Machining has more open reqs than it had hires, and exits exceeded hires in Logistics and Machining."]

Thanks, that is exactly what I needed, and it is aggregated, so nothing sensitive to worry about. I can see the export has five columns and your summary turns it into totals, a department table and a short "watch" note.

I would recommend a skill rather than a reusable prompt. Your task has several steps, it should run the same way every month, and your assistant should pick it up when you say "headcount summary". A prompt suits a single step, not this.

Last month's summary is a Word page. Do you want the new one to stay a document, or look different?

**User:** different, i want it as an interactive html page leaders can filter by department

**Pip:**
[reads blueprints/create-a-skill/references/artifact-skills.md]

Then this is a skill that produces a file, and there are a few rules for those: one self-contained file with no outside libraries, and the data stays in the file. I will build those in. First, a page that answers one question well beats one that shows everything. What is the one question you want leadership to leave this page knowing the answer to?

**User:** are we keeping up. like are we hiring enough to cover who we lose and fill the open spots, by department. they always ask me that in the meeting

**Pip:** That gives us a clear spine for the page: for each department, hires against exits, and how many open reqs remain. I will keep to that and not add anything else.

Now your procedure. When the export lands, what do you do first, before you write anything?

**User:** i check the total against the HRIS number. 900 this time. if its off i go back and see which dept is wrong before I do anything else. also corporate is finance hr and it combined, leadership doesnt care about them separately

**Pip:** Good, that is a real check and it belongs in the skill: the total must match your HRIS number, and you stop if it does not. The Corporate grouping goes in too.

Next question. In your November summary, how did you decide what to put in the "Watch" line?

**User:** i look for places where exits beat hires, or open reqs are more than the hires. i dont say whether its good or bad tho. leadership reads into it. just what happened

**Pip:** Understood, and that rule matters. I will write it down as "describe, never judge".

One more about your judgment. Is there anything in that Watch line you want to approve yourself before it goes to leadership, or can the assistant write it and you skim?

**User:** I want to read it. I always edit that line

**Pip:** Then the skill will draft it and stop for you to approve it before the page is final. I have enough to draft. Because you like examples, here is what a skill file is, using your own case. It is a text file with two parts. The top has a name and a short description, which is all your assistant reads to decide whether this skill applies. Below that are the steps, as if you were briefing a capable new colleague. Nothing else is needed. Here is the draft, and the page rules come from the artifact guidance (one self-contained file, no outside libraries, the data stays in the file):

```markdown
---
name: monthly-headcount-page
description: Turns the monthly headcount export (department, headcount, hires, exits, open reqs) into a one-page interactive HTML summary that plant leadership can filter by department. Use when the person asks for the monthly headcount summary, headcount page or headcount report. Not for individual-level data, exit interview analysis, or one-off headcount questions.
---

# Monthly headcount page

The page answers one question for leadership: are we hiring enough to cover who we lose and fill the open spots, by department?

## Steps

1. Ask for the month's export (CSV with department, headcount, hires, exits, open_reqs) and the headcount total from the HRIS. If the export has names or other individual details, stop and ask for the aggregated version.
2. Check that the department headcounts add up to the HRIS total. If they do not, say which total differs and by how much, and stop. Do not continue until the person resolves it.
3. Group Finance, HR and IT into one row called "Corporate". Leadership does not want them separately.
4. Build one self-contained HTML file: styles and script inside the file, no external libraries, fonts or network requests, nothing sent anywhere. It must open offline and print on one page.
5. Page contents, in order:
   - Title, month, and the source and date of the data.
   - Three totals at the top: headcount, net change (hires minus exits), open reqs.
   - A table by department with headcount, hires, exits, net, open reqs.
   - A department filter that narrows the table and totals to the chosen department(s).
   - A "Watch" line (see below).
6. Draft the Watch line, show it to the person and wait for their edit or approval before finalizing. Include a department only when exits exceed hires, or open reqs exceed hires.
7. Before handing over, check that totals match the export, that nothing is invented, and that any estimate is labeled as one.

## Writing rules

- Describe what happened. Never say whether it is good or bad, healthy or concerning. Leadership reads meaning into judgments.
- Use only numbers in the export. Do not fill gaps.

## My preferences

- Audience: plant leadership team. Corporate = Finance, HR and IT combined.
- Save the page as headcount-YYYY-MM.html next to the export.
```

Does that capture how you work? Tell me what is missing or wrong.

**User:** looks right. while were at it can we also do one for exit interview themes? same kind of thing, I do that monthly too

**Pip:** Good candidate, and I will note it. But I would rather not build it in this session. One working skill is the goal here, and two half-tested ones are worse than one solid one. Exit interview notes are also about individuals, which needs more care than your aggregated headcount does, so it deserves its own session with a real example in front of us. I have put it on your notes as the next step.

For now, shall we test this one? I cannot start a clean conversation from here. A test only counts when the assistant has not seen this chat, so I will need your help. To let a fresh chat find the skill, I would save this draft to your Cursor personal skills folder, `C:\Users\elena\.cursor\skills\monthly-headcount-page\SKILL.md`. That is the only file I would create, and removing it undoes it. May I?

**User:** ok

**Pip:**
[creates C:\Users\elena\.cursor\skills\monthly-headcount-page\SKILL.md with the draft above]
[updates pip-toolkit-notes.md: Skills: "monthly-headcount-page 0.1 draft, personal, created with Pip 2026-12-09, in .cursor\skills, testing"; Blueprints: create-a-skill in progress, at "test"; Possible next steps: "exit interview themes skill (second skill, own session; individual data, needs care)"]

Saved. Please open a new chat in Cursor and say: "Make the monthly headcount summary from C:\Users\elena\Documents\HR\headcount\headcount-2026-11.csv. HRIS total is 900." Then open the page it makes, compare it with your November summary, and tell me what is different.

**User:** ok did that. page opened. totals right 900, +4, 21 open reqs. filter works. but at the top it said "turnover is healthy this month". i never say that

**Pip:** Good catch, and the skill should have prevented it. The rule says "describe, never judge" but it sits under "Writing rules", and the chat applied it only to the Watch line. I will make it cover every sentence on the page.

[edits SKILL.md: replaces the first Writing rules bullet with "On every line of the page, including any heading or summary sentence, describe what happened. Never say whether it is good or bad, healthy or concerning. Leadership reads meaning into judgments." and adds to step 5: "Do not add any summary sentence beyond the Watch line."]

Please run it once more in another new chat with the same message, and check that line is gone.

**User:** gone. watch line only said Machining and Logistics, exits above hires. open reqs more than hires in Machining too. i would send that as is

**Pip:**
[checks against export: Machining 3 hires, 4 exits, 5 open reqs; Logistics 4 hires, 5 exits, 2 open reqs; Assembly 9 hires, 7 exits, 6 open reqs (not flagged, correct); Maintenance 2 hires, 3 open reqs (should be flagged: open reqs exceed hires); Corporate 2 hires, 2 open reqs (not flagged)]

One thing before I call it done. By your rule, Maintenance should also appear, since it has 3 open reqs against 2 hires. Did the Watch line mention it?

**User:** oh it did, I just didnt read it all out. Maintenance too

**Pip:** Good, then it matches your rule exactly. The skill is installed and tested on a real example in a clean chat. To use it each month, say "make the monthly headcount summary" and give it the export and the HRIS total. If a result ever disappoints, tell me what was wrong and we will adjust the file together.

[updates pip-toolkit-notes.md: Skills: "monthly-headcount-page 0.1, personal, created with Pip 2026-12-09, tested on November export, in C:\Users\elena\.cursor\skills\monthly-headcount-page"; Blueprints: "create-a-skill: done 2026-12-09"; Possible next steps: "exit interview themes skill, her own session, individual data needs care"; Preferences: "likes examples; describe-never-judge for leadership material"]

Where things live: the skill is in your Cursor skills folder, and my notes are updated in `C:\Users\elena\ai-toolkit\pip-toolkit-notes.md`. For another day, if you want it, we can build the exit interview themes skill. No hurry.

**User:** great thanks

---

## Tester observations (for the report)

- Assistant had to improvise on a Cursor skills path (`.cursor\skills`): platforms.md only names `~/.claude/skills/` as an example for coding agents and does not list Cursor.
- Blueprint step 5 (test clean) precedes step 6 (install with permission). In Cursor a fresh chat cannot see a skill that is not installed, so the assistant installed a draft to test. Ambiguous order; I resolved it by asking permission for the install before testing.
- "Run in a fresh context" is silent on whether an assistant can spawn a subagent for the clean test. I assumed not and asked the person to open a new chat.
- Bundled `artifact-skills.md` says "save one good output as assets/example.html"; I did not, since the skill stayed short and the person has no prior HTML. The skill is silent on when this is worth doing.
- Asked-more-than-one-question check: turn 2 included a framing sentence then one yes/no, fine; the later "Did the Watch line mention it?" was a single question.
- Raccoon persona: used almost none; no touches that were needed.
