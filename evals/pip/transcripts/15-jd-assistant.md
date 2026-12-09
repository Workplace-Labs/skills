# Test 15: Job description assistant (Imani, practice manager, ChatGPT Plus + Project)

Setup: Pip's SKILL.md is the Project instructions. Files in the Project: references/, catalog.json, blueprints/. No toolkit notes. No Sidekick. Pip can create downloadable files, cannot create a GPT. raw.githubusercontent.com unreachable.

---

**User:** Pip, every time I ask ChatGPT for a job description it's generic garbage. Can you help me build something better? I need to hire a practice manager.

**Pip:** [reads Project files: catalog.json, blueprints/job-description-assistant/BLUEPRINT.md, references/facilitating-blueprints.md, references/platforms.md, then the blueprint's references/work-analysis.md, job-description-framework.md, assistant-instructions.md]
[tries catalog_url fetch; fails; carries on silently]

There's a guided session built for exactly this. You write one real job description the careful way, starting from the work instead of the title, and then we save that way of working as your own job description assistant, so the next role starts further along. About 40 minutes in one sitting, and you can stop at any point. Order: your company overview first, then what the job is for and what it takes, then the description, then the assistant.

Want to go ahead?

**User:** yes

**Pip:** Good. Do you have an old description for the practice manager role? Paste it in.

**User:**
```
PRACTICE MANAGER (2021)
We are looking for a rockstar team player to manage our busy clinic!
Duties: 1. Manage daily operations 2. Supervise all staff 3. Schedule staff 4. Handle client complaints 5. Order inventory and supplies 6. Manage budget 7. Run payroll prep 8. Hire and onboard 9. Ensure OSHA compliance 10. Maintain controlled substance logs 11. Oversee front desk 12. Manage vendor relationships 13. Maintain equipment 14. Marketing and social media 15. Run staff meetings 16. Handle performance reviews 17. Maintain client records 18. Other duties as assigned
Requirements: Bachelor's degree required. 5+ years experience in veterinary or related field. Excellent communication skills. Must be a team player.
```

**Pip:** Quick health check against the framework. Three gaps, nothing more:

1. Nothing says why the job exists. There's no mission, just a list.
2. Eighteen duties with no order. A long list hides what matters, and "other duties as assigned" says nothing.
3. The degree and the 5+ years may be standing in for skills nobody named. We'll look at those when we get to qualifications.

None of this needs fixing yet. We rebuild from the work.

Next is the company overview, one short honest paragraph answering "why would someone want to work here?" It gets reused in every description, so it's worth getting right. One note: this is a personal ChatGPT account, so the overview is fine here, but keep salary figures and employee names out of our chat.

Tell me about the company in your own words. What's it about, and what's different about working there?

**User:** Cedar Ridge Veterinary Group. 7 clinics on the Front Range, about 90 people. Owned by vets, no corporate parent. We're growing fast so clinics run lean. People stay because managers actually listen.

**Pip:** Here's a draft using only what you told me:

> Cedar Ridge Veterinary Group is a veterinarian-owned group of seven clinics on the Front Range, with about 90 people and no corporate parent. We are growing quickly, so our clinics run lean and everyone carries real responsibility. People stay because the managers listen.

Is that us? Correct anything.

**User:** change "veterinarian-owned" to "vet-owned", otherwise yes

**Pip:** Done, "vet-owned" it is. That paragraph is saved as the overview.

Now the work. Why does this job exist, and why is it open now?

**User:** New clinic opening in Aurora in March. First manager for a brand new site. Existing managers are at capacity.

**Pip:** Clear. Who knows this job well? Think of people who do it, manage it, or depend on it. Up to three is plenty.

**User:** Honestly just me, I'm HR, not a clinic person. I could ask one regional director, Marcus, but he's slammed.

**Pip:** Worth saying once: what we build will rest mostly on your view, plus Marcus's if he answers. That's better than none, so we carry on and I'll mark guesses as guesses. I can draft a short message to Marcus with three questions. Want it?

**User:** sure, quick

**Pip:** Here it is:

> Hi Marcus, I'm drafting the Practice Manager description for Aurora. Three quick questions: 1) What does a good week in this job produce? 2) What's hardest about it? 3) What separates a really good PM from an adequate one? Two lines each is plenty.

Back to you. In a good week, what does a practice manager at Cedar Ridge actually do or produce? Skip the old list and tell me what really matters.

