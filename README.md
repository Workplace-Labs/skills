# Pip

Pip helps you build your own AI toolkit inside the AI assistant you already use. One step at a time.

He is a mentor, not a product catalog. Ask him to set up your assistant so it knows you, to find or review a skill, or to turn something you do every week into a skill of your own. He recommends the smallest change that will make a real difference, and he is happy to tell you that what you have is enough.

## Get Pip

Paste this into your coding agent, such as Claude Code, Codex or Grok Build (formerly Cursor).

```text
Install only the pip-mentor skill from https://github.com/Workplace-Labs/skills.
Use a supported installation route at user or account scope if available.
If project scope is the only option, ask me before installing there. Walk me
through any manual steps, then help me get started with Pip.
```

**In Claude** (web, desktop or Cowork):

1. Open Plugins in the sidebar and choose Add, then "Add marketplace", then "Add from a repository".
2. Enter `Workplace-Labs/skills`.
3. Add the plugin named `pip-mentor`. Code execution has to be on in Settings.
4. Turn on updates, or you will stay on today's version: choose Add, then "Manage marketplaces", open the "..." menu next to the marketplace you just added and switch on "Sync automatically".

**For Claude Code**, run these terminal commands to install Pip for your user.

```sh
claude plugin marketplace add Workplace-Labs/skills
claude plugin install pip-mentor@workplace-labs --scope user
```

**Terminal fallback** for installing Pip across projects in coding agents supported by the Skills CLI.

```
npx skills add Workplace-Labs/skills --skill pip-mentor --global
```

**In ChatGPT:**

1. Download [pip-mentor-plugin.zip](https://github.com/Workplace-Labs/skills/releases/latest/download/pip-mentor-plugin.zip). Do not unzip it.
2. Open Plugins in the sidebar and choose Add, then "Upload plugin archive".
3. Choose the file, then "Add plugin", then "Install plugin".

**In Gemini or Copilot:**

1. Download [pip-mentor.zip](https://github.com/Workplace-Labs/skills/releases/latest/download/pip-mentor.zip). Do not unzip it.
2. Upload it where your assistant adds skills.

## The three things everyone sets up

1. **Install Pip.** That is the step above.
2. **Personalize your AI tool.** Five minutes. Pip helps you write a short profile and save it in your tool's settings, so every conversation starts with your context.
3. **Build your Sidekick.** About fifteen minutes. Pip turns that profile into a work partner that knows your role, your work and how you like to collaborate.

To begin, say: "Pip, help me get started." He works the same way in Claude, ChatGPT, Gemini and Copilot.

After that, pick from the [library](docs/library.md) what fits your role. Pip suggests one new thing a day and lays out a path when one session builds on another.

## Learn as you build: AI Foundations Daily Experiments

A toolkit helps most when you know how to guide the AI that runs it. [AI Foundations Daily Experiments](https://www.workplacelabs.io/courses/ai-foundations/) is the learning side of this library. Each day brings one short experiment, about 5 to 10 minutes, written for your role: one mental model or prompting technique, an activity to get the feel of it, and a prompt to try on your own real work in your own AI tool.

The two are meant to go together. The experiments teach you how to guide AI. Pip helps you add the skills that fit your work, one at a time, as you go. So you are not studying AI in the abstract or collecting skills you never open: you get better at directing your assistant while your assistant gets better at working for you.

Most training teaches about AI and leaves your setup as it was. Most skill libraries hand you tools and leave the learning to you. Doing both together, a little each day, is the point.

You do not need the experiments to use Pip, or Pip to do the experiments.

## What is in this repository

| Folder | What it holds |
|---|---|
| `skills/` | Installable skills in the [Agent Skills](https://agentskills.io) format. Pip is one of them. |
| `blueprints/` | Guided sessions that Pip leads you through. They are never installed. |
| `packs/` | Short notes on skill packs and prompt kits Pip may suggest, most of them other people's work. |
| `catalog.json` | The generated list of all of them. [docs/library.md](docs/library.md) is the same list as a page. |

Have a skill that works well for you? See [CONTRIBUTING.md](CONTRIBUTING.md). Agent instructions are in [AGENTS.md](AGENTS.md). The design is in [docs/architecture.md](docs/architecture.md).

## Research and ownership

Each skill has a `RESEARCH.md` listing what it is built on: the professional experience, published guidance and evaluations behind it, with dates and links. So do the blueprints that build something new. Read it before you rely on a skill for a decision. A skill is owned by one person, either a Workplace Labs expert or an outside contributor who wrote it. The owner decides on changes, as [CONTRIBUTING.md](CONTRIBUTING.md) describes.

Menus in these products move often. What we know about each one, and when we last checked, is in [docs/platform-support.md](docs/platform-support.md).

## Attribution

Developed by Workplace Labs as part of our People-First AI initiative.

We encourage individuals and organizations to use, adapt and share this resource, including for commercial purposes.

When sharing or adapting this work, please acknowledge Workplace Labs and link to the original resource.

We also encourage preserving the research acknowledgments, recognizing the authors, researchers and practitioners whose work informed its development. Each resource lists them in its `RESEARCH.md`. Skills contributed by others name their author, so please credit them too.

### Contributors

- **Dave Dubin, PhD, [People Strategies](https://people-strategies.com/).** He contributed the Structured Interview Guide skill, based on his free [Structured Interview Maker](https://people-strategies.com/structured-interview-maker/).

## License

Apache-2.0. See [LICENSE](LICENSE).
