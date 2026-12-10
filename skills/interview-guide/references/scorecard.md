# The scorecard

`assets/scorecard.html` is a small page the interviewer has open during the interview: each question with its follow-ups, a notes box, the behaviors to check off, a suggested score, their own score, and a button that copies the results to paste back to you. It needs no account and no API key.

Everything else stays in the conversation: writing and revising the guide, a second opinion on scores, comparing candidates and Word documents.

## Make it

Give the person the page with their guide in it. Change only the JSON block `<script type="application/json" id="guide">`. Every other character of the page stays exactly as it is. Do not redesign it, shorten it or add to it.

- **If the file is on your disk:** copy it and replace the `{}` in that block with the guide.
- **If you can read the file but not open it from code:** read it, then write the whole file out again exactly, with the guide in that block. It is short. Do not ask the person to download or attach anything.

Name the file for the job, for example `scorecard-scheduling-coordinator.html`, and give it to them as a file.

The block holds one JSON object:

```json
{
  "title": "Job title",
  "competencies": [
    {"name": "", "definition": "", "question": "",
     "probes": ["", "", ""],
     "anchors": {"5": [""], "4": [""], "3": [""], "2": [""], "1": [""]}}
  ],
  "preview": {"name": "Realistic Job Preview", "readAloud": "", "question": "",
              "probes": ["", ""],
              "anchors": {"5": [""], "4": [""], "3": [""], "2": [""], "1": [""]}}
}
```

- Put in the guide exactly as the person last saw it, every anchor included.
- For a single quick question, give one item in `competencies` and leave out `preview`.
- The JSON must not contain `</`. Write it as `<\/`.

If you cannot create files here, say so in one sentence and give the guide as text, in the layout in `guide-layout.md`.

## Hand it over

Say this, briefly, in your own words:

**How to use it:** Download the file and open it. Take notes, check what you hear and pick a score. Use "New candidate" for the next person. Afterward, choose "Copy results" and paste them here.

**Before your first interview:**

- Ask everyone the same questions, in the same order.
- Write down what they said and did, not what you thought of them.
- Score right after each interview, before you talk it over with anyone.

If others will interview, add that each person uses their own copy of the file, and that it helps to walk them through it first. Then end with the next step from `SKILL.md`.

Notes and scores are saved in that browser, for that file.

## When they paste results

The text starts "Interview results:". It has, for each question, their notes, the behaviors they checked, the page's suggested score and their own score. Follow `scoring.md`.
