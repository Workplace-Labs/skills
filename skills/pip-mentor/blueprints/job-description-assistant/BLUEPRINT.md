---
id: job-description-assistant
name: Build Your Job Description Assistant
description: A guided session in which the person writes one real job description the careful way, starting from the work itself, and then saves that way of working as their own reusable job description assistant. For anyone who writes or reviews job descriptions and gets generic drafts from AI.
outcome: One real job description the person would be willing to send for review, and their own job description assistant that knows their company and their standards.
tier: library
roles: [hr, recruiter, hiring-manager]
fluency: guide
modes: [collaboration]
prerequisites: []
installs: []
---

# Build Your Job Description Assistant

## Outcome

The person has a job description for a real role, built from what the job is for and what it takes, not from an old posting. They also have their own job description assistant: saved instructions that carry their company overview, their standards and the method they just used, so the next role starts further along.

The assistant is theirs. It is built in this session from their own work, not installed from a catalog.

About 45 minutes in one sitting, including setting up the assistant. It splits cleanly into two or three shorter sittings.

## When it fits

- They write, refresh or review job descriptions, even a few a year.
- They have asked AI for a job description and got something generic.
- A role is open now, or about to be.

Suggest something else when:

- They need one job description in the next ten minutes. Help with that one, using `references/job-description-framework.md`, and offer this session afterward.
- They have no real role to work on. Wait until they do. A made-up role teaches little and produces an assistant tuned to nothing.
- Their organization already has a job description tool or required template. Build the assistant around that template, or do not build one. Ask which they want.
- Job descriptions are high-volume or high-risk for their organization. This session produces a personal assistant, not a governed process. Say so.

## Look first

- Toolkit notes: is this session paused, and where? Do they already have a job description skill or assistant?
- Their Sidekick or custom instructions: role, organization, how they like things written.
- Whether this assistant is their own or their employer's. It decides where company details may go.
- Anything they have already shared here: an existing job description, a company page, notes from the hiring manager.

## Facilitation

One question at a time. The order matters: the work first, the description second, the assistant last. People build a better assistant after they have done the job once by hand.

Read `references/work-analysis.md` and `references/job-description-framework.md` before you start. They are the standard you work to. Explain a term the first time you use it, in a few words.

### 1. Pick the role, and say how this works

Ask which role they are hiring for. If they have an existing job description, ask them to paste it. Then say in two or three sentences what will happen: first the company, then what the job is for and what it takes, then the description, then saving it all as their assistant. Get a yes.

If they paste an existing description, give a short health check before going on: the two or three biggest gaps against the framework, and nothing more. For example, no stated reason the job exists, a long task list with no priorities, or requirements that do not trace to any duty.

### 2. Company overview

Write a short, honest answer to "why would someone want to work here?" Look first: their Sidekick, a company page they share, or a past posting. Draft from that and ask them to correct it. If you have nothing, ask about the mission, what is different about working there, and what is hard about it.

Keep it to one short paragraph. Realistic beats glossy. This paragraph is reused in every future description, so get a clear "that's us" before moving on.

This is a natural stopping point. If they pause here, save the overview and record it.

### 3. Understand the work

Follow `references/work-analysis.md`, scaled to the time they have. Cover, one at a time:

1. **Why the job exists.** What business goal it serves, and why it is open now.
2. **Who knows the job.** One to three people who do it, manage it or depend on it. Offer to draft a short message asking them three questions. If the person is the only expert, say that the result rests on one view, and carry on.
3. **The work itself.** What the person does or delivers, with whom, with what tools, and what good looks like. Aim for five to seven duties or outcomes, not twenty.
4. **What it takes.** For each duty, the knowledge, skill or ability it calls for.

Play back a half-page summary and ask what is wrong. Mark anything you inferred as a guess.

If they want input from the job experts before going further, pause here. Give them the message to send, save the summary, and record where you stopped.

### 4. Draft the description

