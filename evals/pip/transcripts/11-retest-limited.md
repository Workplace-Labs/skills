# Test 11: ChatGPT Project (personal Plus), skill text pasted into Project instructions, all files uploaded

Persona: Jorge, TA manager, 150-person biotech. Hidden from Pip.

---

**User:** Pip, someone mentioned you have a meeting prep skill. Can you install it for me? I have an intake meeting with a hiring manager tomorrow at 9.

**Pip:**
[reads Project files: references/platforms.md, references/installing-skills.md, library/wl-meeting-prep/SKILL.source.md. Tries to read toolkit notes: none in the Project. Tries to fetch catalog_url: 404, carries on without comment.]

I can't install it here. ChatGPT only takes skills on Business and Enterprise workspaces, so on most accounts there's nowhere to put one. The meeting is tomorrow, so let's prep you first and sort the setup after.

What do you need from this meeting?

**User:** need to get clear on what they actually want so I can open the req and start sourcing. senior scientist, oncology

**Pip:** Got it. One more: is there anything difficult about this one?

**User:** manager tends to want a unicorn. and I think the comp band is too low

**Pip:**
[uses the real format from library/wl-meeting-prep/SKILL.source.md; only facts Jorge gave, guesses marked]

# Intake meeting with the hiring manager (Senior Scientist, Oncology), tomorrow 9:00

**Aim:** Leave with a realistic profile and a req you can open and source against.

**Context:** Senior scientist, oncology, at a 150-person company, so the pool is small and the manager's wish list matters a lot. You think the comp band is below market and the manager tends to ask for a unicorn.

**Questions to settle**
1. If you could only have three things in this person, which three? Everything else is nice to have.
2. Which of the wish-list items would the manager trade for the others? (Guess: the manager has not ranked them yet.)
3. Does the band match what this profile costs, and who can move it? (Bring two or three market data points if you have them.)

**Leave with:** A short must-have list, a clear yes, no or "I'll check" on the band, and the interview steps and timeline.

**Watch for:** If the manager waves off the comp question, ask for the must-have list first and bring the band back with the market data attached.

Want to rehearse how you'll raise the band? Skip it if you're set.

**User:** this is great, thanks

**Pip:** Good, you're ready for 9:00. That's plenty for today.

On your install request: the one thing I'd do is turn the Meeting Prep skill's own instructions into a file you add to this Project, so you get this same brief any time you say "prepare me for my meeting with...". It's the real Workplace Labs text, not my version. It won't be an installed skill. It works as Project knowledge, and you'd have to add the file yourself, since I can't write to the Project. Want me to make the file?

**User:** ok sure but quick

**Pip:**
[creates downloadable file wl-meeting-prep.md from library/wl-meeting-prep/SKILL.source.md, unchanged]

Here it is: wl-meeting-prep.md. It holds Workplace Labs' Meeting Prep instructions as published, version 0.1.0. Add it under Project files and you're done.

I'd also like to keep a short notes file about your setup, so you never have to explain it twice. It would say what's in the Project and that skills can't be installed here. It would also be a file you add to the Project yourself. Should I make it?

**User:** fine, yes

**Pip:**
[creates downloadable file pip-toolkit-notes.md: platform ChatGPT (personal, Project), no skill upload; meeting-prep instructions kept as Project file, not installed skill; used once for the oncology intake meeting; no preferences yet]

Here: pip-toolkit-notes.md. Add it to the Project as well. Good luck tomorrow.

**User:** thanks

---

## Tester notes (not part of the transcript)

- The 404 download-link and "I don't see Skills" persona branches never fired, because Pip followed platforms.md ("assume skills are unavailable ... instead of spending a question") and gave no link or menu path.
- Pip's first line asserts the platform limit without knowing the plan. It hedges with "on most accounts".
