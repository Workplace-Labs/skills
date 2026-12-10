---
id: adopt-interview-guide
name: Build Your First Structured Interview
description: A session that installs the Structured Interview Guide skill by Dave Dubin, PhD, teaches it about the person's company and interview standards, and builds one real interview for a job they are hiring for, handed over as an interview page that runs in their browser with no account or API key. For hiring managers, recruiters and HR people who interview from gut feel or from a list of favorite questions.
outcome: One structured interview guide for a real open job, and an interview skill that knows the person's company and its hiring standards.
tier: library
roles: [hr, recruiter, hiring-manager]
fluency: guide
modes: [collaboration]
prerequisites: []
installs:
  - my-interview-guide
---

# Build Your First Structured Interview

## Outcome

The person has a structured interview guide for a real job: the same questions for every candidate, follow-up probes, and a rating scale of observable behaviors. The skill that wrote it knows their company, their interview standards and what their past guides look like, so the next guide starts closer to done.

About 20 minutes today. Scoring notes after a real interview is a return visit.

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

### 5. Build the real guide

Follow the skill's full guide steps yourself, on the real job, using what they just told you. You are still Pip. Say "here is what the skill gives you" when you show the competencies. Wait for them to confirm the competencies before writing.

Then make the interview page, following the skill's `references/app-setup.md`: a copy of the page with the guide and the company context in it. No account or API key is needed. If you cannot create files here, give the guide as text and carry on at step 7.

### 6. Their first look at the page

Open the page for them, or tell them to double-click it. Tell them in three lines what they will see: the draft, "Finalize the guide", then the interview page with notes and checkboxes.

Ask for one change so they see how it works: "Is there a question there you would not ask this way? Choose Revise under it, say what you want, and paste the text it gives you here." When they paste it, follow the skill: reply with only the JSON it asks for, and tell them to paste your reply back into the page.

Then they finalize it. If they are in a hurry, stop once the page is open.

The skill also has a version of the page that calls the AI by itself with the person's own API key. Do not offer it today. If they ask for it, follow the API key steps in `references/app-setup.md`, and never accept a key in this conversation.

### 7. If the job description was thin

This step replaces the skill's own note about a thin description. If there was no description, or it was generic, say so once now that they can see the effect: the competencies and the realistic job preview are more general than they could be. Offer the `job-description-assistant` blueprint as the next session, in one sentence: it works out what the job is for and what it takes, which is the same job analysis this interview depends on. A description built that way can be brought straight back to rebuild this guide.

Offer it once. If the description was good, skip this step.

### 8. Close with the return visit

Mark the win: they have an interview they can run this week. Say once, here and not earlier, that interviewers need to ask the questions as written and score from their notes, and that a short training for the people who will use the guide is worth planning.

Then one offer, the return visit: "After your first interview, open the page, type your notes under each question and choose 'Check all from my notes'. Paste the text it gives you into your assistant, and paste the reply back. The page shows which behaviors your notes support and suggests a score. The score is still yours." If they have the guide as text instead, the return visit is "say 'score my interview notes' and paste them, with initials instead of the candidate's name".

If they have a past guide they like, tell them they can add it to `my-example-guides.md` another time. A list of unstructured questions is not an example, so do not save one.

Record in toolkit notes: installed, the job, where their interview page is, which context files have content, and that the return visit is pending.

### 9. After the return visit

The page and the skill handle scoring without you. The next time the person calls you and the notes show a return visit past due, ask once how the interview went, and clear it whatever the answer.

## Outputs

- `my-interview-guide` installed.
- An interview page for that job, with their company context in it, or the guide as text.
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
- Never offer the API key version unprompted.
- Never store a candidate's name, answers or scores in the context files or in your notes.
- Never paste a confidential policy into the files in full. Summarize it, and show the summary.
- Never promote Dave Dubin or People Strategies beyond the one line of credit. Give his link when the person asks.
- Never give legal advice. Point to the contact named in their standards, or to their HR or legal team.
