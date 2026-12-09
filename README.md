# Pip

Pip helps you build your own AI toolkit inside the AI assistant you already use. One step at a time.

He is a mentor, not a product catalog. Ask him to set up your assistant so it knows you, to find or review a skill, or to turn something you do every week into a skill of your own. He recommends the smallest change that will make a real difference, and he is happy to tell you that what you have is enough.

## Get Pip

**If your assistant can run commands** (Claude Code, Cursor, Codex and similar):

```
npx skills add Workplace-Labs/skills --skill wl-pip
```

**If you use a chat app** (Claude, ChatGPT, Gemini, Copilot):

1. Download [wl-pip.zip](https://github.com/Workplace-Labs/skills/releases/latest/download/wl-pip.zip). Do not unzip it.
2. Open your assistant's Skills settings and upload it. In Claude, turn on code execution in Settings first.
3. Turn the skill on.

Then say: "Pip, help me get started."

## What is in this repository

| Folder | What it holds |
|---|---|
| `skills/` | Installable skills in the [Agent Skills](https://agentskills.io) format. Pip is one of them. |
| `blueprints/` | Guided sessions that Pip leads you through. They are never installed. |
| `catalog.json` | The generated list of both. |

Have a skill that works well for you? See [CONTRIBUTING.md](CONTRIBUTING.md). Agent instructions are in [AGENTS.md](AGENTS.md). The design is in [docs/architecture.md](docs/architecture.md).

## Attribution

Developed by Workplace Labs as part of our People-First AI initiative.

We encourage individuals and organizations to use, adapt and share this resource, including for commercial purposes.

When sharing or adapting this work, please acknowledge Workplace Labs and link to the original resource.

We also encourage preserving the research acknowledgments, recognizing the authors, researchers and practitioners whose work informed its development. Each resource lists them in its `RESEARCH.md`. Skills contributed by others name their author, so please credit them too.

### Contributors

- **Dave Dubin, PhD, [People Strategies](https://people-strategies.com/).** The Structured Interview Guide skill is adapted, with his permission, from his free [Structured Interview Maker](https://people-strategies.com/structured-interview-maker/).

## License

Apache-2.0. See [LICENSE](LICENSE).
