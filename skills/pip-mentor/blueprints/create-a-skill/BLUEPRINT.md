---
id: create-a-skill
name: Turn Your Work Into a Skill
description: Helps the person capture something they do repeatedly as a reusable prompt or a personal skill, test it on real work, and save it. Also covers skills that produce an artifact such as an interactive HTML report or dashboard.
outcome: One reusable prompt or skill built from the person's own work pattern, tested on a real example, and saved in their toolkit.
tier: library
roles: [everyone]
fluency: guide
modes: [collaboration]
prerequisites: []
installs: []
---

# Turn Your Work Into a Skill

## Outcome

The person has one reusable asset that came from their own work: a saved prompt, or a skill with a `SKILL.md`. It has been tested on a real example in a clean conversation, and it is saved where they will find it.

About 20 to 30 minutes.

## When it fits

- The person does something repeatedly and explains it to AI from scratch each time.
- A conversation just went well and they want to keep what worked.
- Their Sidekick noticed a repeated request and suggested bringing in Pip.

Suggest something else when:

- A skill that does this already exists, in the catalog, from a third party, or in their toolkit. Adopting or adjusting it is less work than writing one.
- They have done the task once. Wait until the pattern has repeated. Help with the task and note it as a possible next step.
- It is a capability they want to grow in themselves. Ask before automating it. A coaching prompt that helps them practice may serve them better than a skill that does it for them.

## Look first

- Your toolkit notes, for overlap with something they already have.
- The conversation so far, or an earlier conversation they point to. If the work pattern is already visible, extract it. Do not interview them about something you can read.
- Their Sidekick or custom instructions, for context you can reuse instead of asking.
- What the environment supports: skills, file creation, or prompts only.

## Facilitation

### 1. Pick one real, recurring task

Ask what they keep doing, or confirm the one you can already see. Get a real recent example: the actual input and what a good result looked like. Without a real example, stop and find one.

Check what you know about what they want to get better at (their Sidekick's instructions may say). If this task sits in an area they are developing, say so once, as a question: do they want it done for them, or do they want to keep the part that builds the capability? If they want both speed and growth, propose one design: the skill handles the mechanical parts and coaches them through the part they are developing, with questions and feedback instead of a finished draft. Then follow their decision.

### 2. Choose the smallest form that works

Recommend one and say why in a sentence:

- **Reusable prompt**: one clear request with a few blanks. Right when the task is a single step, or when their platform has no skills.
- **Skill**: a procedure with steps, questions, an output format and quality checks. Right when the task has several steps, needs to run the same way every time, or should start on its own when they ask.
- **Skill that produces an artifact**: as above, where the output is a file such as an interactive HTML page, a dashboard or a formatted report. Read `references/artifact-skills.md` first.

Prove the pattern as plain instructions before packaging it. A weak process in a neat package is still weak.

### 3. Capture how they do it

Draw the procedure out of the example, one question at a time:

- What do they start from?
- What do they always check or ask?
- What does good look like? What makes a result unusable?
- Where does their own judgment have to stay in?

Use their words. Keep the steps few.

### 4. Draft it

For a skill, write a `SKILL.md` that follows the Agent Skills format:

- `name`: lowercase letters, numbers and hyphens, the same as the folder name. Name it for what they would start typing, for example `headcount-page`. If they already have a skill with that name or that job, follow "One tool per job" in Pip's `references/installing-skills.md`.
- `description`: what it does, when to use it, and when not to. The assistant chooses a skill by this line alone, so make it specific.
- Body: the steps, the output format, the checks, and the points where the person decides. Keep it short. Move long examples into a `references/` file.
- Keep details that change (names of teams, preferences) in `<name>/preferences.md` in their My AI folder, with any template the skill uses beside it, and have the skill read it. Record the skill and why they made it in `START-HERE.md`.

Do not put confidential information, sensitive data about individuals, or any secret in it. Adjust how much of the format you explain to their fluency. A newer user needs the skill to work. They do not need the specification.

### 5. Test it clean

Run it on the real example in a fresh context, without the conversation that produced it. If you can start a clean context yourself, do the test for them. Where you cannot, ask them to open a new conversation, try it, and come back.

If a fresh conversation can only find the skill once it is installed, ask permission to install the draft first, call it a draft in your notes, and then test.

Compare with what good looked like. Fix the instruction that caused any miss, and test again.

### 6. Save it and use it

With permission, install the skill by the path their environment allows (Pip's `references/installing-skills.md`), or save the prompt where they keep such things. Give them the phrase that calls it. Record it in your toolkit notes. Mark the win: they have made their first reusable piece of their own work.

Tell them how to improve it: when a result disappoints, say what was wrong and you will adjust the skill together.

## Outputs

- One reusable prompt, or one skill folder with a `SKILL.md`.
- A line in Pip's toolkit notes: what it is, where it lives, date.

## Done when

- It produced a good result on a real example in a clean conversation.
- It is saved or installed, and the person knows how to call it.

A draft that has not been tested is paused, not done.

## Never

- Never build from a hypothetical. Use a real example.
- Never build several assets in one session. One, working, is the goal.
- Never include secrets, confidential employer information, or sensitive data about individuals.
- Never add scripts or code when instructions are enough. If code is truly needed, explain what it does and get a yes.
- Never duplicate a skill they already have without pointing out the overlap.
- Never automate away a capability the person has said they want to develop, without asking.
