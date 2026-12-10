---
id: caveman-prompting
name: Concise Output (Caveman-based)
kind: prompts
summary: Seven prompts that make an AI answer briefly while keeping commands, numbers and constraints exact. Mostly for people using coding agents.
by: Workplace Labs, based on Julius Brussee's work
url: https://github.com/Workplace-Labs/keypop/blob/main/kits/caveman-prompting.snippets.json
license: MIT
roles: [developer]
fluency: guide
modes: [delegation, collaboration]
verdict: recommend
reviewed: "2026-12-10"
---

## What you get
Concise (cut filler, keep facts exact), Task, Compress (shorten a prompt), Debug, Review, Verify and Handoff. Workplace Labs wrote them from the idea behind Julius Brussee's caveman project (https://github.com/juliusbrussee/caveman). He did not write or endorse them. They give normal concise English, not caveman speech. The original is now a larger installable tool with skills and a local proxy.

## Recommend when
- They complain that answers are long, padded or hard to scan.
- They want short debug reports, review findings or handoff notes from a coding agent.

## Skip when
- They are learning a topic and need explanation.
- Their problem is vague answers, not long ones.

## Watch out
- Compress rewrites your prompt. Read the result before using it: lost context can make answers worse. The caveman README says its own voice never rewrites user prompts.
- Task ends with "then execute", so a coding agent will start making changes.
- Plain text only, no scripts or installs. The caveman project itself is Apache-2.0 and installs software; this card does not cover it.
- Read at Workplace-Labs/keypop f1cad33 (latest commit 2026-10-14); kit file last changed 2026-07-11. Source checked at c5fea1e (2026-12-08).

## Start with
Concise (Caveman): paste it at the start of a chat. Copy its "text" from the kit file at the url above.
