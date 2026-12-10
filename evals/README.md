# Evals

Evidence behind the `evaluated` label in each resource's `RESEARCH.md`. Kept at the repository root so test material is not shipped inside installed skills.

| Folder | What it holds |
|---|---|
| `pip/` | Scenario runs for Pip and the blueprints he facilitates |
| `sim/` | The harness that runs a scenario against a real install in a throwaway folder. See its README |

Levels:

- `none`: not tested.
- `simulated`: a model played the assistant and a scripted user. Useful for finding gaps in instructions. It says nothing about how real people respond.
- `piloted`: real people used it in a real product, and what happened was written down.

Add a folder per resource when it gets its own evidence. Record what was run, the date, what failed, and what was not run.
