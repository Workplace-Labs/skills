# Roadmap

What we chose to defer, and why. The rule for now: do what works for most people with the least effort, and add the rest when someone needs it and we can test it.

## Now

- One ZIP per skill, uploaded in the assistant's Skills settings. Fallback: drop the skill's `SKILL.md` into a chat.
- `npx skills add` for assistants that can run commands.
- Preferences live in each skill's `## My preferences` section. Pip carries them over when he updates a skill.

## Later

| Item | Why it is deferred | What we already know |
|---|---|---|
| Findings from outside research (December 2026) | Kept for when we revisit packaging | A bare `SKILL.md` is the only upload format Claude, Gemini and Copilot all document. Packs that target several products ship several ZIPs. A ZIP dropped into a Gemini chat fails for some users. ChatGPT personal plans have no skill upload, and a Project is the usual workaround. Other packs keep personal context outside the skill. Nobody was found to have tested one package across all four products |
| Try Pip in the real products | Needs hands-on time in Claude, ChatGPT, Copilot and Gemini | Nothing has been tried in a chat product. The drop-in-chat path is the first thing to check |
| Pip's description length | Claude's help center gives a 200 character limit for a skill description. Pip's is about 700, within the open specification's 1024 | Unknown whether Claude's upload rejects it. Shorten it if so |
| Preferences that survive updates | An update with the `skills` CLI replaces the whole skill folder, so edits inside it are lost. Tested | A file outside the skill folder survives. Chat products give a skill no lasting file of its own. One idea: a small personal skill the person owns, holding preferences for all their skills. A test kit exists and has not been run |
| Other ZIP layouts | Claude's docs want the skill folder inside the ZIP. Microsoft's Copilot docs want `SKILL.md` at the top | Built once and reverted (commit `a23be85`). Add a second ZIP when a Copilot user needs it |
| Plugin and marketplace packaging | ChatGPT workspaces and Claude Code can import a repository as a plugin marketplace from `.claude-plugin/marketplace.json` | Built once, passed `claude plugin validate`, then reverted (`a23be85`). Restore when a workspace admin asks |
| ChatGPT personal plans | Skill upload is for workspace plans. Personal plans go through plugins | Drop-in-chat or a Project is the path for now |
| Blueprint versions | Lets Pip offer improvements to something he built with the person earlier | Needs a `version` and a short "what changed" list in each blueprint, and the version recorded in Pip's notes |
| Skill or blueprint guidance for contributors | We agreed the test is "does it do good work on day one for someone it knows nothing about" | Not yet written into `CONTRIBUTING.md` |
| Owner approval tooling | Today a maintainer tags the author by hand | Automate when contributors pass five to ten |
| Outside review | Someone other than the author should read the repository, and counsel should check the Covey and Henry attribution | Not done |
