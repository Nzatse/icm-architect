# 02_scope - agree what will be done

One job: turn the facts into a clear scope.

## Inputs
- Working (this run): `../01_intake/output/intake.md`
- Working (this run): `../01_intake/output/internal.md`
- Reference (every run): `../../_shared/service.md`

Do NOT load: the raw files in `01_intake/input/`. If a fact is missing, send it back to 01.

## Model
Tier: `deep` - a wrong promise costs money and trust. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. State the client's goal and how success will be judged.
3. List what is included, what is not, and what costs extra. If something included is an extra in service.md, record in `decisions.md` why it is covered by the price.
4. List the milestones, what we need from the client for each, and what happens if it is late. Check that the dates work together: invoices with their payment terms, and the yes to go live before the launch day.
5. Keep `scope.md` fit for the client to read: every line of it. Put everything else in `decisions.md`.
6. In `decisions.md`, list what service.md says needs approval. Do not decide it; record the approver's answers there. Once a date or price is approved, say `approved` beside it in `scope.md`, without the reasons.

## Outputs
- `scope.md` -> `output/`: safe for the client to read
- `decisions.md` -> `output/`: internal approvals, refusals and their reasons
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The person who approves scope and price reads every line. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put a condition the client must know in `scope.md` and everything else they decide in `decisions.md`, because later stages do not read `check.md`.
