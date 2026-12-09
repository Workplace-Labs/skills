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
| One skill with a quick mode, a full guide and scoring, instead of a web form | A conversation has no form, and people arrive at different points | Workplace Labs decision |
| Candidate names are left out | The tool never sends the name to the model. In a chat, the person has to leave it out themselves | Workplace Labs adaptation |
| No fixed competency library | The tool generates competencies for each job | Dave's tool |
| Three context files for the company, its interview standards and past guides | An I/O psychologist inside a company works from its values, its hiring policy and what it has used before. The tool starts from the job alone | Workplace Labs addition |
| Company standards can add to the method and cannot relax it | The question, anchor and fairness rules are what make the interview structured | Workplace Labs addition |
| The app is Dave's tool as one file, calling the Claude API from the browser with the person's own key | His hosted tool runs on his server and budget, and cannot take a company's context. A local copy can | Workplace Labs adaptation of Dave's tool |
| The API key is entered in the app and never in the conversation | A key in a chat is a key that has leaked | Workplace Labs decision |
| A pointer to a better job description when the input is thin | The job analysis is only as good as what it starts from | Workplace Labs addition |

## Validation

Simulated only. Two scenario runs in which a model played both the assistant and a scripted user: the skill alone, with a guide, a refused request and scoring from notes, and the skill installed and tuned through Pip. They found gaps in the parts Workplace Labs added, which were fixed, and the fixes were not run again. See `evals/pip/` in the repository. No real person has used this skill.

The app in `assets/` was checked in a browser on December 9, 2026 with simulated replies from Claude: settings, the job analysis, the draft guide, and the company context reaching the prompts. A real request from the page reached the Claude API and returned the expected error for a made-up key. It has not been run with a real API key, so no real guide has been produced by this copy. Dave's hosted tool was demonstrated live in the workshop on December 9, 2026. That is evidence about his tool, not about this skill, and the two can differ: the hosted tool runs each step as a separate request with its own settings, checks the output format in code, and does the scoring arithmetic in code. This skill asks the assistant to do all of that in conversation.

No validation study links guides made by this skill, or by the tool, to job performance. The research cited above is about structured interviews in general.

## Independence

Dave Dubin gave permission to share his tool as a skill, and reviewed and approved version 0.1.0. The company context files and the rules for using them were added by Workplace Labs in 0.2.0, after his review. The app in `assets/` is his tool's page with the parts that called his server and his site's analytics replaced by a direct call to the Claude API, a settings panel, and a place for company context. That change was made by Workplace Labs in 0.3.0, after his review. The app includes JSZip, by Stuart Knightley, under the MIT license. The authors of the cited paper have not reviewed or endorsed it. This skill is not legal advice.
