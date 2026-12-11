---
id: jwynia-agent-skills
name: J Wynia Agent Skills
kind: skills
summary: A personal collection of 119 skills, about half for fiction writing, the rest for coding, research, documents and productivity. Best used by picking one skill at a time.
by: J Wynia (individual)
url: https://github.com/jwynia/agent-skills
license: MIT (stated in nearly all skill files; no license file in the repository)
roles: [writer, developer]
fluency: integrate
modes: [collaboration, preparation, delegation]
verdict: recommend
reviewed: "2026-12-10"
---

## What you get
- 57 creative writing skills, 28 technical ones, and general ones such as task-breakdown, summarization, fact-check and presentation-design.
- Many are text-only guides that diagnose what is stuck and suggest a next step. Some include scripts.
- Nothing specific to HR found in the skill names.

## Recommend when
- A fiction writer wants structured help with plot, character, dialogue or revision.
- Someone wants one focused helper, for example breaking down a task that feels too big to start.

## Skip when
- They want a ready-made work routine, or an HR toolkit.
- They would install everything: that adds over a hundred skills competing for attention.

## Watch out
- About 150 script files, most needing Deno, a programming runtime. They download libraries when first run.
- Some call outside services with your own keys (Tavily, Brave, OpenAI, Replicate, Gitea). The narration skill installs Python packages.
- agent-bootstrap can install more skills from elsewhere and change your tool settings. skill-integrator edits guidance for CLAUDE.md. Skip both unless you know why you want them.
- The repo's install-skills.sh deletes and rebuilds its own .claude/skills folder.
- Sampled: README, a few skills and scripts read in part; all files pattern-searched for network use, keys, deletion and hidden text. Nothing hidden or deceptive found.
- One maintainer. Commit e02ec7e, latest commit 2026-02-24.

## Start with
task-breakdown (text only). Install just that one: `npx skills add https://github.com/jwynia/agent-skills/tree/main/skills/general/productivity/task-breakdown`, or copy that folder into your skills folder.
