# Model tiers - run each step on the cheapest model that passes its check

Read this when writing contracts, or when a workspace costs more to run than it should.

## The ladder

Start at the top and stop at the first row that fits.

| Tier | Fits | Examples |
|---|---|---|
| `script` | the rule can be written down exactly; no model needed | counting, renaming, format conversion, link checks |
| `light` | clear instructions, little judgment, and a mistake is easy to see | extracting fields, sorting into known labels, reformatting, finding files, short factual summaries |
| `standard` | ordinary skilled work inside known constraints | drafting from an outline, routine code changes with tests, summarizing several sources |
| `deep` | open-ended, ambiguous, or expensive to get wrong | strategy, architecture, hard debugging, final synthesis, legal, financial or security judgment |

Two questions settle most cases: *could the stage's check catch a wrong answer?* and *what does a wrong answer cost if it gets through?* If the check is weak or the cost is high, go up a tier.

## Where it is written

- Each stage names a **tier**, never a model, under `## Model` in its `CONTEXT.md`: `` Tier: `light` - fixed fields, checked by script ``.
- `_shared/models.md` (from `assets/templates/models.md`) is the one home for which model each tier means. When models change, edit that file only.
- `python -I _tools/models.py` lists every stage's tier and fails on a missing or unknown one.

A file cannot switch a model. The agent running the workspace reads the tier and acts on it: it runs the stage in a subagent on that model if its tool supports that, or asks the person to switch. If neither is possible, it runs on the current model and says so.

## Record what ran

When a stage finishes, write `model.md` beside its output. First line: `Model used: <exact model name>`, or `script`, or `unknown`; never a guess. For each rerun add another `Model used:` line, then why it moved up on the line below. Say the same in the reply to the person. `models.py` shows it next to the planned tier, so a run can be audited from the files.

## Rules

1. **Escalate on failure, once per tier.** If a stage fails its check because of the quality of the work, rerun it one tier up with the failed output and the reason. A missing input or bad instruction is not a model problem: fix that instead.
2. **Never drop a tier to save money on a stage whose check is weak.** Strengthen the check first.
3. **Handing off has a cost.** A subagent loads its own context. For a job of one or two short steps, do it in place.
4. **Split mixed stages.** If one stage gathers (light) and then judges (deep), make it two.
5. **Let tiers settle.** When a stage passes unedited several runs in a row, try it one tier down and compare.
