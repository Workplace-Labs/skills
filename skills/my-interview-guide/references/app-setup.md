# Setting up the app

`assets/interview-maker.html` is the Structured Interview Maker by Dave Dubin, PhD, of People Strategies, adapted to run as one file in the person's own browser. It has the whole flow: the job, what matters, the draft guide with revisions, the interview with notes and checkboxes, scoring, a comparison of candidates, and Word downloads.

It talks to the Claude API directly from the browser, with the person's own API key. There is no server. Follow these steps in order, one at a time, and wait for the person at each one.

## 1. Make their copy

1. Write the company context: one block of plain text, under 6,000 characters, drawn from `my-company.md` and `my-interview-standards.md`. Put the things that change an interview first: competencies or values every interview must cover, what is hard about working there, where the interview sits in their process. Leave out anything about named people. Show it to the person and get a yes.
2. Copy `assets/interview-maker.html` to a place the person chooses, for example their Documents folder, or create it as a file they can download. Do not change the original in the skill.
3. In the copy, put the company context between `<script id="company-context" type="text/plain">` and the `</script>` that follows it. Change nothing else in the file. The context must not contain the text `</script>`.

If you cannot create or copy files here, the app is not available in this conversation. Say so in one sentence and build the interview in conversation instead, with the full guide steps in `SKILL.md`.

If there is no company context yet, skip steps 1 and 3 and copy the file as it is. The person can add context later under Settings in the app.

## 2. The API key

The person needs a Claude API key. This is separate from a Claude subscription and is billed by use. Tell them this before they start, in two sentences, including that each interview they build is charged to their API account and that the cost of one interview is small.

**Never ask for the key, and never let it into this conversation.** If the person pastes a key here, tell them to delete that key in the Console and make a new one, and do not use or repeat it. The key goes into the app's Settings and nowhere else. Do not write it into the file, a note, or a context file.

Walk them through it:

1. Go to the Claude Console at platform.claude.com and sign in or create an account.
2. Add a payment method or credit, if the account has none. A new account cannot make requests without it.
3. Open API keys and create a key. Name it something like "Interview Maker".
4. Copy the key. The Console shows it once.

Menus move. If a step does not match what they see, ask what they see and adapt.

Two things to say once:

- The key is saved in that browser on that computer. Anyone who can use that browser profile can use the key. On a shared computer, do not save it.
- Setting a monthly spend limit in the Console is a good habit.

If they are setting this up at work, say once that an API account is a new place company and candidate information will go, and that their IT or security team may have a rule about that. It is their call.

## 3. Open it

1. Open the copy in a browser. If you can run commands here, offer to open it. If not, they double-click the file.
2. Settings opens by itself the first time. They paste the key and save. The company context is already there.
3. They enter a real job and a level, and choose "Build my interview".

Stay for the first guide. If the app shows an error, ask them to read it to you. The usual ones:

| The app says | What it means |
|---|---|
| Add your Claude API key first | Settings has no key. Open Settings |
| Claude did not accept that API key | The key was mistyped, cut short, or deleted. Make a new one |
| Claude sent back an error about credit or billing | The API account has no credit. Add some in the Console |
| A usage limit for now | Wait a few minutes and try again |
| Could not reach the tool | No connection, or a network that blocks the Claude API. Common on locked-down work networks |

## 4. Afterward

- Guides, notes and scores are kept in that browser. Clearing the browser's data removes them, so they should download the Word files they want to keep.
- The candidate's name is never sent to Claude. Notes are, when they choose "Check all from my notes".
- To change the company context, they edit it under Settings. Update `my-company.md` and `my-interview-standards.md` to match, so a new copy starts from the same place.
- When the skill is updated, make a new copy of the app the same way. The saved key and context stay in the browser.
