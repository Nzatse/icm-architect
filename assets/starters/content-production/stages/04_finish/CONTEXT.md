# 04_finish - fit it to each channel

One job: make one ready-to-publish version per channel.

## Inputs
- Working (this run): `../03_draft/output/draft.md`
- Reference (every run): `../../_shared/channels.md`
- Reference (every run): `../../_shared/voice.md`

Do NOT load: the research. New claims do not enter here.

## Model
Tier: `light` - it reshapes approved text to fixed limits. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Make one section per channel, inside its length and format.
3. Add what each channel must include.
4. List each version's actual length beside its limit. Count with a command, not by eye.

## Outputs
- `final.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The editor checks each version against its limits, then publishes it themselves. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
