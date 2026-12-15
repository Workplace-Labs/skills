# The page

`assets/scorecard.html` holds the whole guide and everything after it, in three tabs. Guide: every question with its follow-ups and rating scale, the realistic job preview, instructions for the interviewer, and a button to print or save as PDF. Interview: a notes box, the behaviors to check off, a suggested score and their own score for each question, per candidate. Compare: every candidate's scores side by side, with no ranking, and a button that copies all results to paste back to you. It needs no account and no API key.

The conversation keeps the language work: writing and revising the guide, matching notes to the scale, evidence coaching, where candidates differ and what they still do not know.

## Make it

Give the person the page with their guide in it. Change only the JSON block `<script type="application/json" id="guide">`. Every other character of the page stays exactly as it is. Do not redesign it, shorten it or add to it.

Read the file, then write the whole file out again exactly, with the guide in that block, under the new name. It is about 230 lines. Do not copy it with a command, do not write a scratch file, and do not ask the person to download or attach anything.

Name the file for the job, for example `interview-scheduling-coordinator.html`, and give it to them as a file.

The block holds one JSON object:

```json
{
  "title": "Job title",
  "competencies": [
    {"name": "", "definition": "", "question": "",
     "probes": ["", "", ""],
     "anchors": {
       "5": ["", "", ""],
       "4": ["", "", ""],
       "3": ["", "", ""],
       "2": ["", "", ""],
       "1": ["", "", ""]}}
  ],
  "preview": {"name": "Realistic Job Preview", "readAloud": "", "question": "",
              "probes": ["", ""],
              "anchors": {"5": [""], "4": [""], "3": [""], "2": [""], "1": [""]}}
}
```

- Copy the guide from the conversation word for word: every question, follow-up and anchor, as the person last saw it. Do not rewrite or summarize it.
- Each anchor is its own string, because each one gets its own checkbox. A level with three anchors is a list of three strings, never one long sentence. The page works out the suggested score from these.
- For a single quick question, give one item in `competencies` and leave out `preview`.
- The JSON must not contain `</`. Write it as `<\/`.

If you cannot create files here, say so in one sentence and give the guide as text, in the layout in `guide-layout.md`.

## Hand it over

Say this, briefly, in your own words:

**How to use it:** Download the file and open it. The Guide tab is for reading before the interview, and it prints. In the interview, use the Interview tab: listen and take notes. Right after, check what you heard and pick a score. Use "New candidate" for the next person. The Compare tab shows everyone side by side. Choose "Copy results" or "Copy all results" and paste them here for a second opinion.

The Guide tab opens with a short Before you start list, so do not repeat it here.

Notes and scores are saved in that browser, for that exact guide, so change questions and rating scales before the first interview. If others will interview, add that it helps to walk them through the page first.

## When they paste results

The text starts "Interview results:" for one candidate, or has several of those in a row for the Compare tab's "Copy all results". It has, for each question, their notes, the behaviors they checked, the page's suggested score and their own score. Follow `scoring.md`.
