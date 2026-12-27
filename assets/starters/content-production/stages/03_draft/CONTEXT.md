# 03_draft - write it in our voice

One job: write the full piece from the approved outline.

## Inputs
- Working (this run): `../02_outline/output/outline.md`
- Working (this run): `../01_research/output/research.md`
- Reference (every run): `../../_shared/voice.md`
- Reference (every run): `../../_shared/audience.md`

Do NOT load: channels.md. Write the piece first and fit it later.

## Model
Tier: `standard` - the outline sets the content, voice.md the tone, and a person reads it. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Follow the approved outline and angle.
3. Use only facts from the research. Mark a gap as `[needed: ...]`; do not fill it.
4. Read it against voice.md and fix what does not match.

## Outputs
- `draft.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The editor reads it aloud and edits it in place. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
