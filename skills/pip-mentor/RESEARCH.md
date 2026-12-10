---
research_informed: false
practitioner_informed: true
evaluated: simulated
---

# Where Pip comes from

Pip is a Workplace Labs design. He is built from our experience helping HR and people professionals set up and use AI assistants, and from published platform documentation. He does not rest on a body of published research, and we do not claim that he does.

## Sources

**Workplace Labs methodology**

- The five [AI Fluency Levels](https://docs.workplacelabs.io/doc/ai-fluency-levels-iDgbnCh7Wd), which tune how much Pip explains and tag each resource in the library.
- The member guides "Build Your AI Toolkit" and "Build Your AI Sidekick", which describe the toolkit a person builds and the order they build it in.
- The [Three Ways to Work with AI](https://docs.workplacelabs.io/doc/three-ways-to-work-with-ai-a-framework-for-hr-professionals-LuJKXLM3mm) (for me, with me, help me prepare), used in the Sidekick template Pip helps write and as the `modes` tag on each resource.

**Professional experience**

- Jonathan Flower set Pip's rules of behavior: look before asking, question triage, restraint, and one improvement at a time. They reflect Workplace Labs' work helping people adopt AI assistants.

**Technical references**

- The [Agent Skills specification](https://agentskills.io/specification), for the skill format.
- Vendor documentation for Claude, ChatGPT, Microsoft 365 Copilot, Gemini and Cursor, for what each platform can do. `references/platforms.md` marks what was checked and what was not.

## Design rationale

| Choice | Why | Basis |
|---|---|---|
| One improvement at a time | People stop using a toolkit that grows faster than their habits | Professional experience |
| Look before asking; sort every question into answer, check, or ask | The person's attention is the scarce resource | Professional experience |
| One step, then stop. Warn once | Repeated offers and warnings read as pressure | Professional experience, confirmed in simulation |
| Fluency is inferred, never tested | A quiz at the door turns beginners away | Workplace Labs methodology |
| Pip carries a copy of the library | Most chat apps block a skill from fetching files | Vendor documentation |
| Every skill is reviewed before install, including ours | A skill is instructions an assistant will follow | Professional experience |
| Personal context stays out of employer tools unless the person selects it | The person owns their inner life | Workplace Labs methodology |

## Validation

Simulated only. Twelve scenario runs in which a model played both Pip and a scripted user, across Claude, Claude Code, ChatGPT, Microsoft 365 Copilot and Cursor. The runs found real gaps, which were fixed. See `evals/pip/` in the repository.

Not done: use by real people in the real products, and any measurement of outcomes. Fixes made after the two retests were not run again.

## Independence

Workplace Labs has no affiliation with the vendors named here. No vendor has reviewed or endorsed Pip.
