---
research_informed: true
practitioner_informed: true
evaluated: simulated
---

# Where Build Your Job Description Assistant comes from

This session is adapted from Workplace Labs' job description workflow, which rests on two frameworks by Neil Morelli, PhD. It also draws on what Workplace Labs learned building JD Pro, its job description product.

## Sources

**Workplace Labs methodology (adapted from)**

- Neil Morelli, PhD, *Work Analysis Framework* and *Evidence-Based Job Description Framework*, Workplace Labs. The two reference files here are shortened adaptations of them.
- The member guide "Job Description AI Assistant", for the three steps: company overview, work analysis, job description.
- The member guides "Creating Your Custom AI Assistant" and "Design a Job Description AI Workflow", for doing the work first and then saving it as instructions, and for the three review seats.

**Published research**

- Sackett, P. R., Zhang, C., Berry, C. M., and Lievens, F. (2022). Revisiting meta-analytic estimates of validity in personnel selection: Addressing systematic overcorrection for restriction of range. *Journal of Applied Psychology, 107*(11), 2040-2068. https://doi.org/10.1037/apl0000994. The member guide cites it for the weak link between proxies such as years of experience or education and later job performance. We rely on the guide's reading of it.

**Professional experience**

- Neil Morelli is an industrial-organizational psychologist whose field is work analysis and hiring.
- Workplace Labs built and runs JD Pro. This session keeps what worked there: questions one or two at a time, no draft before the work is understood, a health check for an existing description, and outreach to people who know the job.

## Design rationale

| Choice | Why | Basis |
|---|---|---|
| Work analysis before any drafting | A description is only as good as the understanding of the job behind it | Morelli frameworks |
| Four sections: company, mission, duties or outcomes, qualifications | The framework's structure | Morelli frameworks |
| Outcomes for new and senior roles, duties for established ones | The framework's distinction | Morelli frameworks |
| Each minimum qualification traces to a duty, and proxies are questioned | Proxies predict performance weakly, and extra must-haves cost applicants | Morelli frameworks and published research |
| One real job description first, the assistant second | People write better instructions after doing the job once | Member guide |
| The company overview is written once and built into the assistant | It is the same for every role | Member guide |
| No persona, no hidden instructions, no "scientific" claims | JD Pro's chat version uses a named persona, asks it to conceal its knowledge files, and describes its output as scientifically designed. A personal assistant should be plain about what it is | Workplace Labs decision |
| No legal wording from memory | JD Pro pairs legal guidance with a disclaimer. Here the assistant points to the organization's own counsel | Workplace Labs decision |

## Validation

Simulated only. One scenario run in which a model played both Pip and a scripted user, on a ChatGPT Project. It passed its checks and found gaps in handing over files and in keeping the assistant current, which were fixed and not run again. See `evals/pip/` in the repository. No real person has done this session. The member guide it adapts has been published to Workplace Labs members, and JD Pro is in use, but neither is evidence about this session.

## Independence

The authors of the published study have no connection to Workplace Labs and have not reviewed this session.