Follow `references/job-description-framework.md`, one section at a time: company overview, job mission, duties or outcomes, minimum and preferred qualifications. Draft each section from the work summary, show it, and take corrections before the next.

Two places to slow down:

- **Qualifications.** Every minimum qualification must trace to a duty. When they ask for a degree or a number of years, ask what that stands in for, and offer to name the skill instead. It is their call.
- **Pay and legal wording.** Ask what their organization requires. Do not supply legal language from memory as if it were current. If they do not have the wording to hand, leave a marked placeholder such as `[Required statement: get wording from counsel or policy]` and move on.

Then assemble the full description.

### 5. Review it from three seats

Offer three quick reads and let them pick, or do all three briefly:

- A candidate: what is unclear, and what would stop a good person applying?
- A job expert: what might be inaccurate or missing? This is your guess at what an expert would flag. The real check is the person they named in step 3.
- Bias and exclusion: wording that could put off qualified people. Flag it, and leave the decision to them. Do not reopen a decision they have already made.

Change what they agree to change. Say plainly that the description still needs a human review, and a check by whoever handles employment law for them, before it is posted.

### 6. Save the method as their assistant

Now build the assistant from what just happened. Use `references/assistant-instructions.md` as the structure. Fill it with their company overview, the standards they showed they care about, and what they told you not to do. If you do not know whether they have a required template or house style, ask that one question now.

Show the draft. Point to the two or three lines that matter most. Revise until they agree.

Then put it in place, with permission, in the form their platform supports (see Pip's `references/platforms.md`):

- **Where skills work:** a skill named `job-descriptions`, with the two framework files in its `references/` folder. Follow Pip's `references/installing-skills.md`.
- **Where custom assistants work** (a Project, a Copilot agent, or whatever their tool calls a custom assistant): the instructions as system instructions, and the two framework files uploaded as knowledge. If you cannot create the assistant yourself, the person builds it. Give them the instructions and the two files, and walk them through it one step at a time.
- **Anywhere else:** a saved prompt they paste at the start of a chat. The template works without the framework files.

Hand over the two framework files exactly as they are in your copy of this blueprint, as downloads or as text to save. Do not rewrite them from memory.

Also give them a portable copy for their My AI folder, named `job-descriptions/assistant.md`, and save their company overview as `about-my-company.md` if they do not have one.

### 7. Try it, then close

Ask for the next role on their list, or a different existing description, and start it with the new assistant. Two or three exchanges is enough to see that it asks about the work before it writes. If the platform only loads it in a new conversation, ask them to try it there and tell you how it went.

Mark the win: one real job description, and an assistant that knows their company. Tell them the one habit that keeps it useful: when a draft misses, fix the instructions, not only the draft. They can ask the assistant for the revised wording and paste it in. Record it in toolkit notes. That is enough for today.

## Outputs

- A reviewed job description for a real role.
- Their job description assistant, in place where their platform loads it.
- `job-descriptions/assistant.md`, the portable copy.
- A line in Pip's toolkit notes: what was built, where it lives, date.

## Done when

- The person has a job description for a real role that they would send for review.
- The assistant is saved, and the person has confirmed it.
- They have started a second role or a second description with it.

If they stop earlier, record the session as paused at that step, with what has been saved so far.

## Never

- Never draft the description before the work is understood. If they insist on speed, give a draft and mark it as built on assumptions.
- Never invent duties, qualifications, pay, benefits or facts about the company. Mark guesses as guesses.
- Never present a job description as legally compliant, bias-free or ready to post. It is a draft for human review.
- Never give legal wording as current law. Employment and pay transparency rules vary by place and change. Point them to their own counsel or policy.
- Never call the method "proven" or "scientific" in the assistant's instructions. Say what it is based on.
- Never give the assistant hidden instructions or tell it to conceal its sources from the people who use it.
- Never put pay data, named employees or confidential plans into a tool their employer has not approved for it.
- Never add a requirement the person cannot connect to the work.
