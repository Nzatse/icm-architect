# 01_intake - collect the client's facts

One job: fill in the checklist from what the client has already told us.

## Inputs
- Working (this run): `input/` (the notes, emails and signed agreement)
- Reference (every run): `../../_shared/checklist.md`

Do NOT load: other clients' runs.

## Model
Tier: `light` - it copies facts into a fixed list, and a person can compare them with the source. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Run `python -I _tools/privacy.py stages/01_intake/input --details`. If it or your own reading finds a password, key, card or bank number, do not copy it anywhere: stop, name the file and line, and ask the account owner to replace it with `[removed]` and have the client change it. Names, emails and phone numbers are expected here and do not stop the stage.
3. Fill in every checklist line, naming the file each fact came from.
4. Write `missing` where there is no answer. Never infer one.
5. Where two sources disagree, show both.
6. Put private remarks about the client, and any offer nobody has approved, in `internal.md` and nowhere else.
7. End `intake.md` with the missing items as questions for the client. Ask only what the client can answer.

## Outputs
- `intake.md` -> `output/`
- `internal.md` -> `output/`: remarks, unapproved offers and questions for our own side
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The account owner compares it with the sources and gets the missing answers. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
