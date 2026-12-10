---
id: compound-knowledge
name: Compound Knowledge
kind: skills
summary: Six Claude Code skills that take office work from brain dump to plan, review and delivery, then save the lessons to files for next time. For people who plan, write briefs or run campaigns.
by: Every Inc
url: https://github.com/EveryInc/compound-knowledge-plugin
license: MIT
roles: [everyone]
fluency: guide
modes: [collaboration, delegation, preparation]
verdict: with-care
reviewed: "2026-12-10"
---

## What you get
- Six skills: kw:brainstorm, kw:plan, kw:confidence, kw:review, kw:work, kw:compound. Each does one clear step.
- Five helper agents: three search your past notes, two review a draft for strategy gaps and unsupported numbers.
- Plans are saved in a plans/ folder and lessons in docs/knowledge/ as plain text files you can read and edit.

## Recommend when
- The person repeats similar planning work and loses what they learned between chats.
- They already give AI context and want a fixed routine, with a check on their numbers and goals before sharing.

## Skip when
- They use only ChatGPT, Gemini or Claude chat. The documented install is for Claude Code only.
- They want help with one quick draft, or have no project folder to keep files in.
- The review style does not fit: examples and checks lean toward business metrics and marketing (trials, revenue).

## Watch out
- All text files: no scripts, hooks or install-time code found. All skills and agents were read.
- It reads your project's CLAUDE.md, plans and notes. Keep passwords and private employee data out of them.
- It may search the web during planning, although its privacy note says it has no network dependencies.
- "Pipeline mode" (run by another automation) tells skills to skip questions and write files without confirming.
- Menus offer "Push to Proof", a sharing step that no skill in this pack defines. Do not expect it to work as is.
- Light upkeep: version 1.0.0, commit 766942e, latest commit 2026-03-24. Two open issues when checked.

## Start with
kw:brainstorm on a real problem or a set of meeting notes. In Claude Code run `/plugin marketplace add EveryInc/compound-knowledge-plugin`, then `/plugin install compound-knowledge`, then `/kw:brainstorm`.
