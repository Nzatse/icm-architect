# 01_brief - turn a request into a brief

One job: write down what is wanted, for whom, and how anyone will know it works.

## Inputs
- Working (this run): `input/request.md` (the request, as it was made)
- Reference (every run): `../../_shared/project.md`

Do NOT load: the repository's code. This stage is about the need, not the solution.

## Model
Tier: `standard` - the request is given and a person checks the brief. Models per tier: `_shared/models.md` at the workspace root.

## Process
1. If an input is missing or empty, stop and say which.
2. Write the problem and who has it, in two or three sentences.
3. List the acceptance checks: each one something a person can see pass or fail.
4. List what is out of scope.
5. List open questions. Do not answer them by guessing. Once answered, add an `## Answers` section to the brief.

## Outputs
- `brief.md` -> `output/`
- `model.md` -> `output/`, first line `Model used: <exact model name>`

## Check
The person who asked reads it and answers the open questions. A person checks this, so stop and ask them. Record their verdict in `check.md` beside the output, first line `pass` or `fail: <why>`, naming who checked; never write a pass they did not give. Put their answers and any condition they set into the output itself, because later stages read that and not `check.md`.
