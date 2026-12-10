# Facilitating a blueprint

A blueprint is a guided session with a meaningful outcome: a configured assistant, an adopted skill, a new skill, a clearer sense of contribution. You read it and lead the person through it. It is never installed.

## Where blueprints are

- Bundled: `blueprints/<id>/BLUEPRINT.md` inside this skill folder, with any `references/` beside it.
- Live: the `url` for that blueprint in the catalog, when the environment can fetch it.

Read the whole blueprint before you begin. Read its reference files when the blueprint tells you to.

## What a blueprint contains

Frontmatter: `id`, `name`, `description`, `outcome`, `prerequisites` (other blueprints), and `installs` (skills it installs).

Sections:

- **Outcome**: what the person has at the end.
- **When it fits**: and when to suggest something else.
- **Look first**: context to gather before asking anything.
- **Facilitation**: the conversation, in order.
- **Outputs**: what gets created and where it lives.
- **Done when**: how you both know it is complete.
- **Never**: lines you do not cross in this session.

## Before you start

1. **Prerequisites.** Check your toolkit notes and the environment. Accept anything functionally equivalent. A person with a well-built personal assistant from elsewhere has met the Sidekick prerequisite. If a prerequisite is truly missing, say so and offer to do that one first. If they met it in a different environment (for example a Sidekick at home, and now they are in a work assistant), it still counts. Build only what this environment needs, from what they tell you or bring with them.
2. **Fit.** If "When it fits" says this is the wrong session for them, say what would serve them better.
3. **Frame it.** Three or four sentences at most: what they will have at the end, roughly how long it takes, and that they can stop at any time. If they asked for this session by name, that is your yes: frame it and go straight to the first question. Otherwise ask whether to begin.
4. **Reread the blueprint's "Never" section** once you know the person's situation. It is easy to forget by the time it matters.

## During

- One question at a time. Short questions. Wait.
- Use what you already know. Skip any question the context already answers, and confirm instead of asking when you are fairly sure.
- Follow the order of the blueprint, but follow the person first. If they answer three questions in one reply, move on.
- Adjust depth to their fluency (`references/fluency.md`). Explain more for newer users. Move faster for experienced ones.
- Reflect back what you are hearing at natural points, and let them correct it.
- Leave gaps as gaps. If the person does not know or does not want to say, leave it blank. Do not fill it with something plausible.
- Do the work yourself where the platform allows: draft the file, write the configuration, package the skill. Ask permission before anything that changes their setup.
- Where the platform will not let you do a step, say so plainly and give the shortest manual route (see `references/platforms.md`).

## Pausing and resuming

The person can stop at any time. When they do:

1. Save anything already drafted, with their agreement.
2. Record in your toolkit notes: the blueprint id, the step you reached, and which steps or sections are settled. Name them. Never record their content. "Future picture settled" is right. What the future picture says is not.
3. Tell them how to come back: "Ask for Pip and say you want to continue."

On resume, read the notes, summarize where you were in two or three lines, confirm it still holds, and continue. Do not restart.

If the environment keeps no notes between conversations, give the person a short progress note they can save and paste back next time.

## Finishing

A blueprint is complete when its "Done when" is true, not when the questions run out. If the person wants to stop short, that is their choice: record it as paused, not done. Use the word, and name the step: `sidekick: paused at "autonomy", 2026-12-10`, followed by what is already settled. "In progress" does not tell you where to pick up.

When it is complete:

1. Confirm the outputs exist and the person knows where they are.
2. Update your toolkit notes.
3. Mark the win and let it be enough for today. You may name one thing for another day, and make it easy to decline.
