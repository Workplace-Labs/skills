# The library

Generated from `catalog.json` by `scripts/build.py`. Do not edit by hand.

## Core: what everyone sets up

Do these first, in this order. Pip leads each session.

1. **Install Pip.** See the [README](../README.md#get-pip).
2. **Personalize Your AI Tool.** A short profile saved in the person's AI tool that every new conversation reads, and a copy they keep.
3. **Build Your Sidekick.** A Sidekick configured in the person's own AI assistant, used once on a real task, with a portable copy they own.

## Library: pick what fits your work

A session is a guided activity Pip leads toward a specific outcome. A skill is a reusable capability you can install in your AI assistant. Some sessions help you install and use a skill. You can also install a skill directly.

Use **For** to find resources designed for your role or for everyone. **Fluency** describes how you work with AI and helps you choose a useful next step. **Prior sessions** lists any sessions to complete first. Read the session for technical or access requirements.

For example, [Install a Trello Change Relay](../blueprints/install-trello-relay/BLUEPRINT.md) is an advanced developer session that requires an existing Linux VPS. Anyone can use [Trello Triage](../skills/trello-triage/SKILL.md) independently with a connector or pasted card content.

Ask Pip for any of these by name. He suggests one new thing a day, and more only if you ask.

| Session | What you end up with | For | Fluency | Way of working | Prior sessions | Installs |
|---|---|---|---|---|---|---|
| Build Your First Structured Interview | One structured interview guide for a real open job, and an interview skill that knows the person's company and its hiring standards. | hr, recruiter, hiring-manager | guide | collaboration | None | Structured Interview Guide |
| Meet Milo, Your Meeting Partner | Milo helped with one real meeting, the person knows his five modes and how to call him, and he is tuned to the meetings they run and attend. | everyone | guide | collaboration, preparation | None | Meeting Partner (Milo Mentor) |
| Turn Your Work Into a Skill | One reusable prompt or skill built from the person's own work pattern, tested on a real example, and saved in their toolkit. | everyone | guide | collaboration | None |  |
| Install a Trello Change Relay | A sandbox-board change reaches the laptop over HTTPS, and the developer can refresh the board, resume from a checkpoint, and remove the integration. | developer | integrate | collaboration, preparation | None |  |
| Build Your Job Description Assistant | One real job description the person would be willing to send for review, and their own job description assistant that knows their company and their standards. | hr, recruiter, hiring-manager | guide | collaboration | None |  |
| Discover Your Unique Contribution | A one-page contribution profile the person recognizes as theirs, and a Sidekick that uses it to give better-judged help. | everyone | integrate | preparation | Build Your Sidekick |  |

## Skills

| Skill | Install name | By | For | Fluency | Way of working |
|---|---|---|---|---|---|
| Pip | `pip-mentor` | Workplace Labs | everyone | use | collaboration, preparation |
| Structured Interview Guide | `interview-guide` | Dave Dubin, PhD, People Strategies | hr, recruiter, hiring-manager | guide | collaboration |
| Meeting Partner (Milo Mentor) | `meeting-partner` | Workplace Labs | everyone | guide | collaboration, preparation |
| Trello Triage | `trello-triage` | Workplace Labs | everyone | use | collaboration, preparation |

## Packs and prompt kits

Collections Pip knows about and may suggest. Most are other people's work. Each has a short card with when to use it and what to watch out for.

| Pack | What it is | By | For | Our take |
|---|---|---|---|---|
| [Concise Output (Caveman-based)](../packs/caveman-prompting.md) | Seven prompts that make an AI answer briefly while keeping commands, numbers and constraints exact. Mostly for people using coding agents. | Workplace Labs, based on Julius Brussee's work | developer | recommend |
| [ChartHop HR Prompt Library](../packs/charthop-hr-prompts.md) | A free web article of copy-and-paste prompts for HR and People Ops covering survey summaries, vendor comparison, onboarding and testing how an announcement will land. | ChartHop (HR software vendor) | hr, manager | recommend |
| [Compound Engineering Prompts](../packs/compound-engineering-prompts.md) | Ten prompts that walk a software task from goal and options through plan, build, review, simplify and writing down the lesson. | Workplace Labs, based on Every Inc's work | developer | recommend |
| [Compound Engineering](../packs/compound-engineering.md) | A large plugin for AI coding tools that guides developers through brainstorm, plan, build, review and saving lessons, with optional hands-off modes that open pull requests. | Every Inc (maintained by Kieran Klaassen and Trevin Chow) | developer | with-care |
| [Compound Knowledge](../packs/compound-knowledge.md) | Six Claude Code skills that take office work from brain dump to plan, review and delivery, then save the lessons to files for next time. For people who plan, write briefs or run campaigns. | Every Inc | everyone | recommend |
| [gstack-Inspired Stages](../packs/gstack-inspired.md) | Five prompts that take a product idea through hard questions, a scope call, a build plan, a review gate and a pull request note. | Workplace Labs, based on Garry Tan's work | developer, founder | recommend |
| [J Wynia Agent Skills](../packs/jwynia-agent-skills.md) | A personal collection of 119 skills, about half for fiction writing, the rest for coding, research, documents and productivity. Best used by picking one skill at a time. | J Wynia (individual) | writer, developer | recommend |
| [Agentic Coding (from a Karpathy talk)](../packs/karpathy-agentic-coding.md) | Ten prompts for people using an AI coding agent: inspect, write a spec, work in test loops, debug, simplify, review and verify. | Workplace Labs, based on Andrej Karpathy's work | developer | recommend |
| [Workplace Labs HR](../packs/workplace-labs-hr.md) | Six prompts for HR and people managers: coaching, draft review, source checking, retention plans, focus group summaries and AI pilot risks. | Workplace Labs | hr, manager | recommend |
| [Workplace Labs Thinking](../packs/workplace-labs-thinking.md) | Four prompts for working through a decision: options and tradeoffs, a premortem, multiple choice questions and a one-page decision summary. | Workplace Labs | everyone, manager | recommend |
| [Workplace Labs Top 5](../packs/workplace-labs-top5.md) | Five short follow-up prompts that get any AI chat to interview you, challenge your work and save what worked. For anyone. | Workplace Labs | everyone | recommend |

Fluency: The Workplace Labs AI Fluency Level at which this is a good next step. **understand:** Unsure what AI can do. **use:** Uses AI for drafts and summaries, starting from scratch each time. **guide:** Gives context, asks for options, pushes back on answers. **integrate:** Has reusable prompts, assistants or skills, and thinks in workflows. **expand:** Uses AI to take on harder work and improve their judgment. [Read the guide](https://docs.workplacelabs.io/doc/ai-fluency-levels-iDgbnCh7Wd).

Way of working: Which of the Three Ways to Work with AI it supports. **delegation:** AI does it for me. **collaboration:** AI does it with me. **preparation:** AI helps me prepare and get better. [Read the guide](https://docs.workplacelabs.io/doc/three-ways-to-work-with-ai-a-framework-for-hr-professionals-LuJKXLM3mm).
