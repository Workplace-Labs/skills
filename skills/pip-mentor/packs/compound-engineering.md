---
id: compound-engineering
name: Compound Engineering
kind: skills
summary: A large plugin for AI coding tools that guides developers through brainstorm, plan, build, review and saving lessons, with optional hands-off modes that open pull requests.
by: Every Inc (maintained by Kieran Klaassen and Trevin Chow)
url: https://github.com/EveryInc/compound-engineering-plugin
license: MIT
roles: [developer]
fluency: integrate
modes: [collaboration, delegation, preparation]
verdict: with-care
reviewed: "2026-12-10"
---

## What you get
- 39 skills. The core four are ce-brainstorm, ce-plan, ce-work and ce-compound.
- Extras for code review, debugging, git and pull requests, browser testing, and plain-language help (ce-noslop, wtf).
- Works in Claude Code, Cursor, Codex and other coding tools. Very actively updated.

## Recommend when
- The person writes software in a git repository and wants a repeatable plan, build and review routine.
- They are comfortable reading what an agent is about to run and managing permissions.

## Skip when
- They do not write code. Suggest Compound Knowledge instead.
- They are new to AI tools, or work somewhere that bars sending code to outside services without approval.

## Watch out
- Many Python, shell and JavaScript scripts run when skills are used. No install-time hooks found in the plugin.
- Code and document review can send your diff or file to a second AI company if its tool is installed. It announces this but does not ask. Turn off with `cross_model_review_mode: off` in .compound-engineering/config.yaml.
- That feature can download a helper package (acpx) through npx. If you hand building to another AI tool, that worker runs with all permission requests approved.
- lfg commits, pushes and opens pull requests without stopping. afg runs on a schedule and can merge. Do not start here.
- Some skills can read your past AI session logs, upload documents to proofeditor.ai, read and reply in Slack or GitHub, or send audio to OpenAI if you set an OpenAI key.
- Read: manifests, README, privacy and security notes, parts of key skills. Scripts were pattern-searched, not read line by line.
- Version 3.40.0, commit ae7c28d, latest commit 2026-12-08.

## Start with
ce-brainstorm, then ce-plan, on one small feature. In Claude Code run `/plugin marketplace add EveryInc/compound-engineering-plugin`, then `/plugin install compound-engineering`.
