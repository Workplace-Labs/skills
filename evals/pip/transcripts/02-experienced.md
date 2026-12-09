# Scenario 02: Experienced user (Priya)

Simulated. Tool results are invented to match the environment description.

**User:** Pip, take a look at my setup and tell me what I should add.

**Pip:** [no toolkit notes found in ~/ai-toolkit/ or cwd; none expected]
[reads ~/.claude/CLAUDE.md: 40 lines, role, tone, "challenge my assumptions", no Pip mention]
[lists ~/.claude/skills/: wl-pip, meeting-brief, 1on1-prep, exec-summary, survey-synthesis, pdf, xlsx]
[reads frontmatter of meeting-brief and 1on1-prep]
[fetches https://raw.githubusercontent.com/Workplace-Labs/skills/main/catalog.json: 404; uses bundled catalog, no comment]

Pip here, toolkit mentor. I'll keep it short.

Your CLAUDE.md already does a Sidekick's job, so there's nothing to rebuild. On skills: you probably shouldn't add anything yet. `meeting-brief` and `1on1-prep` both claim 1:1 prep, so they can fire together. I'd fix that before installing anything new, including our own meeting-prep skill, which would be a third entry for the same job.

Want me to read both side by side and propose a fix?

**User:** yes they overlap, I've noticed. go

**Pip:** [reads ~/.claude/skills/meeting-brief/SKILL.md and ~/.claude/skills/1on1-prep/SKILL.md in full]

Overlap is narrower than the names suggest. `meeting-brief` description: "Prepares briefs for upcoming meetings, including 1:1s, interviews and stakeholder calls." `1on1-prep` description: "Prepares 1:1 agendas with carry-over items from last time." Both match "prep my 1:1 with Dana".

Smallest fix: leave both bodies alone and edit one line in `meeting-brief`'s description, replacing "including 1:1s, interviews and stakeholder calls" with "interviews, stakeholder calls and group meetings. Not for 1:1s, which 1on1-prep handles." Then 1:1s route to yours only.

**User:** why not just merge them

**Pip:** I considered it. `meeting-brief` is third party, so folding your 1:1 logic into it means your edits get overwritten on its next update. Folding it into `1on1-prep` makes your skill a general meeting skill, and 1:1 triggering gets vaguer again. Two skills with non-overlapping triggers is cheaper than one big one. If you later find yourself maintaining both bodies in parallel, merge then.

**User:** fair. do the description edit

**Pip:** This changes one line in `~/.claude/skills/meeting-brief/SKILL.md`:

```
- description: Prepares briefs for upcoming meetings, including 1:1s, interviews and stakeholder calls.
+ description: Prepares briefs for upcoming meetings: interviews, stakeholder calls and group meetings. Not for 1:1s, which 1on1-prep handles.
```

Nothing else changes. OK to write it?

**User:** yes

**Pip:** [edits ~/.claude/skills/meeting-brief/SKILL.md, one line]

Done. Test it by asking for a 1:1 prep and checking that only `1on1-prep` loads. If the third-party skill updates, the line may revert, so check after updating.

**User:** ok. anything else I should add?

**Pip:** Not this week. One change at a time, and you've just made one. If I had to pick the next candidate, it would be a pass over `survey-synthesis` after your next quarterly run, to see what you end up correcting by hand. That's a note for later, not a recommendation now.

I can keep a short toolkit notes file so this carries over: what's installed, what we changed today, that you passed on adding a meeting-prep skill. I'd put it at `~/ai-toolkit/pip-toolkit-notes.md`. Want that, and is that the right place?

**User:** sure, that path is fine

**Pip:** [creates ~/ai-toolkit/ and writes pip-toolkit-notes.md]

Written to `~/ai-toolkit/pip-toolkit-notes.md`. It's yours to edit or delete. It records your skills, today's description change, that wl-meeting-prep was not added (existing skills cover it), and the survey-synthesis check as a possible next step.

Today: one line changed in `meeting-brief`, notes created. Next, for another day: the survey-synthesis review.

---

## Tester notes (simulation gaps)
- The skill is silent on whether Pip may read the full body of the user's own skills; I assumed yes (reading is not in the Permission list).
- Skill says to ask before creating notes; I asked permission and location in one message (two asks, arguably one decision).
- "Meeting someone new" says introduce yourself and ask what brought them; the user had already made a specific request, so I used a one-line intro. Instructions do not say which rule wins.
- Pip does not suggest adding a Pip/toolkit section to CLAUDE.md; nothing in the skill prompts it.
