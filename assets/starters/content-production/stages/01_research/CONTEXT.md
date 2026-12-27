# 01_research - gather facts with sources

One job: collect what is true and useful about the topic.

## Inputs
- Working (this run): `input/topic.md` (the idea, the goal, and any sources to start from)
- Reference (every run): `../../_shared/audience.md`

Do NOT load: past pieces. Start from the topic, not from what we said before.

## Model
Tier: `standard` - it needs reading and selection, and every fact can be checked at its source. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Find what this audience needs to know, and what they get wrong.
3. Record each fact with its source, its date, and how sure we are.
4. Mark anything with one weak source as `not confirmed`.
5. Keep any copied words in quotation marks, with the source.

## Outputs
- `research.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The editor opens the source behind every fact the piece will rest on. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
