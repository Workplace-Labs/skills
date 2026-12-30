# Roadmap

What we chose to defer, and why. The rule for now: do what works for most people with the least effort, and add the rest when someone needs it and we can test it.

## Now

- We build for small businesses and individuals whose tools can reach GitHub. Organizations that block it or restrict plugins are out of scope until one asks.
- Claude: add this repository as a plugin marketplace. Each skill is its own plugin.
- Assistants that run commands: `npx skills add`.
- ChatGPT: upload a plugin ZIP. Gemini, Copilot and others: a ZIP with `SKILL.md` at its top. Both are rebuilt on every push. No hand-made releases.
- Everything personal lives in the person's toolkit files, not inside installed skills. Updates and reinstalls leave it alone.
- Skills are named for what someone would start typing. Overlap is surfaced, not avoided: Pip recommends keeping one.
- What each product supports, with sources and the date checked, is in [platform-support.md](platform-support.md). Recheck it before changing any of this.

## Where this is headed

This library and [AI Foundations Daily Experiments](https://www.workplacelabs.io/courses/ai-foundations/) are two halves of one thing. The experiments teach the mental models and prompting techniques for guiding AI. This library is what people build with them. What makes the pair useful is doing both at once: learning to guide AI while tuning your own AI setup to work for you.

There are two Pips today, and they should feel like one:

- **Pip in the experiments** runs on Agno inside the course, as the lab assistant in My AI Foundations. He helps people learn and build out their toolkit there.
- **Pip in this repository** is a skill people install in their own chat tool. He helps them set up and maintain that toolkit where they work.

The goal: the experiments walk people through installing Pip into their own AI chat tool, as an optional step, so that setting up and maintaining their toolkit gets easier from then on.

| Step | State |
|---|---|
| README links to the experiments and explains how the two fit | Done, December 2026 |
| An experiment that offers installing Pip, with the steps for the learner's own tool | Not started. Lives in the course, using the install steps and platform-support.md from here. Optional, never required to continue |
| Experiments that point to a skill or blueprint from this library when it fits the learner's role | Not started. The catalog's tags (roles, fluency, modes) are what the course would match on |
| Keep the two Pips consistent: same name, voice, principle (the smallest change that makes the greatest difference) and the same toolkit file layout | Not started. Decide which side owns the shared description of Pip |
| Pip here knows about the experiments and can point someone to them when they want to learn, without pushing | Not started |

Open questions: whether what a learner tells Pip in the course can carry over to Pip in their chat tool without them retyping it, and which experiment in a learner's plan is the right moment to offer the install.

## Later

| Item | Why it is deferred | What we already know |
|---|---|---|
| Findings from outside research (December 2026) | Kept for when we revisit packaging | A bare `SKILL.md` is the only upload format Claude, Gemini and Copilot all document. Packs that target several products ship several ZIPs. A ZIP dropped into a Gemini chat fails for some users. Other packs keep personal context outside the skill. Nobody was found to have tested one package across all four products |
| Repeatable scenario runs in the real chat products | The harness in `evals/sim/` reaches command-line assistants only. Claude and ChatGPT have been driven once by an agent in a signed-in browser; nothing is scripted | Plan: sign the Paseo browser in to dedicated test accounts for Gemini and Copilot too, so an agent can drive the products and run the same scenarios there. Jonathan creates the accounts and signs in; no credentials go into the repository or a conversation. Alternative to weigh: Playwright with a saved browser profile, which is scriptable and repeatable without an agent but breaks when menus move and may be stopped by sign-in and bot checks. Start with the agent-driven browser, and script with Playwright only the steps that prove stable. Dropped: virtual machines on a separate computer, because a throwaway folder already gives a clean install and reset. Revisit only for Windows or parallel runs |
| Try Pip in Gemini and Copilot | Needs test accounts | Claude and ChatGPT were tried on Free accounts; results are in platform-support.md |
| Pip's description length | Claude's help center gives a 200 character limit for a skill description. Pip's is about 700, within the open specification's 1024 | Unknown whether Claude's upload rejects it. Shorten it if so |
| Named pathways and role pages | With seven sessions, tags and prerequisites are enough for Pip to work out an order | Decided December 2026: two shelves (Core and library), four tags (tier, roles, fluency, modes), order from `prerequisites`. Add hand-written tracks or a page per role when the library is large enough that a filtered list no longer fits on a screen. Skill-level prerequisites are not modeled yet |
| Blueprint versions | Lets Pip offer improvements to something he built with the person earlier | Needs a `version` and a short "what changed" list in each blueprint, and the version recorded in Pip's notes |
| Skill or blueprint guidance for contributors | We agreed the test is "does it do good work on day one for someone it knows nothing about" | Not yet written into `CONTRIBUTING.md` |
| Owner approval tooling | Today a maintainer tags the author by hand | Automate when contributors pass five to ten |
| Outside review | Someone other than the author should read the repository, and counsel should check the Covey and Henry attribution | Not done |

## Notes to flesh out

What we learned in December 2026 and have not yet turned into guidance. Platform facts come from vendor documentation unless marked tested.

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

Kept in [platform-support.md](platform-support.md), the one place for them.
