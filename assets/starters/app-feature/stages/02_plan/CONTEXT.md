# 02_plan - decide how to build it

One job: choose the approach and the order of work.

## Inputs
- Working (this run): `../01_brief/output/brief.md`
- Reference (every run): `../../_shared/project.md`
- Reference (every run): `../../_shared/definition-of-done.md`

Do NOT load: the whole repository. Open only the files the feature touches, and name them.

## Model
Tier: `deep` - a wrong approach is cheap to fix here and expensive later. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Find the files the feature touches; cite each as `path:line`. For any data it reads, list every form the app already accepts, not only the usual one.
3. Choose the simplest approach that meets every acceptance check. Name one alternative and why not.
4. List the steps in order, each small enough to test alone, and name the test for each acceptance check. Where no test can show it, name the manual step and who does it.
5. List the risks: data changes, security, what else could break, and how to undo it.

## Outputs
- `plan.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The plan's approver reads the approach and the risks. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
