---
id: karpathy-agentic-coding
name: Agentic Coding (from a Karpathy talk)
kind: prompts
summary: "Ten prompts for people using an AI coding agent: inspect, write a spec, work in test loops, debug, simplify, review and verify."
by: Workplace Labs, based on Andrej Karpathy's work
url: https://github.com/Workplace-Labs/keypop/blob/main/kits/karpathy-agentic-coding.snippets.json
license: MIT
roles: [developer]
fluency: integrate
modes: [delegation, collaboration]
verdict: with-care
reviewed: "2026-12-10"
---

## What you get
Prompts named Inspect, Spec, Loop, Debug, Ratchet, Steer, Simplify, Checkpoint, Review and Verify, each marked "(Karpathy)". Workplace Labs wrote them after his Sequoia Ascent 2026 talk "From Vibe Coding to Agentic Engineering" (https://www.youtube.com/watch?v=96jN2OCOfLs). He did not write or endorse them. The themes of specs, verification and human oversight match his published summary of the talk; the step lists are Workplace Labs' own.

## Recommend when
- They use a coding agent that can read and run their code, and accept its work without much checking.
- Long agent sessions drift or end with unproven "done" claims.

## Skip when
- They do not write or maintain software.
- Their AI chat cannot open files or run commands: most of these assume it can.

## Watch out
- Loop tells the agent to work on its own and run checks. It stops for destructive actions, credentials and major decisions, but that is only an instruction. Use version control and keep permission prompts on.
- Plain text only, no scripts in the kit file.
- Read at Workplace-Labs/keypop f1cad33 (latest commit 2026-10-14); kit file last changed 2026-07-11. Checked against karpathy.bearblog.dev/sequoia-ascent-2026/, which he says is AI-generated from the transcript and that he read.

## Start with
Verify (Karpathy): paste it after the agent says it is finished, to get commands run, results and what was not checked. Copy its "text" from the kit file at the url above.
