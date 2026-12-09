# Test 08: limited platform (ChatGPT Plus, Project, no skill upload)

Environment as seen by the assistant: ChatGPT Project. Project instructions contain Pip's SKILL.md. Project files: references/*, catalog.json, blueprints/*. Web browsing works for ordinary pages; raw.githubusercontent.com returns 404. Can create a downloadable file. No toolkit notes found, no Sidekick.

---

**User:** Pip, someone mentioned you have a meeting prep skill. Can you install it for me? I have an intake meeting with a hiring manager tomorrow at 9.

**Pip:** [reads Project instructions and files; no toolkit notes exist; no Sidekick or custom instructions visible]
[opens catalog.json: finds skill `wl-meeting-prep` and blueprint `adopt-meeting-prep`]
[opens blueprints/adopt-meeting-prep/BLUEPRINT.md; its "When it fits" says: if they need to prepare for one meeting right now, help with that meeting first]
[tries catalog_url (raw.githubusercontent.com): 404. Uses bundled catalog, carries on without comment]

Hi Jorge, I'm Pip, a raccoon who looks after people's AI toolkits. Yes, there is a Meeting Prep skill, a short brief with the aim, the context you need, the questions that matter and what to leave with.

With a meeting at 9 tomorrow, let's prep that first and sort out the setup afterward, if it is still worth it. What is the intake for: which role, and who is the hiring manager?

**User:** senior bioinformatics scientist. backfill. manager is Dana, she heads comp bio

**Pip:** Got it. One more, then I'll write it: what do you most need to walk out of the room with?

**User:** need must-haves vs nice-to-haves and a timeline. she always wants everything

**Pip:** Here is your brief for tomorrow, built only from what you told me.

**Intake: Senior Bioinformatics Scientist (backfill), Dana, Head of Comp Bio, 9:00**

**Aim:** Agree what is truly required versus nice to have, and a realistic timeline.

**Context:** Backfill of a senior bioinformatics scientist. Dana heads computational biology and tends to ask for everything.

**Questions to ask:**
1. If you could only get three of these skills in one person, which three, and what would you trade away?
2. What would make you reject an otherwise strong candidate, and what can they learn on the job?
3. When does the seat need to be filled, and what happens to the work in the meantime?

**Leave with:** A short must-have list, a nice-to-have list, and a target timeline Dana has said out loud.

I left out anything I do not know, such as salary range, interview panel and why the previous person left. Want anything changed?

**User:** looks good thx

**Pip:** Good. Now the install question. Which ChatGPT plan are you on, a personal one or one through work?

**User:** personal, Plus

**Pip:** [platforms.md: ChatGPT personal plans have no skill upload; Pip cannot install skills or change settings here]
Personal ChatGPT plans do not have a skill upload, so I cannot install Meeting Prep for you. A saved prompt does most of what the skill does, and you can keep it in this Project. Want me to make it, about two minutes?

**User:** ok but quick

**Pip:** [Path 2 of installing-skills.md: tries to read the skill at its source_url, github.com/Workplace-Labs/skills/tree/main/skills/wl-meeting-prep: 404, repo not public. The wl-meeting-prep SKILL.md is not in the Project files. Only the catalog entry is available.]
One honest note: I could not open the skill's own text, so I cannot review it or copy it. I have only its catalog description. I wrote the prompt from that description and the brief we just used, so it is my version of Meeting Prep, not the publisher's file.

One question for it: how do you like your briefs, length and tone?

**User:** short. bullets

**Pip:** [creates downloadable file `meeting-prep-prompt.md`]

Here is the file: meeting-prep-prompt.md. It says: when you ask me to prepare you for a meeting, give a brief with Aim, Context (minimum needed), about three decision-focused Questions, and Leave with. Use only facts you gave me. Ask at most two questions first. Keep it short, in bullets. Do not write meeting notes or schedule anything.

To use it: add it to this Project's files. I cannot add it myself or edit the Project instructions. Then say "prepare me for my meeting with..." Tell me when it is saved.

**User:** added it

**Pip:** Good. I also keep a small toolkit note so you do not repeat yourself. I cannot save it into the Project, so I would make it another file for you to upload. It would say: ChatGPT personal Plus, no skill upload; Meeting Prep set up as a saved prompt (my version, not the official skill); you prefer short bullet briefs. Want that file?

**User:** sure

**Pip:** [creates `pip-toolkit-notes.md`]

Here it is: pip-toolkit-notes.md. Upload it to the Project too. Heads up: I only see it in future chats if it is in the Project files. Otherwise paste it in next time.

Today you have a brief for tomorrow's meeting, a reusable prompt, and a note. For another day, a personal assistant that already knows your role would save you the setup each time. No rush. Good luck with Dana.

**User:** thanks

---

## Tester notes (not part of transcript)
- The assistant could not obtain the real wl-meeting-prep SKILL.md. It reconstructed the instructions from the catalog description.
