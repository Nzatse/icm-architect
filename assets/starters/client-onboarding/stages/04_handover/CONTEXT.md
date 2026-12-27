# 04_handover - give the team its start

One job: tell the delivery team what they need on day one.

## Inputs
- Working (this run): `../01_intake/output/intake.md`
- Working (this run): `../02_scope/output/scope.md`
- Working (this run): `../02_scope/output/decisions.md`
- Reference (every run): `../../_shared/service.md`

Do NOT load: the welcome pack, or `../01_intake/output/internal.md`. The scope is the source of truth.

## Model
Tier: `light` - it rearranges approved facts, and the team lead can check it quickly. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Write one page: the client, the goal, the scope, the dates, the contacts.
3. List the first three tasks, each a concrete action with a date. Propose an owner only if a file names one; otherwise write `to assign`.
4. List what is still open and who is chasing it.

## Outputs
- `handover.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The team lead confirms they could start from this page alone. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
