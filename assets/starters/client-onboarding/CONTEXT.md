# Client onboarding - the pipeline

One client from signed to started: take in the facts, agree the scope, prepare the welcome pack, hand over.

| Stage | Job |
|---|---|
| `01_intake` | collect the client's facts |
| `02_scope` | agree what will be done |
| `03_welcome-pack` | prepare what the client receives |
| `04_handover` | give the team its start |

Factory (stable, every run): `_shared/`
Product (new each run): each stage's `output/`

One run is one client. This workspace will hold client details: keep it private, and run `python -I _tools/privacy.py PATH --details` before any file leaves it. No stage sends anything; a person does.

Status is whatever exists: `python -I _tools/status.py` reads it.
