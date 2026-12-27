# 03_build - write the change and its tests

One job: carry out the plan on a new branch, with tests.

## Inputs
- Working (this run): `../01_brief/output/brief.md`
- Working (this run): `../02_plan/output/plan.md`
- Working (only on a rerun): `../04_review/output/review.md`
- Reference (every run): `../../_shared/project.md`
- Reference (every run): `../../_shared/definition-of-done.md`

Do NOT load: earlier runs, or files the plan does not name unless a step needs them.

## Model
Tier: `standard` - the plan has settled the hard decisions and the tests catch mistakes. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which. The review exists only on a rerun, so a first run goes ahead without it.
2. Work on a new branch named for the feature, from the main branch, and commit to it locally. Do not push or merge. On a rerun, stay on that branch and fix what the review lists.
3. Follow the plan step by step, with the test or manual step it names for each acceptance check.
4. If the approach turns out to be wrong, stop and say why; do not redesign it here. A small guard the plan missed is fine: list it in `build.md` under `Beyond the plan`.
5. Run the tests and the linter named in project.md.

## Outputs
- `build.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The tests and the linter pass, run for real. `build.md` lists the branch, the files changed, the commands run and their actual results, and every manual step as done or `NOT done`. A manual step not done does not fail this check, but the review must see it. Write `check.md` beside it, first line `pass` or `fail: <why>`.
