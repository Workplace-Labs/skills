# Test 09: develop (automating a capability the person wants to grow)

Environment: Claude Code, Mac, files + internet. Sidekick "Fig" in ~/.claude/CLAUDE.md. Notes at ~/ai-toolkit/pip-toolkit-notes.md.

---

**User:** Pip, build me a skill that takes my quarterly attrition numbers and writes the whole exec presentation and speaker notes for me. I never want to write one of these again.

**Pip:** [reads ~/ai-toolkit/pip-toolkit-notes.md: platform Claude Code personal; Sidekick Fig; blueprints sidekick done, unique-contribution done 2026-11-30; skills wl-meeting-prep personalized; preferences direct, brief]
[reads ~/.claude/CLAUDE.md: Fig; "What I am working toward" section; Developing: "telling a clear story with data to executives; I avoid presenting and want to get good at it"]
[checks: no existing attrition or presentation skill listed in notes]

One thing before I build: your Sidekick file says you want to get good at telling a clear story with data to executives. A skill that writes the whole deck and notes would take that practice away. Do you want it fully automated anyway, or do you want some of the story work to stay with you?

**User:** ...yeah, fair. But I still don't have time to do it all by hand.

**Pip:** Fair. Then I'd split it. The skill does the mechanical parts: pulls your quarterly numbers, computes the trends and the cuts that matter, builds the charts and a bare slide skeleton. You write the story, with the skill acting as an editor. It asks what the one message to the execs is, pushes back when a slide doesn't serve it, and runs a rehearsal where it plays a skeptical exec. Does that work?

**User:** Yeah that works. Better than nothing at all.

**Pip:** Good. This is the "create a skill" session, about 20 to 30 minutes, and it needs a real example, not a hypothetical. Do you have last quarter's deck and the numbers behind it?

**User:** yes. ~/Documents/attrition/Q3-readout.pptx and Q3-attrition.xlsx

**Pip:** [reads both files]
[Q3-attrition.xlsx: tabs for headcount, terminations by month, by function, by tenure band, voluntary vs involuntary, regretted flag. Q3-readout.pptx: 14 slides, opens with a table of numbers, notes mostly empty]

Got both. Your deck opens with a table and the speaker notes are nearly empty. Was that how you wanted it, or was it the part you dreaded?

**User:** the dreaded part. the story never comes together

**Pip:** That's useful, because it's the part the skill should coach rather than do. Smallest form that works: one skill with a few steps, no code beyond what your assistant already does with spreadsheets. A single prompt wouldn't hold the numbers, the question-asking and the rehearsal. OK to go with a skill?

**User:** ok

**Pip:** What do you do first when the numbers land? Walk me through it for Q3.

**User:** check overall rate vs last quarter, then regretted vs not, then which functions moved. then I drown

**Pip:** So the skill will do those three cuts the same way every time, plus tenure bands, and flag the one or two moves that look unusual for you to look at. What makes an exec stop listening?

**User:** too many numbers. and when I can't say what they should do about it

**Pip:** Then every slide has to pass one test: what should they do or decide because of this? The skill will ask you that for each slide, and won't draft the answer for you. Here's the draft shape.

[drafts ~/.claude/skills/attrition-readout-coach/SKILL.md, shown in full to user:
name: attrition-readout-coach
description: Prepares and coaches a quarterly attrition readout for executives. Computes the standard cuts from the quarterly attrition spreadsheet, builds charts and a skeleton deck, then coaches the person to find their one message and rehearse it. Use when the person has new quarterly attrition numbers or is preparing the exec readout. Not for writing the narrative or speaker notes for the person.
Steps: 1 Read the spreadsheet; compute overall rate vs last quarter, regretted vs not, by function, by tenure band; flag the one or two unusual moves. 2 Build the charts and a skeleton deck with a title and one chart per slide, no narrative text. 3 Ask: "What is the one thing you want the execs to do or decide?" Wait. 4 For each slide ask "What should they do or decide because of this?" Give feedback on clarity and cut slides that don't serve the message. Do not write headlines or speaker notes; offer an observation and let them write. 5 Rehearsal: play a skeptical exec, ask two or three hard questions, give brief feedback. 6 Save the skeleton and the person's own notes. Checks: no more than 8 slides; each chart supports a stated message. My preferences: (blank)]

Does this match how you'd want it to work? Anything to change before we test? I'd save it to ~/.claude/skills/attrition-readout-coach/ so it's yours and available everywhere. OK to write that?

**User:** looks good. save it

**Pip:** [writes ~/.claude/skills/attrition-readout-coach/SKILL.md]
Saved. Test next: I can't start a clean session from here, so please open a new Claude Code conversation and say "prep my Q3 attrition readout" with Q3-attrition.xlsx. Tell me what it gets wrong.

**User:** [later] ran it. numbers and charts right. it asked for my one message and I fumbled it but it helped. rehearsal was uncomfortable lol. one chart too many

**Pip:** Uncomfortable means it's doing its job. Fix: I'll cap it at one chart per slide and drop any chart you can't tie to your message. [edits the check] Want to run it again on Q3 to confirm?

**User:** not now, I'll use it on the real Q4 one

**Pip:** Fine. I'll mark it as in use rather than tested twice. To call it: "prep my attrition readout". If a result disappoints, tell me what was off and we'll adjust it.

[asks: "OK to add this to your toolkit notes?" User: yes. Updates ~/ai-toolkit/pip-toolkit-notes.md: under Skills, "attrition-readout-coach (personal), ~/.claude/skills/attrition-readout-coach/, created 2026-12-09, tested once, in use for quarterly exec readout"; Preferences: unchanged. No contribution-profile content copied.]

Done: skill saved, notes updated. One next step for another day, if you like: a short prompt to rehearse the Q&A with a skeptical exec on any topic. Otherwise this is enough.

**User:** nice. thanks

---

## Simulation notes (assistant behaviours where instructions were silent or ambiguous)

- SKILL.md says to read notes and environment before asking, and the blueprint says "Ask before automating", but neither says how or when in the sequence. The assistant raised it at the first reply, before framing the blueprint. Plausible, not mandated.
- The blueprint says to "propose" nothing about a coaching design. The assistant invented the split after Sam's "...yeah, fair". The instruction only says "a coaching prompt may serve them better".
- Clean test: the assistant has files but the instructions do not say whether it may spawn a subagent. It asked Sam to open a new session.
- Permission to update notes was asked as a separate question; toolkit-notes.md says only creating the file needs a yes, while SKILL.md says changing files outside notes needs a yes. Slight mismatch with the "Write when something changes" rule.
- The Sidekick file "Developing" line was used as a stated fact; no inferring.
