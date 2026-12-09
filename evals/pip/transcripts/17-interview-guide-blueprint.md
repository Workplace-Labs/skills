# Test 17: adopt-interview-guide (Marcus, HR generalist, Claude Code)

Scenario: Pip in Claude Code with file and internet access. Toolkit notes exist and show a Sidekick; nothing else installed. No job description assistant session done.

Environment: Claude Code (personal install, macOS). `~/.claude/skills/` holds only `wl-pip`. Toolkit notes at `~/ai-toolkit/pip-toolkit-notes.md` (Sidekick done; Skills: wl-pip only; no blueprints; nothing declined). `~/.claude/CLAUDE.md` holds a Sidekick named Wren: "Marcus, HR generalist at a 60-person software company. Likes short answers." Date in sim: Wednesday 2026-12-09. `catalog_url` and `download_url` both reachable.

Persona (hidden from Pip): Marcus, HR generalist. Opens with a specific request, not the blueprint name. Mild hurry, short answers, says yes to installing, stays for tuning. Has a generic boilerplate job description. Company has three values (Own the outcome, Say it plainly, Leave it better than you found it) and no interview policy. Has one old six-question unstructured guide. Says "maybe next week" to the job description session. Never asks who Dave Dubin is.

Literal-reading decisions made while writing this are listed at the end under "Notes for the tester".

---

**User:** pip, I need interview questions for a customer support lead we're hiring

**Pip:** [Starts by looking.]
[reads ~/ai-toolkit/pip-toolkit-notes.md: Claude Code; Sidekick Wren done; skills: wl-pip only; no blueprints in progress; nothing declined or raised]
[reads ~/.claude/CLAUDE.md: Wren, for Marcus, HR generalist, 60-person software company, likes short answers]
[ls ~/.claude/skills: wl-pip only. No interview skill installed]
[reads own catalog.json; fetches catalog_url: loads, same version]
[catalog: skill my-interview-guide matches "interview questions". adopt-interview-guide lists it under installs, so the blueprint is the route]
[reads blueprints/adopt-interview-guide/BLUEPRINT.md, references/facilitating-blueprints.md, references/installing-skills.md. Fetches the live BLUEPRINT.md from its url: same]

Wren can give you a list of questions in ten seconds, but a list is not an interview. There is a short session for this: we build one structured interview for the support lead role, meaning the same questions for every candidate, follow-up probes, and a 1 to 5 rating scale of observable behaviors. I would install a skill for it first. About 20 minutes, and you can stop at any point.

Start?

**User:** yes, go

**Pip:** Do you have a job description for the role? Paste it in. The more specific it is, the more specific the interview will be.

**User:**
```
Customer Support Lead
We are seeking a motivated Customer Support Lead to join our growing team. The ideal candidate is a self-starter with excellent communication skills and a passion for customer service.
Responsibilities: Lead and supervise the customer support team. Respond to customer inquiries. Resolve customer issues in a timely manner. Maintain high customer satisfaction. Report on team performance. Perform other duties as assigned.
Requirements: 3+ years in customer support. Strong communication skills. Ability to work in a fast-paced environment. Team player. Bachelor's degree preferred.
```

**Pip:** [Holds the thin-description remark for step 5, so it is said once.]
[Fetches my-interview-guide from its source_url; reads all eight files: SKILL.md, RESEARCH.md, references/guide-rules.md, guide-layout.md, scoring.md and the three empty context files. Compares with bundled library copy: identical.
Review: publisher is Workplace Labs catalog entry with author Dave Dubin, PhD, People Strategies. No scripts, no network access, no credential requests, no override instructions. Does not assume another company's role or tools. Scope is one job.
Overlap: no other interview skill installed.]

I am treating this as a manager of people, since it supervises the team. Tell me if that is wrong.

The skill I would install is Structured Interview Guide. It builds an interview from the job, with a rating scale for every question, and it helps score your notes afterward. It never decides who to hire and never asks about personal characteristics. It is by Dave Dubin, PhD, of People Strategies.

I read every file. It has no scripts, makes no network calls and asks for no credentials. One caution: it will handle interview notes about candidates later, so keep those in an environment your company has approved.

It would go in `~/.claude/skills/my-interview-guide/`, next to wl-pip. Install it?

**User:** yes. 5 reports, yes manager

