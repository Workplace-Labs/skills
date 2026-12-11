# Scenario runs against a real install

`run.py` installs skills into a throwaway folder with `npx skills add`, holds a conversation there with headless Claude Code, and has a judge mark the transcript. Deleting the folder is the reset, so every run starts clean.

```
uv run evals/sim/run.py                    # list scenarios
uv run evals/sim/run.py new-user-core      # run one
uv run evals/sim/run.py --all              # run all
```

It needs the `claude` command signed in, and Node for `npx`. A scenario costs a few dollars on Sonnet.

## Roles

| Role | What it is | What it sees |
|---|---|---|
| Assistant | Claude Code in the throwaway folder, with the skills installed and file edits allowed | The folder and the person's messages |
| Person | A second model with a persona card and no tools | Only what the assistant said |
| Judge | Sonnet, no tools | The transcript, the files left behind, and the expectations |

## A scenario

One file in `scenarios/`:

| Key | Meaning |
|---|---|
| `id`, `description` | Name and what it probes |
| `install` | Skills to install before the first session |
| `files` | Optional files to place in the folder first, as `path: content` |
| `persona` | The card the person plays from, including what they do in each session |
| `sessions` | A list. Each has an `opening` line and a cap on `turns`. Each is a new conversation in the same folder. `before: reinstall` installs the skills again first, as an update does |
| `expect` | What the judge checks, one line each |

## Output

`runs/<date>-<scenario>/transcript.md` and `result.json`, which also lists the skills each session loaded. Check that first: a skill that never loaded was not tested. The folder is not committed. To keep a run as evidence, read it, then copy the transcript into `evals/pip/transcripts/` and add a row to `evals/pip/README.md`.

## Limits

- This counts as `simulated`. A model plays the person. It finds gaps in instructions and says nothing about how real people respond.
- It covers assistants that run commands, and only Claude Code so far. Installing through the Claude Plugins menu, or uploading a ZIP in Gemini or Copilot, is still checked by hand.
- The assistant can see who is signed in on the machine. `run.py` replaces the tester's name and email in the saved transcript and counts how often they appeared, but the assistant may still have used them. None appeared in the December 2026 runs.
- The assistant can only write inside the throwaway folder, and is told that folder is the person's home. Nothing is written elsewhere on the machine.
- Claude Code will not let the assistant edit an installed skill's files in this mode. Personal files live in the toolkit folder instead, which it can write.
- The judge is a model. Read the transcript before acting on a pass or a miss.
