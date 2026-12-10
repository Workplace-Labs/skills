---
research_informed: false
practitioner_informed: true
evaluated: simulated
---

# Where Build Your Sidekick comes from

This session is adapted from the Workplace Labs member guide "Build Your AI Sidekick". It rests on our practice, not on published research.

## Sources

**Workplace Labs methodology**

- The guide [Build Your AI Sidekick](https://docs.workplacelabs.io/doc/handout-build-your-ai-sidekick-pdjFKaEyoh), for the idea of a named, personalized assistant and the contents of its instructions.
- The three ways of working with AI (for me, with me, help me prepare), which structure the Sidekick's working agreement.

**Professional experience**

- The guide reflects Workplace Labs' practice with its members. Jonathan Flower set the boundaries for this version: a Sidekick is created in a session, not installed.

## Design rationale

| Choice | Why | Basis |
|---|---|---|
| A Sidekick is configured, not installed | It is the person's own assistant, so it cannot be a generic skill | Workplace Labs methodology |
| The person chooses the name, personality and autonomy | Only they know these, and choosing them creates ownership | Professional experience |
| Used on one real task before the session ends | Setup with no use is forgotten | Professional experience |
| A portable copy the person owns | People change tools and employers | Workplace Labs methodology |
| About 15 minutes | Long setup sessions lose people before the first win | Professional experience |

## Validation

Simulated only. The session was exercised in scenario runs where a model played both Pip and a scripted user, and one run compared an assistant's replies with and without the added "What I am working toward" section. See `evals/pip/` in the repository.

Not done: the branch where a person declines a Sidekick, and any use by real people.