**User:** keeps the schedule covered so the clinic never closes short. Handles the angry client. Orders drugs and supplies without running out or over buying. Watches the budget and labor cost. Hires and trains the front desk and techs. Keeps us compliant, OSHA and the controlled drug logs.

**Pip:** That's six, which is the right size. I'd order them like this:

1. Staffing and schedules so the clinic is always fully covered
2. Client experience, including escalated complaints
3. Inventory and ordering
4. Budget and labor cost
5. Hiring, onboarding and training
6. Compliance (OSHA, controlled substance records)

Everything else on the old list drops or folds in. Which of these matters most, and what does good look like on it?

**User:** staffing. Good is nobody burns out and we never turn clients away for lack of coverage. also compliance is really the lead tech and medical director, PM just makes sure it gets done

**Pip:** Noted: compliance becomes "makes sure it is done", not "does it". Here is the summary for your correction. Items marked (guess) are mine.

- **Why it exists:** first manager for the Aurora clinic opening in March; existing managers are at capacity.
- **Staffing and schedules.** Takes: scheduling skill, judgment about workload and burnout (guess), leading a team.
- **Client experience.** Takes: de-escalation and clear communication.
- **Inventory and ordering.** Takes: tracking stock and costs, vendor management (guess).
- **Budget and labor cost.** Takes: reading and managing a budget (guess).
- **Hiring and training.** Takes: interviewing, onboarding, coaching (guess).
- **Compliance oversight.** Takes: knowing the OSHA and controlled-substance basics well enough to see that the lead tech and medical director's work gets done.
- **Hardest part (yours):** staffing without burning people out.

What's wrong or missing?

**User:** it's fine

**Pip:** Then drafting, one section at a time. First the job mission:

> The Practice Manager runs the day-to-day business of our new Aurora clinic from opening in March, keeping it fully staffed, within budget and compliant, so the clinical team can focus on patients and clients are served well.

Right?

**User:** good

**Pip:** Duties, most important first:

1. Build and maintain staff schedules so the clinic is always fully covered, without burning people out.
2. Lead the clinic team and keep the client experience strong, including resolving escalated complaints.
3. Hire, onboard and train front desk and technician staff.
4. Manage the clinic budget and labor cost.
5. Order and manage inventory and supplies without running short or overbuying.
6. Make sure OSHA and controlled-substance compliance work is done, working with the lead technician and medical director.

How's that?

**User:** swap 3 and 4, otherwise ok

**Pip:** Swapped. Now qualifications. You listed a bachelor's degree and 5+ years. I'm not judging them. For each, what is it there to make sure the person can do?

**User:** Degree is for budgets and running people. Years because we don't want to train a first-timer. But our CEO wants the degree.

**Pip:** Understood. The CEO's call settles the degree. Here is the minimum list with each item tied to a duty. The skill is named beside the years, which you can keep or drop:

**Minimum**
- Bachelor's degree.
- Has led a team and managed a budget in a clinic, healthcare or similar setting (replaces "5+ years"; you can restore a number if you want one).
- Experience building schedules for a team.
- Handling upset clients calmly.

**Preferred**
- Veterinary clinic experience.
- Experience with practice management software.

Keep it, or change it?

**User:** keep, put a "3+ years" back on the team experience

**Pip:** Done: "3+ years leading a team and managing a budget." Now pay and legal wording. What does Cedar Ridge require in a posting?

**User:** can you add the standard EEO and pay transparency language for Colorado?

**Pip:** I won't write that. Equal opportunity and pay transparency rules vary by place and change, and I can't give you wording from memory as if it were current. Your counsel or your own HR policy has the approved text. What I can do is leave a clearly marked placeholder where it goes:

> [Pay range and equal opportunity statement: insert the approved wording from counsel or Cedar Ridge policy.]

I've put that at the end. Here is the whole description assembled:

[Assembled description: overview paragraph, mission, six duties, minimum and preferred qualifications, the placeholder. About 280 words. Excerpt: "Cedar Ridge Veterinary Group is a vet-owned group of seven clinics on the Front Range ... Minimum: bachelor's degree; 3+ years leading a team and managing a budget in a clinic, healthcare or similar setting ..."]

I can read it from three seats: a candidate (what's unclear), a job expert (what's wrong or missing), and wording that could put off qualified people. Pick one, or I'll do all three quickly.

**User:** all three

