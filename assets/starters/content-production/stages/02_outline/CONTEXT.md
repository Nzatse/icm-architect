# 02_outline - choose the angle and order

One job: decide the one idea and the order that carries it.

## Inputs
- Working (this run): `../01_research/output/research.md`
- Reference (every run): `../../_shared/audience.md`

Do NOT load: voice.md. This stage is structure, not wording.

## Model
Tier: `deep` - the angle decides whether the piece is worth making. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Offer three angles, each one sentence, with who it is for and why they would care.
3. Recommend one and say why.
4. Outline it: the opening, the points in order, the ending. Name the fact behind each point.
5. Leave out anything `not confirmed`, or say it is not confirmed.

## Outputs
- `outline.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The editor chooses the angle and edits the order. Correcting it here is much cheaper than after the draft. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
