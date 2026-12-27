# 02_scope - agree what will be done

One job: turn the facts into a clear scope.

## Inputs
- Working (this run): `../01_intake/output/intake.md`
- Reference (every run): `../../_shared/service.md`

Do NOT load: the raw files in `01_intake/input/`. If a fact is missing, send it back to 01.

## Model
Tier: `deep` - a wrong promise costs money and trust. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. State the client's goal and how success will be judged.
3. List what is included, what is not, and what costs extra.
4. List the milestones, and what we need from the client for each.
5. Flag anything service.md says needs approval. Do not decide it.

## Outputs
- `scope.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The person who approves scope and price reads every line. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
