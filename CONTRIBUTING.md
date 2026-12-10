# Contributing a skill

If you have worked out a skill that does a job well with AI, we would like to share it, with your name on it.

## What to contribute

- A skill you use yourself, and that works.
- One skill per job. If the library already has a skill for that job, suggest improvements to its owner.
- Name it for what someone would start typing, for example `presentations`. No prefix. Format rules are in [AGENTS.md](AGENTS.md).

## You stay the owner

Put your name in the skill, and one link of your choice:

```yaml
metadata:
  title: Presentations
  summary: Turns your notes into a short, clear presentation.
  author: Dana Smith
  author-url: https://www.linkedin.com/in/dana-smith
  version: "1.0.0"
  tier: library
  roles: everyone
  fluency: use
  modes: collaboration
```

- Changes to your skill need your OK. When someone opens a pull request on it, a Workplace Labs maintainer tags you and waits for your answer before merging.
- Workplace Labs reviews every skill for safety and quality before it is published, and may merge an urgent safety fix without waiting.
- If we have not heard from you in two weeks, a maintainer decides.
- You can hand a skill back to Workplace Labs at any time.

## Credit, not advertising

Pip tells people who made a skill when he recommends it, and shares your link when they ask. Keep the skill itself free of pitches, pricing and calls to action.

## License

Everything here is Apache-2.0. You keep the copyright in what you contribute.

## How to submit

1. Add your skill as `skills/<name>/SKILL.md`.
2. Run `uv run scripts/build.py` and commit the result.
3. Open a pull request.

Never used GitHub? Send the skill to Workplace Labs and we will submit it with you as the author.

## Changing someone else's skill

Open a pull request and say what you changed and why. The owner decides.