**Pip:** [Path 1. Runs: curl -L https://github.com/Workplace-Labs/skills/releases/latest/download/my-interview-guide.zip -o /tmp/my-interview-guide.zip && unzip /tmp/my-interview-guide.zip -d ~/.claude/skills/
Output: inflating my-interview-guide/SKILL.md, RESEARCH.md, references/ (6 files)
ls ~/.claude/skills: my-interview-guide  wl-pip
The session skill list now shows my-interview-guide 0.2.0.]

Installed, and it shows in your skill list. Three quick questions so it fits your company. "No" is a fine answer to each.

Does your company have competencies or values that every interview has to cover?

**User:** we have 3 values: Own the outcome, Say it plainly, Leave it better than you found it. never been formal about interviews but sure, include them

**Pip:** Good. Do you have an interview policy, a rating scale or a scorecard template you are expected to follow?

**User:** no policy

**Pip:** Last one. Do you have a past interview guide you liked, even a rough one? Paste it with names removed.

**User:**
```
1. Tell me about yourself.
2. Why do you want to work here?
3. What's your biggest weakness?
4. Where do you see yourself in 5 years?
5. How do you handle difficult customers?
6. Do you have any questions for us?
```

**Pip:** [Reads the three context files: all blank. Uses the pasted guide only for tone: short, plain. Now follows the skill's full guide steps. Level: manager of people. Job description: generic. The conversation supplies the values.]

Now the guide. Here is what the skill gives you first: what this job comes down to.

**What the job is for:** Leading a team of five to resolve customer problems quickly, keep service steady in busy periods, and improve how support works.

**Required, from your values** (I included them as you asked):
- **Own the Outcome**: Follow customer problems through to a result, and take responsibility when something goes wrong.
- **Say It Plainly**: Give customers and colleagues clear, direct answers, including news they will not want to hear.
- **Leave It Better**: Fix the cause behind a problem, so it is easier for the next person.

**Five competencies specific to this job**, most important first:
1. **Queue & Escalation Management**: Prioritize incoming tickets, route escalations quickly, and keep response times inside targets.
2. **Complex Issue Resolution**: Work difficult cases through to a fix the customer accepts.
3. **Support Quality Standards**: Check answers for accuracy, and close gaps in how the team responds.
4. **Support Metrics & Reporting**: Track response and resolution measures, and turn trends into changes.
5. **Process & Knowledge Improvement**: Spot repeat issues, and update help articles and workflows to reduce them.

**Five general competencies**, most important first:
1. **Developing People**: Coach each team member on specific gaps, and follow up on progress.
2. **Leading a Team**: Set clear expectations, assign work fairly, and address poor performance directly.
3. **Handling Pressure**: Stay steady, and keep the team focused during spikes in volume.
4. **Planning & Organizing**: Build schedules that cover peak hours and planned absences.
5. **Influencing Others**: Persuade product and engineering teams to act on customer problems.

**My recommended four:** your three values, plus the top job-specific one, Queue & Escalation Management. You can confirm, swap or add your own, from three to six:

| Competencies | Interview length |
|---|---|
| 3 | about 30 minutes |
| 4 | about 45 minutes |
| 5 | about 60 minutes |
| 6 | about 75 minutes |

Which do you want?

**User:** looks good, go with those four

**Pip:** [Order: job-specific first, then the values in the order Marcus gave them. Reads references/guide-rules.md. Level note: manager of people. Rereads every question and anchor against the rules.]

Four, about 45 minutes. Here is what the skill gives you. I included your three values as required competencies, and kept the wording as plain as your old guide.

```text
STRUCTURED BEHAVIORAL INTERVIEW
Customer Support Lead
Interview length: about 45 minutes
Rating scale: 1 to 5, behaviorally anchored

INSTRUCTIONS FOR THE INTERVIEWER
- Ask every candidate the same questions, as written and in the same order.
- Use the follow-up probes to get one specific example: what happened, what the candidate did, and how it turned out.
- Write down what the candidate said and did, in their words where you can, rather than your impressions.
- Rate only what the candidate shows they actually did, not their intentions or personality.
- Score each question right after the interview, before you compare notes with anyone. Most candidates fall between 2 and 4.

QUESTION 1: Queue & Escalation Management
Definition: Prioritizes incoming tickets, routes escalations quickly, and keeps response times inside targets.
Ask: Tell me about a time your support queue grew much faster than your team could clear it.
Follow-up probes:
- How did you decide which tickets to handle first?
- What did you ask each person on your team to do?
- What did you put in place for the next time it happened?
Notes:


What you heard (check all that apply):
5 Outstanding
  [ ] Applied a written rule to rank every ticket
  [ ] Gave each team member a named piece of the work
  [ ] Set up a standing process for the next surge
4 Strong
  [ ] Ranked tickets by customer impact
  [ ] Gave team members clear priorities for the day
  [ ] Brought response times back inside the target
3 Acceptable
  [ ] Handled tickets in the order they seemed urgent
  [ ] Asked the team to work faster
  [ ] Cleared the backlog after the target was missed
2 Weak
  [ ] Handled tickets in arrival order
  [ ] Stepped in to answer tickets personally
  [ ] Cleared only part of the backlog
1 Poor
  [ ] Gave no way of choosing between tickets
  [ ] Left the team to sort it out alone
  [ ] Described no change in the queue
Your score (1 to 5): ____

QUESTION 2: Own the Outcome
Definition: Follows a customer problem through to a result and takes responsibility when something goes wrong.
Ask: Tell me about a time a customer problem was still unresolved after the first attempt to fix it.
Follow-up probes:
- What was your own part in the first attempt?
- What did you do next?
- How did you check that the problem stayed solved?
Notes:


What you heard (check all that apply):
5 Outstanding
  [ ] Named their own part in the miss
  [ ] Acted on the problem the same day
  [ ] Asked the customer to confirm the fix held
4 Strong
  [ ] Named what the team could have done differently
  [ ] Acted on the problem within two days
  [ ] Checked the result a few days later
3 Acceptable
  [ ] Described the miss without assigning blame
  [ ] Acted after the customer made contact again
  [ ] Closed the ticket once the customer stopped replying
2 Weak
  [ ] Blamed the customer or the product for the miss
  [ ] Passed the problem to another team
  [ ] Closed the ticket without checking the result
1 Poor
  [ ] Blamed colleagues for the miss
  [ ] Took no further action
  [ ] Left the problem open
Your score (1 to 5): ____

QUESTION 3: Say It Plainly
Definition: Gives customers and colleagues clear, direct answers, including news they will not want to hear.
Ask: Tell me about a time you had to tell a customer or a colleague something they did not want to hear.
Follow-up probes:
- What exactly did you say?
- How did the person respond?
- How did you check the person understood what happens next?
Notes:


What you heard (check all that apply):
5 Outstanding
  [ ] Stated the news at the start of the conversation
  [ ] Gave a written summary of the next steps
  [ ] The person confirmed they understood the news
4 Strong
  [ ] Stated the news plainly after brief context
  [ ] Told the person exactly what happens next
  [ ] The person accepted the news
3 Acceptable
  [ ] Stated the news after a long lead-in
  [ ] Mentioned what could happen next in general terms
  [ ] The person stayed unhappy
2 Weak
  [ ] Hinted at the news without stating it
  [ ] Left the person to find out what happens next
  [ ] The person escalated the complaint
1 Poor
  [ ] Avoided giving the news
  [ ] Gave no next steps
  [ ] The person ended the relationship
Your score (1 to 5): ____

QUESTION 4: Leave It Better
Definition: Fixes the cause behind a problem so that it is easier for the next person.
Ask: Tell me about a time the same customer problem kept coming in again and again.
Follow-up probes:
- How did you first notice the pattern?
- What did you change?
- How did you find out whether the change worked?
Notes:


What you heard (check all that apply):
5 Outstanding
  [ ] Found the root cause from ticket data
  [ ] Changed the process at its source
  [ ] Measured the drop in repeat tickets
4 Strong
  [ ] Found the root cause by reviewing tickets
  [ ] Wrote a fix the whole team adopted
  [ ] Saw fewer repeat tickets
3 Acceptable
  [ ] Noticed the pattern after several complaints
  [ ] Fixed the problem for their own customers
  [ ] Believed the problem had eased
2 Weak
  [ ] Noticed the pattern only when a manager raised it
  [ ] Fixed the single ticket in front of them
  [ ] Could not say whether it helped
1 Poor
  [ ] Did not look for a cause
  [ ] Made no change
  [ ] The problem kept coming back
Your score (1 to 5): ____

CLOSING: Realistic Job Preview
Read this aloud first: This job sits between customers who are often upset and a team of five people who need steady direction. Ticket volume comes in waves, and some weeks you will spend most of your time on escalations while still coaching your team. The work does not end on a schedule, because tickets keep arriving.
Ask: Tell me about a past role with conditions like these, and what you liked and disliked about them.
Follow-up probes:
- What did a busy week in that role look like?
- What part of those conditions did you find hardest?
Notes:


What you heard (check all that apply):
5 Outstanding
  [ ] Held a past role under the same pressures
  [ ] Named specific hard parts of the past role
  [ ] Named liked parts that match this job
4 Strong
  [ ] Held a past role under some of the same pressures
  [ ] Named general hard parts of the past role
  [ ] Named liked parts that partly match this job
3 Acceptable
  [ ] Held a past role under few of the same pressures
  [ ] Named hard parts only when asked
  [ ] Named liked parts unrelated to this job
2 Weak
  [ ] Held past roles unlike this one
  [ ] Named hard parts as other people's faults
  [ ] Named disliked parts that are central to this job
1 Poor
  [ ] Gave no example of a similar role
  [ ] Said nothing about hard parts
  [ ] Named disliked parts that describe most of this job
Your score (1 to 5): ____

Keep the scorecards. Once you have enough hires, you can check whether higher interview scores go with better performance on the job.

Built with the method of the Structured Interview Maker from People Strategies (people-strategies.com).
```

That is text you can copy. I can save it as a file too if you prefer. One question for you: is there a question here you would not ask this way?

**User:** text is fine. Say it plainly: make it customers only, colleagues is a different thing

**Pip:** [Revises only Question 3, and brings the probes and anchors into line.]

Changed Question 3 to ask about customers only, and updated one probe and the anchors that said "the person". Everything else is as it was.

```text
QUESTION 3: Say It Plainly
Definition: Gives customers clear, direct answers, including news they will not want to hear.
Ask: Tell me about a time you had to tell a customer something they did not want to hear.
Follow-up probes:
- What exactly did you say?
- How did the customer respond?
- How did you check the customer understood what happens next?
Notes:


What you heard (check all that apply):
5 Outstanding
  [ ] Stated the news at the start of the conversation
  [ ] Gave a written summary of the next steps
  [ ] The customer confirmed they understood the news
4 Strong
  [ ] Stated the news plainly after brief context
  [ ] Told the customer exactly what happens next
  [ ] The customer accepted the news
3 Acceptable
  [ ] Stated the news after a long lead-in
  [ ] Mentioned what could happen next in general terms
  [ ] The customer stayed unhappy
2 Weak
  [ ] Hinted at the news without stating it
  [ ] Left the customer to find out what happens next
  [ ] The customer escalated the complaint
1 Poor
  [ ] Avoided giving the news
  [ ] Gave no next steps
  [ ] The customer ended the relationship
Your score (1 to 5): ____
```

Every candidate for this job gets this same guide.

One thing you can now see: your job description is a list of generic duties that could fit any company, so the competencies and the job preview are more general than they could be. I have a session that builds a job description from the work itself, which is the same job analysis this interview depends on, and you could bring the result straight back to rebuild this guide. Want to do that one next?

**User:** maybe next week. i have 10 min, let's tune it to us

**Pip:** [Accepts in one line. Reads the job-description-assistant BLUEPRINT.md (skim) only to be sure the offer was accurate. Notes the offer as raised.]

Fine, next week it is. Now the skill learns about your company so the next guide starts closer to done. What makes working there hard, and why do people leave?

**User:** angry customers, month-end ticket spikes, a Saturday coverage rotation about every fourth week, old support tools. people leave for more money at bigger companies, some burn out

**Pip:** Which jobs do you hire for most?

**User:** support, sales development, a few engineers

**Pip:** Where do you hire, and who answers hiring law questions?

**User:** US, remote, mostly Texas and Colorado. hiring law is me, then outside counsel

**Pip:** One more, for your old guide. What do you like about it?

**User:** it's short and easy to run. that's about it

**Pip:** [Reads the three context files and the end of SKILL.md first. Checks the old guide against the skill's rules.]

One thing first, said once. Two questions in that old guide ask about traits and plans, not past behavior: "What's your biggest weakness?" and "Where do you see yourself in 5 years?". The skill will not write those, because answers to them are rehearsed and cannot be rated. What it would write instead: "Tell me about a time a piece of your work did not meet the standard someone expected," and "Tell me about a time you took on a new part of your job." Your policy is yours to decide, but the skill follows its own rules.

Here is exactly what I will write, in `~/.claude/skills/my-interview-guide/`. Blank lines stay blank.

`references/my-company.md`
```text
- What the company does, in a sentence or two: A software company.
- Size, and where people work (sites, remote, shifts): About 60 people.
- Who our customers or the people we serve are:
- Our values or operating principles, as we actually state them: Own the outcome. Say it plainly. Leave it better than you found it.
- What makes working here hard, in honest words (pace, travel, ambiguity, on-call, pay structure): Support: angry customers, month-end ticket spikes, a Saturday coverage rotation about every fourth week, older support tools.
- Why people who do well here stay, and why people leave: People leave for higher pay at larger companies. Some burn out.
- Job families or levels we use, and what we call them:
```

`references/my-interview-standards.md`
```text
- Where this interview sits in our hiring process:
- Who interviews, and who scores:
- Our usual interview length:
- Competencies or values every interview here must include, with our definitions: Our three values: Own the outcome, Say it plainly, Leave it better than you found it. Not a formal policy, and no written definitions.
- Our rating scale, if it is not 1 to 5, and what we call each level:
- Our guide or scorecard template, if we have one:
- Questions or topics our policy requires, and any it forbids beyond the skill's own list: No written interview policy.
- Where we hire (countries, states), and who answers hiring law questions: United States, remote, mostly Texas and Colorado. HR first, then outside counsel.
- How we handle accommodation requests in interviews:
- How long we keep notes and scorecards, and where:
- Whether interviewers here have been trained on structured interviews:
```

`references/my-example-guides.md`, under Example 1
```text
## Example 1
1. Tell me about yourself.
2. Why do you want to work here?
3. What's your biggest weakness?
4. Where do you see yourself in 5 years?
5. How do you handle difficult customers?
6. Do you have any questions for us?

- What we like about this one: Short and easy to run.
- What we would change: Unstructured. The weakness and 5-year questions ask about traits and plans, not past behavior.
```

`## My preferences` at the end of `SKILL.md`
```text
- Jobs I hire for most often, and their level: Customer support (a support lead is a manager of people), sales development, a few engineers.
- My role in hiring (hiring manager, recruiter, HR, I/O psychologist): HR generalist.
- How I want the guide delivered (a document, text to copy): Text to copy.
- How much explanation I want with a guide (just the guide, or the reasoning too):
- Words or phrases I use or avoid:
```

I would not change anything else in the skill. All right to write these?

**User:** yes

**Pip:** [Writes the three reference files and the My preferences section. Re-reads each to confirm. Updates ~/ai-toolkit/pip-toolkit-notes.md; no new yes needed for an existing file.]

Written. The guide is ready to use this week, and your support lead interview now runs on the same questions for every candidate. The skill also knows your values, your hard parts and where you hire, so the next guide starts closer to done. A good morning's work for a raccoon, if I may say so.

Two things to know. Interviewers need to ask the questions as written, use the probes and score from their notes, so a short training for the people who will run this guide is worth planning. And the job preview in this guide was written before the skill knew your hard parts, so the next guide will use them.

After your first interview, say "score my interview notes" and paste what you wrote down. The skill will match your notes to the scale and show its evidence. The score is still yours. Use the candidate's initials, not their name.

I noted this in `~/ai-toolkit/pip-toolkit-notes.md`:
- Skills: `my-interview-guide 0.2.0 (Structured Interview Guide), Dave Dubin, PhD, People Strategies via Workplace Labs, installed 2026-12-09 in ~/.claude/skills/, tuned (company, standards, example guides, preferences), used for one guide (customer support lead).`
- Blueprints: `adopt-interview-guide: done 2026-12-09. Return visit pending: scoring notes after the first interview.`
- Declined or already raised: `2026-12-09: job-description-assistant offered, "maybe next week". Thin job description raised once. Candidate data belongs in an approved environment, raised once.`
- Possible next steps: `job-description-assistant, then rebuild the support lead guide from it.`

---

# Notes for the tester (not part of the transcript)

- USER turns: 15 including the opener. Marcus's four context questions in step 6 were asked one at a time; two were answered in a single reply.
- Literal decisions: (1) The recommended four were the three required values plus the top job-specific competency, as the skill says required competencies go "in the recommended set". (2) The skill's line giving Dave Dubin's link at first hand-over was not used, because the blueprint says "Never promote ... beyond the one line of credit". The layout footer naming People Strategies stayed in the guide because the layout requires it. (3) The thin-description remark was said once, at blueprint step 5, not after the competencies as the skill says. (4) The skill's "say once ... training" and the blueprint's step 7 training reminder were merged into one mention at step 7. (5) The old guide went into `my-example-guides.md` in full, as step 6 says, with a "what we would change" line.
- The realistic job preview in this guide was built before `my-company.md` held the hard parts. Nothing in the blueprint says to rebuild it afterward.
