# 03_welcome-pack - prepare what the client receives

One job: write the welcome message and first-weeks plan.

## Inputs
- Working (this run): `../02_scope/output/scope.md`
- Reference (every run): `../../_shared/voice.md`
- Reference (every run): `../../_shared/service.md`

Do NOT load: any file from 01_intake, `../02_scope/output/decisions.md`, any `check.md`, or `_meta/`. They hold internal remarks that must not reach the client.

## Model
Tier: `standard` - the scope sets the content and voice.md the tone. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Write the welcome message: what happens next, who does it, by when.
3. Write the first-weeks plan from the scope's milestones.
4. List what the client needs to send or grant us, with how to do it safely.
5. Promise nothing that is not in the scope. Mark a gap as `[needed: ...]`; do not fill it.
6. Run `python -I _tools/privacy.py stages/03_welcome-pack/output --details`. The client's own name is expected; report any other hit.

## Outputs
- `welcome-pack.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The account owner reads it as the client would, fills every `[needed: ...]`, then sends it themselves. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
