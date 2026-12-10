---
research_informed: true
practitioner_informed: true
evaluated: simulated
---

# Where the Structured Interview Guide comes from

This skill is adapted from the Structured Interview Maker, a free tool built by Dave Dubin, PhD, of People Strategies, and shared with his permission. The method and most of the wording are his. Workplace Labs turned his tool's instructions into a skill that runs in a conversation.

## Sources

**Professional experience (adapted from)**

- Dave Dubin, PhD, [Structured Interview Maker](https://people-strategies.com/structured-interview-maker/), People Strategies, 2026. Dave is an I/O psychologist with a PhD from the University of Houston and about 15 years in selection and validation work. The job analysis step, the rules for questions, probes and anchors, the level notes, the realistic job preview, the fairness rule, the instructions for the interviewer, the scoring rules and the scoring arithmetic all come from his tool.
- The short prompt Dave shared for the Workplace Labs workshop "Structured Interviews Made Easy with AI" on December 9, 2026. The quick question mode follows it.

**Published guidance**

- U.S. Office of Personnel Management, [Structured Interviews: A Practical Guide](https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/guide.pdf), September 2008. Read on December 10, 2026: the sections on note-taking, rating each candidate, panel interviews, and common rating errors and interviewing mistakes. The coaching toward evidence draws on it: rating right after the interview, panelists rating on their own before discussing, and watching for halo, "similar to me", contrast with earlier candidates, dwelling on the negative, first impressions and pressure to hire.

**Published research**

- Sackett, Zhang, Berry and Lievens, 2022, Journal of Applied Psychology. Dave's tool cites this re-analysis of hiring research for the finding that structured interviews had the strongest link to job performance of the hiring methods studied. We repeat the citation as his tool gives it and did not re-read the paper for this skill.

## Design rationale

| Choice | Why | Basis |
|---|---|---|
| Start from a quick job analysis, with job-specific and general competencies | A good interview covers both kinds, and the questions should come from the job | Dave's tool |
| The person confirms three to six competencies before anything is written | The hiring manager knows the job, and the count sets the interview length | Dave's tool |
| The question describes only the situation, never the behavior being rated | A question that hints at the good answer gets rehearsed answers | Dave's tool |
| Anchors are single observable behaviors, the same aspects at every level | Interviewers tick them while listening, and can follow one aspect from 5 to 1 | Dave's tool |
| A realistic job preview closes the interview | It tests fit with the hardest parts of the job | Dave's tool |
| Scoring uses only the notes, with quoted evidence, and leans to the lower level when unsure | Keeps the score tied to what the candidate said | Dave's tool |
| The interviewer sets the final score, and the skill never recommends a hire | People make hiring decisions | Dave's tool, and a Workplace Labs guardrail |
| The skill points out, once and kindly, when notes record an impression or a comparison instead of evidence | The point of structure is to leave less room for bias, and the moment of scoring is when it creeps in | Workplace Labs addition, drawing on the OPM guide |
| Asked who to hire, it lays out the evidence side by side, unranked, says what is still unknown and hands the question back | A refusal alone leaves the person stuck | Workplace Labs addition |
| Averages a few tenths apart are treated as too close to separate candidates | One interview is a small sample | Workplace Labs judgment, not from a source |
| Every reply ends with one next step | People do not know to ask for a scorecard, a Word copy or a comparison | Workplace Labs decision, after a run-through in ChatGPT |
| One skill with a quick mode, a full guide and scoring, instead of a web form | A conversation has no form, and people arrive at different points | Workplace Labs decision |
| Candidate names are left out | The tool never sends the name to the model. In a chat, the person has to leave it out themselves | Workplace Labs adaptation |
| No fixed competency library | The tool generates competencies for each job | Dave's tool |
| Three context files for the company, its interview standards and past guides, kept in the person's own toolkit since 0.6.0 so an update cannot erase them | An I/O psychologist inside a company works from its values, its hiring policy and what it has used before. The tool starts from the job alone | Workplace Labs addition |
| Company standards can add to the method and cannot relax it | The question, anchor and fairness rules are what make the interview structured | Workplace Labs addition |
| The guide is written and revised in the chat, and the page is only a scorecard for the interview itself | The assistant already writes, revises, compares and makes documents. The page adds what a chat is bad at during an interview: checkboxes, notes that stay put and arithmetic done in code | Workplace Labs adaptation of Dave's tool |
| The page is small enough for an assistant to write out from its text | ChatGPT cannot copy a file out of a skill, and asking the person to download and attach a blank page was too much work | Workplace Labs decision |
| One page only, with no model call and no key. Earlier versions carried a larger page that held the whole flow | One path for most people | Workplace Labs decision |
| A pointer to a better job description when the input is thin | The job analysis is only as good as what it starts from | Workplace Labs addition |

## Validation

Simulated only. Two scenario runs in which a model played both the assistant and a scripted user: the skill alone, with a guide, a refused request and scoring from notes, and the skill installed and tuned through Pip. They found gaps in the parts Workplace Labs added, which were fixed, and the fixes were not run again. See `evals/pip/` in the repository. No real person has used this skill.

The scorecard in `assets/` was checked in a browser on December 10, 2026: a suggested score that matched the formula, the average, switching between candidates, copying results and notes surviving a reload. The same day it was run through on a ChatGPT Free account for one job: guide, scorecard, pasted results and a Word summary, then a second run up to the scorecard after fixing the instructions. In the second run every level of every rating scale had three behaviors; in the first they did not. ChatGPT's replies were still longer than the skill asks. Versions 0.11.0 to 0.11.2 were then run on the same account in temporary chats, with made-up jobs and candidates, and the instructions tightened where ChatGPT drifted. By the end it offered each next step, flagged an impression and a shared background in pasted notes, and answered "who should I hire?" with a side-by-side and no pick. It once put each level of the scale into a single checkbox; that was fixed and checked once. These are single runs, so the next one may differ. The same day, 0.11.2 was installed on a Claude Free account from the repository and run once through competencies, guide, scorecard, pasted results and a who-to-hire question. It followed the reply formats, and the scorecard matched the template. It explained score gaps twice, offered its own scores inside the comparison and treated a sick day as a health detail. 0.11.3 addresses these and was checked only with the same two prompts in a command-line session, not on claude.ai. Dave's hosted tool was demonstrated live in the workshop on December 9, 2026. That is evidence about his tool, not about this skill, and the two can differ: the hosted tool runs each step as a separate request with its own settings, checks the output format in code, and does the scoring arithmetic in code. This skill asks the assistant to do all of that in conversation.

No validation study links guides made by this skill, or by the tool, to job performance. The research cited above is about structured interviews in general.

## Independence

Dave Dubin gave permission to share his tool as a skill, and reviewed and approved version 0.1.0. The company context files and the rules for using them were added by Workplace Labs in 0.2.0, after his review. In 0.10.0 Workplace Labs replaced his tool's page with a much smaller scorecard that keeps his rating scale, his scoring arithmetic, his interviewer instructions in shortened form and a credit line. His company's branding is not on it. In 0.11.0 Workplace Labs added the coaching toward evidence and the handling of who-to-hire questions. All of these changes were made after his review, and he has not seen them. The authors of the cited paper have not reviewed or endorsed it. This skill is not legal advice.
