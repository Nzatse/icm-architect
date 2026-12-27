# {Workspace name}

{One sentence: what this workspace is and what leaves it.}

## Where things live

| Folder | What it holds |
|---|---|
| `stages/` | the pipeline, in execution order |
| `_shared/` | factory: rules and reference that never change per run; `models.md` says which model runs each tier |
| `_templates/` | blank starters: new work is a copy, not a blank page |
| `_tools/` | scripts the stages call; `links.py` checks every link and input path |
| `_meta/` | `lessons.md` (corrections, made by the first one) and `keep-out.txt` (names that must never leave; never share it) |
| `_runs/` | finished runs, dated (made by the first save); never edited, never loaded as inputs |
| `setup/` | one-time factory configuration |

## Route by what just happened

| If | Go to | Then stop at |
|---|---|---|
| starting a new run | [01_{name}](stages/01_{name}/CONTEXT.md) | the stage's check |
| {previous stage} passed its check | next numbered stage | the stage's check |
| a check failed | the stage that caused it, not always the one that found it | rerun every stage after it |
| the owner corrects an output | run `python -I _tools/lessons.py add STAGE TOPIC "what was wrong and what was wanted"` | propose a rule if it says to |
| a file is about to be shared | run `python -I _tools/privacy.py PATH --details` | the owner's yes |
| asked for status | run `python -I _tools/status.py` (or scan `stages/*/output/` and any `check.md`) | report what exists |
| the last stage passed its check | run `python -I _tools/runs.py RUN-NAME --clear` once the owner agrees | the run is in `_runs/` |
| setting up for a new user | [questionnaire](setup/questionnaire.md) | answers written to `_shared/` |

## The one rule

Nothing moves to the next stage until the last one's check passes.

Open only the files a stage's contract names: other stages' files may hold things that must not reach its output.

Before running a stage, read the tier under `## Model` in its contract and run it on that tier's model (`_shared/models.md`), in a subagent if your tool allows it.
