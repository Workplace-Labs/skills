# Skills that produce an artifact

Some skills end in a thing the person can open and share: an interactive HTML page, a small dashboard, a formatted report. For example, a workforce planning skill that takes headcount numbers and produces a one-page interactive view by department.

The skill is still a `SKILL.md`. It tells the assistant what to ask for, how to shape the data, and what the artifact must contain. There is no framework to install.

## Check the environment first

- Can the assistant create a file or an artifact here? Most chat apps and coding agents can. If not, the skill can produce the HTML as text for the person to save.
- Where will the person open it, and who else will see it?

## What to capture in the skill

1. **Inputs.** What data it starts from and in what form (a pasted table, a spreadsheet, a few numbers). What to ask when something is missing.
2. **The one question the artifact answers.** A dashboard that answers one question well beats one that shows everything.
3. **Contents.** The few sections or views, in order. What each shows.
4. **Interactions.** Only what helps: a filter, a sort, a toggle. Each one should serve the question.
5. **Look.** Plain and readable. The person's or organization's colors if they gave them. Works on a laptop screen and when printed.
6. **Checks.** Totals match the input. Nothing invented. Any estimate is labeled as an estimate.
7. **Rules that apply everywhere.** A rule such as "describe, do not judge" or "no recommendations" goes near the top of the skill, stated for the whole artifact. A rule tucked under one section tends to be applied to that section only. Test that it holds across the page.

## Rules for the artifact

- **One self-contained file.** HTML, styles and script in a single file, with no external libraries, fonts or network requests. It then opens anywhere, works offline, and sends data nowhere.
- **The data stays in the file.** No calls to outside services. No tracking.
- **Privacy.** Aggregate where possible. Do not put names alongside pay, performance, health or other sensitive details unless the person confirms the file will stay in an approved place.
- **Honest numbers.** Show the date and source of the data. Do not fill gaps with plausible figures.
- **Small.** One screen of content is the target.

## Keeping the skill short

Put the artifact's structure in the `SKILL.md` as a short outline. If an example file helps, save one good output as `assets/example.html` in the skill folder and tell the assistant to follow its structure, instead of describing every detail in prose.

## Testing

Run it with real, safe data. Open the file. Check the numbers against the input by hand, once. Ask the person whether they would send it to their intended audience as it is. If not, find out why and fix that part of the skill.