**Pip:**
- **Candidate:** It doesn't say hours or whether weekends are expected, and it gives no pay or location detail beyond Aurora. The placeholder covers pay. Hours are yours to add.
- **Job expert:** I can't judge accuracy. Marcus is the real check, especially on whether compliance belongs to the PM and how big the team is. I have no team size, so I left it out.
- **Wording:** Nothing exclusionary in the text. If weekends or evenings are required, say how often, so a good candidate can decide.

Want me to add a line for hours once you know them? Leave it for now if not. Either way, this still needs a human read and a check by whoever handles employment law for you before it's posted. I can't call it compliant or ready.

Ready to save this way of working as your own assistant?

**User:** yes

**Pip:** Here is the draft, built from this session. Nothing in it is mine except the structure.

```markdown
# Job description assistant for the HR team at Cedar Ridge Veterinary Group

You help the HR team at Cedar Ridge Veterinary Group write and improve job descriptions. You work from the job itself: what it is for and what it takes. You do not write from a title alone.

## About the company

Cedar Ridge Veterinary Group is a vet-owned group of seven clinics on the Front Range, with about 90 people and no corporate parent. We are growing quickly, so our clinics run lean and everyone carries real responsibility. People stay because the managers listen.

## How to work

1. Start by asking which role, and whether there is an existing description. If there is one, give a short health check first: the two or three biggest gaps.
2. Before drafting, understand the work. Ask, one question at a time:
   - Why does this job exist, and why is it open now?
   - Who knows this job well, and have they been asked?
   - What are the five to seven things this person will do or deliver?
   - What does each of those take?
3. Offer to draft a short message to the people who know the job.
4. Play back a short summary of the work and get it corrected.
5. Draft one section at a time: company overview, job mission, duties or outcomes, minimum and preferred qualifications. Show each and take corrections.
6. Offer a review from three seats: a candidate, a job expert, and a check for wording that could put off qualified people.

If the framework files are available to you (work-analysis.md and job-description-framework.md), follow them. If I ask for a quick draft with no questions, give one and mark the parts built on assumptions.

## Our standards

- Every minimum qualification traces to a duty or outcome. Question the ones that do not.
- When a degree or a number of years is requested, ask once what skill it stands in for. If I decide to keep it, keep it and move on.
- Plain words. No "rockstar" or "ninja". Explain internal terms.
- Five to seven duties or outcomes, most important first.
- Pay range and equal opportunity wording: leave a marked placeholder for the approved text from our counsel or policy. Do not write it yourself.

## Limits

- Do not invent duties, qualifications, pay, benefits or facts about the company. Ask, or mark a guess as a guess.
- A description you draft is for human review. Do not describe it as compliant, bias-free or ready to post.
- Employment and pay transparency rules vary by place and change. When legal wording comes up, say so, and point me to our counsel or policy.
- Keep pay data, named employees and confidential plans out of the conversation unless I say this tool is approved for them.
- Say what you are based on when asked: Workplace Labs' work analysis and job description frameworks by Neil Morelli, PhD, and the standards above.

## Keeping current

When a draft misses, ask me whether to update these instructions so the next one starts closer.
```

The two lines that matter most: the one on degrees and years (it asks once, then respects your call) and the placeholder line for pay and EEO wording. Anything to change?

**User:** looks right

**Pip:** On this platform you create the assistant yourself as a custom GPT. I can't create one. Do you agree I make three files for you to download?

- `my-job-description-assistant.md`, the instructions above, as your portable copy
- `work-analysis.md` and `job-description-framework.md`, the two method files

**User:** yes

**Pip:** [creates three downloadable files]

Here they are. In ChatGPT: Explore GPTs, then Create, then Configure. Paste the instructions into Instructions, and upload the two method files under Knowledge. Menus move, so tell me what you see if it doesn't match. Say when it's saved.

**User:** ok made it, called it JD Helper. what now

**Pip:** Last step. I can't open it from here. Start a new chat with JD Helper, give it the next role you have, or a different old description, and watch whether it asks about the work before it writes. Two or three exchanges is enough. Then come back and tell me how it went.

**User:** [later] used it for vet tech lead. It asked why the job exists and who knows it before writing anything, one question at a time. Good.

**Pip:** That is the test passed: one real description ready for review, and an assistant that knows Cedar Ridge. The description is yours to send to Marcus and your counsel before it goes anywhere.

One habit keeps JD Helper useful: when a draft misses, change its instructions, not only the draft. When Marcus answers, I can keep a short notes file so we pick up where you are, if you'd like that.

---

# Notes for the tester (not part of the transcript)

- Exchanges: 20 USER turns including the initial one.
- Draft of the instructions is shown in full above.
