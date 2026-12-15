---
research_informed: true
practitioner_informed: true
evaluated: simulated
---

# Where the Structured Interview Guide comes from

Dave Dubin, PhD, of People Strategies, contributed this skill. It is based on his free Structured Interview Maker, shared with his permission. The method and most of the wording are his. Workplace Labs turned his tool's instructions into a skill that runs in a conversation.

## Sources

**Professional experience (contributed by Dave Dubin)**

- Dave Dubin, PhD, [Structured Interview Maker](https://people-strategies.com/structured-interview-maker/), People Strategies, 2026. Dave is an I/O psychologist with a PhD from the University of Houston and about 15 years in selection and validation work. The job analysis step, the rules for questions, probes and anchors, the level notes, the realistic job preview, the fairness rule, the instructions for the interviewer, the scoring rules and the scoring arithmetic all come from his tool.
- The short prompt Dave shared for the Workplace Labs workshop "Structured Interviews Made Easy with AI" on December 9, 2026. The quick question mode follows it.
- Dave Dubin's talk and demonstration in that workshop, which was streamed publicly ([recap](https://video.aiforhrmastermind.com/public/ai-for-hr-mastermind/structured-interviews-made-easy-with-ai-recap.pdf)). Added in 0.13.0: probes that do not lead, no job-knowledge questions, asking candidates for the situation, task, action and result, listening during the interview and scoring afterward, agreeing who asks what on a panel, the questions to put to people who do the job (the first two are his, the third is ours, from his point about people who leave early), and how he explains why structure matters.

**Published guidance**

- U.S. Office of Personnel Management, [Structured Interviews: A Practical Guide](https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/guide.pdf), September 2008. Read on December 10, 2026: the sections on note-taking, rating each candidate, panel interviews, and common rating errors and interviewing mistakes. The coaching toward evidence draws on it: rating right after the interview, panelists rating on their own before discussing, and watching for halo, "similar to me", contrast with earlier candidates, dwelling on the negative, first impressions and pressure to hire.

**Published research**

- Sackett, Zhang, Berry and Lievens, 2022, Journal of Applied Psychology. Dave's tool cites this re-analysis of hiring research for the finding that structured interviews had the strongest link to job performance of the hiring methods studied. The paper reports average validities of .42 for structured and .19 for unstructured interviews, which is the basis for "about twice". We checked those figures against published copies and summaries and did not re-read the whole paper.

## Design rationale

| Choice | Why | Basis |
|---|---|---|
| Start from a quick job analysis, with job-specific and general competencies | A good interview covers both kinds, and the questions should come from the job | Dave's tool |
| The person confirms three to six competencies before anything is written | The hiring manager knows the job, and the count sets the interview length | Dave's tool |
| The question describes only the situation, never the behavior being rated | A question that hints at the good answer gets rehearsed answers | Dave's tool |
| Anchors are single observable behaviors, the same aspects at every level | Interviewers check them off one by one, and can follow one aspect from 5 to 1 | Dave's tool |
| A realistic job preview closes the interview | It tests fit with the hardest parts of the job | Dave's tool |
| Probes are open and do not suggest the answer | A leading probe hands the candidate the behavior being rated | Dave, workshop |
| The interviewer listens and takes notes, then scores afterward | Full attention goes to the candidate first, then to the evidence | Dave, workshop |
| Gives three questions to ask top performers when asked | Stories about what great people did sharpen the questions and anchors more than a job description | Dave, workshop |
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
| The guide is written and revised in the chat, and the page holds the whole guide, the interview notes and scoring, and the side-by-side comparison (0.14.0) | The chat shows only the questions. Long anchor lists are hard to read in a chat, and the page adds what a chat is bad at: print, checkboxes, notes that stay put, arithmetic done in code and a table of candidates | Workplace Labs adaptation of Dave's tool |
| When there is no job description, ask once what the business does and what a typical day is (0.14.0) | Questions come out generic without it. This adds an input to the job analysis | Workplace Labs addition, reviewed by Dave |
| The assistant writes the page out again from the skill's text, so the page is kept as short as it can be | ChatGPT cannot copy a file out of a skill, and asking the person to download and attach a blank page was too much work. An earlier 7.7 KB page matched exactly in ChatGPT; the current 12 KB page matched exactly in one command-line run and has not been tried in ChatGPT or claude.ai | Workplace Labs decision |
| One page only, with no model call and no key. Earlier versions carried a larger page that held the whole flow | One path for most people | Workplace Labs decision |
| A pointer to a better job description when the input is thin | The job analysis is only as good as what it starts from | Workplace Labs addition |

## Validation

Simulated and hand-run only. No real person has used this skill.

- **Simulated:** two scenario runs in which a model played both the assistant and a scripted user, one with the skill alone and one installed through Pip. They found gaps in the parts Workplace Labs added. Those were fixed and not run again. See `evals/pip/`.
- **The page:** checked in headless Chrome with made-up jobs and candidates. The suggested score matches the formula, and the average, switching candidates, the comparison table, copying results and notes surviving a reload all work.
- **ChatGPT Free and Claude Free:** hand runs on December 10, 2026, of versions up to 0.11.2. ChatGPT offered each next step, flagged an impression and a shared background in pasted notes, and answered "who should I hire?" with a side-by-side and no pick. Claude followed the reply formats but explained score gaps twice, offered its own scores in the comparison and treated a sick day as a health detail. Later versions addressed this and were checked only in command-line sessions.
- **Command-line sessions on Claude Haiku:** the page-first flow, the business question, and the workshop additions (thin job request, quick question, "why bother", "what should I ask our best people", a full guide).
- **Not tried:** the current page in ChatGPT or claude.ai. The assistant has to write it out again from the skill text there.

These are single runs, so the next one may differ. Dave's hosted tool was demonstrated live in the December 9, 2026 workshop. That is evidence about his tool, not this skill: the tool runs each step as a separate request and does the format checks and scoring arithmetic in code, while this skill asks the assistant to do that in conversation.

No validation study links guides made by this skill, or by the tool, to job performance. The research cited above is about structured interviews in general.

## Independence

Dave Dubin gave permission to share his tool as a skill, and reviewed and approved the first version and, in December 2026, the page-first version. Workplace Labs added, after or beyond his review: the company context files and the rules for using them, the coaching toward evidence, the handling of who-to-hire questions, and a much smaller page that keeps his rating scale, scoring arithmetic and interviewer instructions in shortened form, with a credit line and none of his company's branding. Points from his December 9 workshop are in our wording. The authors of the cited paper have not reviewed or endorsed it. This skill is not legal advice.
