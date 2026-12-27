# 04_review - review before it is merged

One job: find what is wrong with the change before anyone relies on it.

## Inputs
- Working (this run): `../01_brief/output/brief.md`
- Working (this run): `../03_build/output/build.md`
- Working (this run, after reading the diff): `../02_plan/output/plan.md`, for approved exceptions
- Reference (every run): `../../_shared/definition-of-done.md`
- Reference (every run): `../../_shared/project.md`

Do NOT load: the plan before the change itself has been read. Judge what was built.

## Model
Tier: `deep` - this is the last check, and a missed fault reaches users. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Read the branch's full diff against the main branch.
3. Test each acceptance check and each line of the definition of done yourself, on throwaway data; passing tests are not enough. Try unusual data the app already accepts. Mark each met, not met or not confirmed, with the evidence.
4. List problems, worst first: the file and line, what goes wrong, and how to see it.
5. Recommend merge, fix first, or rethink. Do not merge.

## Outputs
- `review.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The merge approver decides, knowing what is not confirmed. On a fail, go back to `03_build`, or to `02_plan` if the plan was the cause, then run every later stage again. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
