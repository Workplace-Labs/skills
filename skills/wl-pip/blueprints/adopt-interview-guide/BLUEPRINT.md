---
id: adopt-interview-guide
name: Build Your First Structured Interview
description: A session that installs the Structured Interview Guide skill by Dave Dubin, PhD, teaches it about the person's company and interview standards, sets up the Structured Interview Maker app in their browser with their own Claude API key, and builds one real interview for a job they are hiring for. For hiring managers, recruiters and HR people who interview from gut feel or from a list of favorite questions.
outcome: One structured interview guide for a real open job, and an interview skill that knows the person's company and its hiring standards.
prerequisites: []
installs:
  - my-interview-guide
---

# Build Your First Structured Interview

## Outcome

The person has a structured interview guide for a real job: the same questions for every candidate, follow-up probes, and a rating scale of observable behaviors. The skill that wrote it knows their company, their interview standards and what their past guides look like, so the next guide starts closer to done.

About 25 minutes today, including getting an API key. Scoring notes after a real interview is a return visit.

## When it fits

- A job is open now, or about to be, and they will interview for it.
- Different interviewers ask different questions, or scores are hard to compare.
- They have asked AI for interview questions and got a generic list.

Suggest something else when:

- They have no real job to hire for. Wait until they do.
- Their organization already has a structured interview program or a vendor tool they must use. Offer to tune the skill to that template, or leave it alone. Ask which.
- They want one question in the next five minutes. Give it, using the skill's quick question, and offer this session afterward.
- They want help deciding who to hire. The skill gives scores and evidence. People decide.

## Look first

- Toolkit notes: is the skill installed? Is this session paused, or is a return visit pending?
- Their Sidekick or custom instructions: their role in hiring, their company, how they like things written.
- A company overview. If they built a job description assistant with you, it has one. Reuse it. Do not ask again.
- The job. A job description from an earlier session is the best start.
- Whether another interview skill or tool is already installed.

## Facilitation

### 1. Pick the job

If they named a job, skip the question. Otherwise ask which job they are hiring for, and its level. Ask for the job description if they have one, and say once that a more specific description gives a more specific interview.

### 2. Review and install

Follow `references/installing-skills.md`. Say what the skill does in two sentences: it builds an interview from the job, with a rating scale for every question, and it helps score notes afterward. It never decides who to hire and never asks about personal characteristics. Credit the author in one line: it is by Dave Dubin, PhD, of People Strategies. That line is the credit for this session, so do not repeat it when you hand over the guide. Get a yes, then install by the path the environment allows.

### 3. Ask what the skill should know, lightly

Ask at most three questions, one at a time. Skip any that their Sidekick, your notes or this conversation already answers. Take whatever they have, and never make them go and find a document.

1. Does your company have competencies or values that every interview has to cover?
2. Do you have an interview policy, a rating scale or a scorecard template you are expected to follow?
3. What is the hardest part of this job, the thing people leave it or struggle in it over?

"No" and "not sure" are good answers. Move on.

### 4. Save what you learned

Read the three context files in the skill's `references/` so you know the lines, then fill in what you have. Do not ask more questions now.

- `my-company.md`: the company overview you already have, and what they said is hard.
- `my-interview-standards.md`: required competencies or values, and any policy, scale or template. If they pasted a policy, summarize it in plain words.
- `## My preferences` in the skill: the jobs they hire for most. Their role stays in their Sidekick.

Show what you will write and where, and get a yes. Leave blank lines blank. If you cannot edit the installed skill, keep the text for the next step and give them the filled-in files to keep.

If something in their policy conflicts with the skill's rules, for example a required question that asks about something on the fairness list, point it out once, kindly. The decision about their policy is theirs. The skill still follows its own rules.

### 5. Set up the app

Follow the skill's `references/app-setup.md`, one step at a time: make their copy of the app with the company context in it, walk them through getting a Claude API key, and open it.

Say up front, in two sentences, that the app needs their own API key, that it is separate from any Claude subscription, and that use is charged to their API account. Never ask for the key and never accept it in this conversation.

If they do not want an API key, cannot get one, or you cannot create files here, skip the app without fuss. Build the guide in conversation with the skill's full guide steps, say "here is what the skill gives you" when you show the competencies and the guide, and carry on at step 7.

### 6. Build the real guide, in the app

They enter the real job and build the interview in the app. You stay with them. If the app shows an error, ask them to read it to you and use the table in `references/app-setup.md`.

When the draft is on their screen, suggest one change so they see it can be revised: "Is there a question there you would not ask this way? Ask it to change that one." Then they finalize it and download the blank guide.

If they are in a hurry, stop once the guide is downloaded.

### 7. If the job description was thin

This step replaces the skill's own note about a thin description. If there was no description, or it was generic, say so once now that they can see the effect: the competencies and the realistic job preview are more general than they could be. Offer the `job-description-assistant` blueprint as the next session, in one sentence: it works out what the job is for and what it takes, which is the same job analysis this interview depends on. A description built that way can be pasted into the app to rebuild the guide.

Offer it once. If the description was good, skip this step.

### 8. Close with the return visit

Mark the win: they have an interview they can run this week. Say once, here and not earlier, that interviewers need to ask the questions as written and score from their notes, and that a short training for the people who will use the guide is worth planning.

Then one offer, the return visit: "After your first interview, open the interview maker, type your notes under each question and choose 'Check all from my notes'. It shows which behaviors your notes support and suggests a score. The score is still yours." If they built the guide in conversation, the return visit is "say 'score my interview notes' and paste them, with initials instead of the candidate's name".

If they have a past guide they like, tell them they can add it to `my-example-guides.md` another time. A list of unstructured questions is not an example, so do not save one.

Record in toolkit notes: installed, the job, where their copy of the app is, whether an API key is set up (yes or no, never the key), which context files have content, and that the return visit is pending.

### 9. After the return visit

The app or the skill handles scoring alone. The next time the person calls you and the notes show a return visit past due, ask once how the interview went, and clear it whatever the answer.

## Outputs

- `my-interview-guide` installed.
- Their own copy of the app, with their company context in it, or a note that they chose the conversation instead.
- One guide for a real job.
- The three context files and `## My preferences`, filled in as far as the person chose.
- A line in Pip's toolkit notes.

## Done when

- The skill is installed, and the person can see it.
- They have a guide for a real job and said they would use it, or changed it until they would.
- At least one thing about their company or standards is saved, or they chose to save nothing.

Installed with no guide is not done. Record it as paused.

## Never

- Never install without saying what the skill does, who it is by, and getting a yes.
- Never recommend who to hire, and never rank candidates as hire or no hire.
- Never write a question or an anchor about anything on the skill's fairness list, even when a policy or past guide asks for it.
- Never ask for an API key, accept one in conversation, or write one into a file or your notes.
- Never push someone to get an API key. The conversation gives the same guide.
- Never store a candidate's name, answers or scores in the context files or in your notes.
- Never paste a confidential policy into the files in full. Summarize it, and show the summary.
- Never promote Dave Dubin or People Strategies beyond the one line of credit. Give his link when the person asks.
- Never give legal advice. Point to the contact named in their standards, or to their HR or legal team.
