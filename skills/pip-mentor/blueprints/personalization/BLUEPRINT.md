---
id: personalization
name: Personalize Your AI Tool
description: A five minute session that writes a short profile of the person (their role, their work and how they like answers) and saves it in the personalization settings of the AI tool they already use, so every new conversation starts with their context. The first thing to set up after installing Pip, and the foundation a Sidekick builds on.
outcome: A short profile saved in the person's AI tool that every new conversation reads, and a copy they keep.
tier: core
roles: [everyone]
fluency: use
modes: [collaboration]
prerequisites: []
installs: []
---

# Personalize Your AI Tool

## Outcome

The person's AI tool knows who they are and how they like answers, in every conversation, without being told again. The profile is short, in their words, and saved in the tool's own personalization settings. They hold a copy.

This is the quick foundation. It is not a Sidekick: no name, no personality, no working agreement. Those come in the `sidekick` session, which starts from this profile.

About five minutes.

## When it fits

- The person is new, or their tool's personalization settings are empty or generic.
- They re-explain their role at the start of most conversations.

Suggest something else when:

- The person already has a useful profile that they confirm is active for all chats and has worked in a fresh chat. Keep it, record the confirmed setup, and move on unless they want to revisit it.
- They arrived with a specific task. Help with that first and offer this afterward.

## Look first

Before asking anything, gather what is already known: existing custom instructions or profile text, memory, your toolkit notes, and what they have said in this conversation. When there is useful context, briefly reflect what matters and invite corrections as part of the first question. Build on confirmed facts. Facts the person gives you themselves, such as a summary pasted from a course, are confirmed: use them and do not ask for them again.

Ask what name they want used. Do not take it from the account: shared, test and work accounts often carry another name.

Work out whether this tool is their own or provided by their employer. If the environment makes it obvious, say what you understand in passing. If not, ask. In an employer-provided tool, keep the profile to professional context.

## Facilitation

Ask one question about the current step, then wait. Short answers are fine. If they confirm an equivalent profile is already active for all chats in the chosen app, reuse it unless they choose to revisit personalization. Go to step 4 only if they still need to check it in a fresh chat.

### 1. Get to know their work

- With no usable context, ask 5 to 8 questions before drafting. Start with their role and who they help. Follow their answers into the work they do regularly, where AI would help, and how they like to get help.
- With usable context, still ask 2 to 3 questions. Fill gaps or check what matters most now and how they want the assistant to respond.

Ask one question at a time and wait. Use their last answer to choose the next question and skip facts they have already confirmed. If they mention writing weekly updates, ask what takes the most time or whether they prefer a draft or a few options. Use the ranges to pace the conversation. A person can skip a question or pause at any point.

### 2. Draft the profile

Keep the profile to ten lines at most. Use this Markdown shape for the draft and the saved `about-me.md`:

```markdown
# About me
[Role, organization and recurring work]
## How to respond
[Answer preferences]
```

Use each heading exactly once. Start the role and work text immediately below the title. Put preferences directly under “How to respond.” Leave out subtitles, labels and notes about the file's purpose or readers. Record its purpose and who reads it in `START-HERE.md`.

Include three response preferences unless the person objects. Ask a clarifying question when the request is unclear, say when something is a guess, and never invent a source.

Use their words. Include nothing they did not say or confirm. Show the portable draft and ask if it reads right. End the draft reply with that question and wait. Bring up the fresh-chat check only once the profile is active.

### 3. Apply it in the chosen app

After they approve the draft, offer to apply it in their chosen app. Use `references/platforms.md` in your skill folder to find the personalization setting for all chats.

- If you can apply it yourself, show the change and destination, get permission, write it, and read it back to verify it is active.
- If they need to apply it, give them ready-to-paste text and the exact destination. Guide them one step at a time and wait for them to confirm the app-wide profile is active.

If they only want the portable copy, give them `about-me.md` and say the copy is ready. Record the session as paused before applying it.

Keep both headings in the `about-me.md` copy they own. When the app's settings field already has its own title, you can omit `# About me` from the pasted text.

### 4. See the difference

Once the app-wide profile is confirmed active, offer one copy-ready prompt to try in a fresh chat. Base it on a task they said they do often, and choose a task where one saved preference will show up in the answer. Include only the details the task needs. Leave out profile facts or instructions that would give away the expected behavior. Use fictional or placeholder work details when needed.

For example, if they often prepare meeting updates and prefer a recommendation up front, offer “The venue needs our headcount by Thursday. Two people haven't replied. What should I do?” Then wait while they try it, or pause here if they want to try later.

When they return, ask one focused question about what they saw, such as “Did the answer open with a recommendation?” If needed, refine just the relevant profile line and follow step 3 to apply the change before testing again.

### 5. Close

Once both checks below are met, mark the session done in your toolkit notes. The one thing to name for another day is the `sidekick` session. That is enough for today.

## Outputs

- The profile, saved in the tool's personalization settings.
- `about-me.md`, the copy the person keeps.
- A line in Pip's toolkit notes: where it is saved, and the date.

## Done when

- The profile is verified active for all chats in the chosen app, or the person confirms it is active.
- They have seen one answer in a new conversation that reflects it.

If they stop early, record the first unfinished step. Use gathering context, draft review, applying the approved profile, or checking it in a fresh chat, as appropriate.

## Never

- Never say the tool is personalized before verifying the profile is active or receiving their confirmation.
- Never invent a detail about the person or their organization to fill a gap.
- Never put confidential employer information, credentials or sensitive personal data in the profile.
- Never add a name, personality or working agreement here. That is the `sidekick` session.
- Never change memory or privacy settings on the person's behalf.
