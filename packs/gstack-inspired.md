---
id: gstack-inspired
name: gstack-Inspired Stages
kind: prompts
summary: Five prompts that take a product idea through hard questions, a scope call, a build plan, a review gate and a pull request note.
by: Workplace Labs, based on Garry Tan's work
url: https://github.com/Workplace-Labs/keypop/blob/main/kits/gstack-inspired.snippets.json
license: MIT
roles: [developer, founder]
fluency: guide
modes: [collaboration, preparation]
verdict: recommend
reviewed: "2026-12-10"
---

## What you get
Office Hours (six questions, one at a time, then a design brief), CEO Review (recommends expand, selective or hold, and you choose), Eng Lock (build plan you approve), Review Gate (findings and a pass or block status, no edits), Ship (writes the pull request note). Workplace Labs wrote them after Garry Tan's gstack (https://github.com/garrytan/gstack). Not affiliated with or endorsed by him.

## Recommend when
- They have a product or internal tool idea and have not tested who needs it: Office Hours works in any AI chat, no code needed.
- They build with AI and want a stop between deciding, planning, building and shipping.

## Skip when
- The task is a small fix: five stages is too much.
- They want browser testing or command blocking. These prompts cannot do that.

## Watch out
- Each stage after the first expects the earlier result in the same chat. CEO Review, Eng Lock and Ship stop if it is missing.
- Eng Lock, Review Gate and Ship assume a code repository.
- Simpler than the original, for example three scope choices where gstack has four. gstack itself is a large install; this card does not cover it.
- Plain text only, no scripts. Read at Workplace-Labs/keypop f1cad33 (latest commit and kit file change 2026-10-14). Source checked at 9380a2d (2026-12-10).

## Start with
Office Hours, before anything is built. Copy its "text" from the kit file at the url above, paste it into a chat and describe the idea.
