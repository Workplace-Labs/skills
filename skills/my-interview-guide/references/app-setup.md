# The interview pages

The skill carries two pages in `assets/`. Both are the Structured Interview Maker by Dave Dubin, PhD, of People Strategies, adapted to run as one file in the person's browser. Both hold the whole flow: the draft guide with revisions, the interview with notes and checkboxes, suggested scores worked out by the page, a comparison of candidates, and Word downloads.

| Page | Needs | Use it |
|---|---|---|
| `interview-guide.html` | Nothing. No account, no key | By default |
| `interview-maker.html` | The person's own Claude API key, billed by use | Only when the person asks for the version that calls the AI by itself |

Never retype or rewrite either page. They are about 240 KB. Copy the file and change only the blocks named below.

## The default page: no API key

You write the guide in this conversation. The page shows it, runs the interview and does the arithmetic. When the page needs an AI again, for a revision or to check notes, it gives the person text to copy to you and a box for your reply.

### 1. Write the guide here

Follow the full guide steps in `SKILL.md` through step 3: the job, the competencies the person confirms, then the guide. Do not print the whole guide in the chat. Say in two or three lines what it covers, then make the page.

### 2. Make the page

1. Copy `assets/interview-guide.html` to a new file named for the job, for example `interview-scheduling-coordinator.html`. Put it where the person chooses, or create it as a file they can download.
2. In the copy, put the guide between `<script id="guide-data" type="application/json">` and the `</script>` that follows it, as one JSON object in this shape:

```json
{
  "role": {"title": "", "level": "", "jd": ""},
  "competencies": [
    {"name": "", "kind": "job", "definition": "", "question": "",
     "probes": ["", "", ""],
     "anchors": {"5": [""], "4": [""], "3": [""], "2": [""], "1": [""]}}
  ],
  "rjp": {"name": "Realistic Job Preview", "preview": "", "question": "",
          "probes": ["", ""],
          "anchors": {"5": [""], "4": [""], "3": [""], "2": [""], "1": [""]}}
}
```

   - `level` is exactly one of: `Entry level`, `Experienced, no direct reports`, `Manager of people`, `Senior leader or executive`.
   - `kind` is `job` for a competency specific to the job, `general` for a general one, `own` for one the person added or their company requires.
   - `jd` can be left empty.
3. If there is company context, put it as plain text between `<script id="company-context" type="text/plain">` and its `</script>`: under 6,000 characters, drawn from `my-company.md` and `my-interview-standards.md`, nothing about named people.
4. Neither block may contain the text `</script>`. In the JSON, write any `</` as `<\/`.

If you can run code, do the copy with a short script instead of editing by hand, for example:

```python
import json, pathlib
page = pathlib.Path("assets/interview-guide.html").read_text()

def fill(page, opening_tag, text):
    slot = opening_tag + "\n</script>"
    assert page.count(slot) == 1 and "</script>" not in text
    return page.replace(slot, opening_tag + "\n" + text + "\n</script>")

page = fill(page, '<script id="guide-data" type="application/json">', json.dumps(guide).replace("</", "<\\/"))
page = fill(page, '<script id="company-context" type="text/plain">', company_context)
pathlib.Path(out_path).write_text(page)
```

If you cannot create or copy files here, the page is not available in this conversation. Say so in one sentence and give the guide as text, in the layout in `guide-layout.md`.

### 3. Hand it over

- If this product shows an HTML file in a side panel or preview, open it there. Otherwise the person downloads it and double-clicks it. If you can run commands, offer to open it.
- Tell them in three lines what they will see: the draft to read through, "Finalize the guide" when it reads right, then the interview page with a notes box and checkboxes for each question.
- Notes and scores are saved in that browser, for that file. Clearing the browser's data removes them, so they should download the Word files they want to keep.

### 4. When the person pastes text from the page

On the page, "Revise", "Try a different question" and "Check all from my notes" show text to copy into the assistant. It begins "You are an I/O psychologist" or "You are helping an interviewer score a structured interview", and ends by asking for a JSON object.

When the person pastes that text here:

- Follow it exactly. It is the method's own instruction for that step.
- Reply with only the JSON object it asks for, in one code block, with nothing before or after it. The person pastes your whole reply back into the page.
- Do not add commentary, and do not change the shape or the ids.
- The fairness rule still applies. If a revision asks for something on the fairness list, return the current version and say why in the `note` field, as the text instructs.

The candidate's name is never in that text. The interviewer's notes are, so the usual care with notes applies.

To change which competencies the guide covers, or to start a different job, write a new guide here and make a new page.

## The API key page

Only when the person asks for it. The page then calls the Claude API directly from their browser, so they never copy and paste.

### 1. Make their copy

Copy `assets/interview-maker.html` to a place the person chooses. Add the company context to its `company-context` block as above. This page has no `guide-data` block: the person enters the job on the page.

### 2. The API key

The person needs a Claude API key. This is separate from a Claude subscription and is billed by use. Say so before they start, in two sentences, including that each interview they build is charged to their API account and that the cost of one interview is small.

**Never ask for the key, and never let it into this conversation.** If the person pastes a key here, tell them to delete that key in the Console and make a new one, and do not use or repeat it. The key goes into the page's Settings and nowhere else. Do not write it into the file, a note, or a context file.

Walk them through it, one step at a time:

1. Go to the Claude Console at platform.claude.com and sign in or create an account.
2. Add a payment method or credit, if the account has none. A new account cannot make requests without it.
3. Open API keys and create a key. Name it something like "Interview Maker".
4. Copy the key. The Console shows it once.
5. Open the page. Settings opens by itself the first time. Paste the key and save.

Menus move. If a step does not match what they see, ask what they see and adapt.

Say once:

- The key is saved in that browser on that computer. Anyone who can use that browser profile can use the key. On a shared computer, do not save it.
- Setting a monthly spend limit in the Console is a good habit.
- At work, an API account is a new place company and candidate information will go, and their IT or security team may have a rule about that. It is their call.

### 3. If the page shows an error

| The page says | What it means |
|---|---|
| Add your Claude API key first | Settings has no key |
| Claude did not accept that API key | The key was mistyped, cut short, or deleted. Make a new one |
| Claude sent back an error about credit or billing | The API account has no credit. Add some in the Console |
| A usage limit for now | Wait a few minutes and try again |
| Could not reach the tool | No connection, or a network that blocks the Claude API. Common on locked-down work networks |

## When the skill is updated

Make new copies the same way. Notes and scores for a page stay in the browser as long as the person keeps using the same file.
