# Models - which model each tier means here

The one home for model names. Stages name a tier; this file says what runs it. How to choose a tier: the ladder in the icm-architect skill, `references/models.md`.

| Tier | Model | Use for |
|---|---|---|
| `script` | none | exact rules: a command in `_tools/` |
| `light` | {smallest model, e.g. haiku} | clear, low-judgment, easy to check |
| `standard` | {middle model, e.g. sonnet} | ordinary drafting, coding, summarizing |
| `deep` | {strongest model, e.g. opus} | ambiguous, or expensive to get wrong |

Run a stage in a subagent on its tier's model when the tool allows it. If a stage fails its check on quality, rerun it one tier up. Record what ran in `output/model.md`.
