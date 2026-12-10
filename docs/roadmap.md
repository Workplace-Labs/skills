# Roadmap

What we chose to defer, and why. The rule for now: do what works for most people with the least effort, and add the rest when someone needs it and we can test it.

## Now

- We build for small businesses and individuals whose tools can reach GitHub. Organizations that block it or restrict plugins are out of scope until one asks.
- Claude: add this repository as a plugin marketplace. Each skill is its own plugin.
- Assistants that run commands: `npx skills add`.
- Gemini, Copilot and others: one ZIP per skill with `SKILL.md` at its top, rebuilt on every push. No hand-made releases.
- Everything personal lives in the person's toolkit files, not inside installed skills. Updates and reinstalls leave it alone.
- Skills are named for what someone would start typing. Overlap is surfaced, not avoided: Pip recommends keeping one.
- What each product supports, with sources and the date checked, is in [platform-support.md](platform-support.md). Recheck it before changing any of this.

## Later

| Item | Why it is deferred | What we already know |
|---|---|---|
| Findings from outside research (December 2026) | Kept for when we revisit packaging | A bare `SKILL.md` is the only upload format Claude, Gemini and Copilot all document. Packs that target several products ship several ZIPs. A ZIP dropped into a Gemini chat fails for some users. ChatGPT personal plans have no skill upload, and a Project is the usual workaround. Other packs keep personal context outside the skill. Nobody was found to have tested one package across all four products |
| Scenario runs in the real chat products | The harness in `evals/sim/` reaches command-line assistants only. Adding the plugin in Claude and uploading a ZIP in Gemini or Copilot are still checked by hand | Plan: sign the Paseo browser in to dedicated test accounts for Claude, Gemini and Copilot, so an agent can drive the products and run the same scenarios there. Jonathan creates the accounts and signs in; no credentials go into the repository or a conversation. Alternative to weigh: Playwright with a saved browser profile, which is scriptable and repeatable without an agent but breaks when menus move and may be stopped by sign-in and bot checks. Start with the agent-driven browser, and script with Playwright only the steps that prove stable. Dropped: virtual machines on a separate computer, because a throwaway folder already gives a clean install and reset. Revisit only for Windows or parallel runs |
| Try Pip in the real products | Needs hands-on time in Claude, ChatGPT, Copilot and Gemini | Nothing has been tried in a chat product. Start with the open questions in platform-support.md: adding the repository in Claude, and uploading a ZIP in Gemini |
| Pip's description length | Claude's help center gives a 200 character limit for a skill description. Pip's is about 700, within the open specification's 1024 | Unknown whether Claude's upload rejects it. Shorten it if so |
| ChatGPT | Plugins need a command line or a workspace admin, and standalone skills are desktop only | A ChatGPT plugin package (`plugin.json` and `.agents/plugins/marketplace.json`) would be the next thing to add. Built once in another form and reverted (`a23be85`) |
| Named pathways and role pages | With seven sessions, tags and prerequisites are enough for Pip to work out an order | Decided December 2026: two shelves (Core and library), four tags (tier, roles, fluency, modes), order from `prerequisites`. Add hand-written tracks or a page per role when the library is large enough that a filtered list no longer fits on a screen. Skill-level prerequisites are not modeled yet |
| Blueprint versions | Lets Pip offer improvements to something he built with the person earlier | Needs a `version` and a short "what changed" list in each blueprint, and the version recorded in Pip's notes |
| Skill or blueprint guidance for contributors | We agreed the test is "does it do good work on day one for someone it knows nothing about" | Not yet written into `CONTRIBUTING.md` |
| Owner approval tooling | Today a maintainer tags the author by hand | Automate when contributors pass five to ten |
| Outside review | Someone other than the author should read the repository, and counsel should check the Covey and Henry attribution | Not done |

## Notes to flesh out

What we learned in December 2026 and have not yet turned into guidance. Platform facts come from vendor documentation and were not tried in the products.

### Skill or blueprint

The test: does it do good work on day one, for someone it knows nothing about?

- Yes: a skill. If it can be tuned, it reads `<name>/preferences.md` from the person's toolkit.
- No, it needs the person's own material before it is useful: a blueprint, with a template the session fills in.

Three levels of personalization follow from that: none (a plain skill), tuning (a skill with preferences), and built with the person (a blueprint). Blueprints that adopt an existing skill, like the Meeting Partner one, stay Workplace Labs only. Open question: how much of this a contributor needs to read before they submit.

### Where personal context lives

Decided December 2026: the assistant's own personalization settings for who the person is, and one `my-ai` folder for everything else: short files at the top, `documents/` for originals, a folder per skill, and `START-HERE.md` as the map. Next: bring the AI Toolkit starter pack in line with this layout. Open question: in a chat app, whether a skill used outside the toolkit's Project can find these files. Untested.

### Updates

Skills stay directly installable and updatable. Blueprints are the reference Pip returns to when he improves something he built with the person. That needs a version on each blueprint, a short "what changed" list, and the installed version in Pip's notes.

### Platform facts worth keeping

- Claude: skills need code execution turned on. The ZIP holds the skill folder.
- Copilot: wants `SKILL.md` at the top of the ZIP.
- ChatGPT: skill upload is for Business, Enterprise and Edu. Personal plans use plugins or a Project. Custom GPTs retire on 11 December 2026. Workspace admins can import a GitHub repository as a plugin marketplace.
- Gemini: skills are replacing Gems. Uploads fail on hidden files.

### Test kit

A small kit for trying a profile skill that other skills read, in folder, flat and plugin layouts, was built and never run. It is not in this repository. Rebuild it when we take up "Preferences that survive updates".
