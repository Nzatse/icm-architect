# App feature - the pipeline

One feature from request to reviewed change: brief it, plan it, build it, review it.

| Stage | Job |
|---|---|
| `01_brief` | turn a request into a brief |
| `02_plan` | decide how to build it |
| `03_build` | write the change and tests |
| `04_review` | review before it is merged |

Factory (stable, every run): `_shared/`
Product (new each run): each stage's `output/`

One run is one feature. The code lives in its own repository, named in `_shared/project.md`; these stages hold the decisions and the evidence, never a copy of the code.

Status is whatever exists: `python -I _tools/status.py` reads it.
