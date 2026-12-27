#!/usr/bin/env python3
"""Save a finished run so the next one cannot overwrite it.

Copy to _tools/ beside status.py and run from anywhere:
    python -I _tools/runs.py NAME [--root ROOT] [--pipeline FOLDER] [--clear] [--partial]

Copies every stage's output/ to _runs/YYYY-MM-DD_NAME/<stage>/ in the pipeline's folder, and its
input/ (what the run started from), if it has one, to <stage>/_input/. Checks each copy against its original, and writes a CONTEXT.md with each stage's state and model.
  --clear     after every copy is verified, empty the output/ and input/ folders for the next run
  --partial   save a run although a stage is waiting, failed or skipped a gate
  --pipeline  which pipeline, when ROOT holds several (its folder, relative to ROOT)
An existing run is never overwritten. List runs with: python -I _tools/index.py _runs
Standard library only.
"""
import argparse
import datetime
import hashlib
import importlib.util
import re
import shutil
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
sys.dont_write_bytecode = True

PARTS = {"output": ".", "input": "_input"}  # stage folder: where it goes inside the saved stage


def load_status():
    path = Path(__file__).resolve().parent / "status.py"
    if not path.is_file():
        sys.exit("runs.py needs status.py beside it")
    spec = importlib.util.spec_from_file_location("icm_status", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def home_of(stages_dir):
    return stages_dir.parent if stages_dir.name == "stages" else stages_dir


def main():
    ap = argparse.ArgumentParser(description="Save a finished run to _runs/.")
    ap.add_argument("name")
    ap.add_argument("--root")
    ap.add_argument("--pipeline")
    ap.add_argument("--clear", action="store_true")
    ap.add_argument("--partial", action="store_true")
    a = ap.parse_args()
    slug = re.sub(r"[^\w]+", "-", a.name.lower()).strip("-_")
    if not slug:
        sys.exit("the run needs a name with letters or numbers")
    root = Path(a.root).resolve() if a.root else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        sys.exit(f"no such folder: {root}")

    status = load_status()
    pipelines = {home_of(d): stages for d, stages in status.find_pipelines(root).items()}
    if a.pipeline:
        home = (root / a.pipeline).resolve()
        if home not in pipelines:
            sys.exit(f"no pipeline at {a.pipeline}")
    elif len(pipelines) == 1:
        home = next(iter(pipelines))
    else:
        names = ", ".join(h.relative_to(root).as_posix() for h in pipelines) or "none found"
        sys.exit(f"choose one with --pipeline: {names}")
    stages = pipelines[home]

    states = {s: status.state_of(s) for s in stages}
    unfinished = [f"{s.name} is {st}" for s, (st, _) in states.items() if st in ("waiting", "FAILED")]
    if unfinished and not a.partial:
        sys.exit("not saved: " + "; ".join(unfinished) + ". Finish it, or add --partial to save it as it is.")
    linked = [d for s in stages for part in PARTS for d in (s / part).rglob("*") if d.is_symlink() and d.is_dir()]
    if linked:
        sys.exit(f"not saved: {linked[0].relative_to(root).as_posix()} is a link to a folder; replace it with the files themselves")
    files = [(s, part, f) for s in stages for part in PARTS if (s / part).is_dir()
             for f in sorted((s / part).rglob("*")) if f.is_file() and not f.name.startswith(".")]
    if not any(part == "output" for _, part, _ in files):
        sys.exit("not saved: there is no output")

    date = datetime.date.today().isoformat()
    run = home / "_runs" / f"{date}_{slug}"
    if run.exists():
        sys.exit(f"not saved: {run.relative_to(root).as_posix()} already exists; choose another name")
    run.mkdir(parents=True)
    pairs = []
    for stage, part, f in files:
        target = run / stage.name / PARTS[part] / f.relative_to(stage / part)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, target)
        pairs.append((f, target))
    bad = [f for f, t in pairs if digest(f) != digest(t)]
    if bad:
        sys.exit(f"copy does not match its original, nothing cleared: {bad[0]}")

    lines = ["---", "type: run", f"status: {'partial' if unfinished else 'complete'}",
             f"description: Saved {date}, {len(stages)} stages, {len(pairs)} files", "---", "",
             f"# {a.name.strip()}", "", "| Stage | State | Model used |", "|---|---|---|"]
    for s in stages:
        state, detail = states[s]
        cell = (state + (f": {detail}" if detail else "")).replace("|", "/")
        lines.append(f"| {s.name} | {cell} | {', then '.join(status.models_used(s)).replace('|', '/') or 'not recorded'} |")
    (run / "CONTEXT.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"saved {len(pairs)} files to {run.relative_to(root).as_posix()}/")

    if a.clear:
        for f, _ in pairs:
            f.unlink()
        for folder in (s / part for s in stages for part in PARTS):
            for d in sorted((d for d in folder.rglob("*") if d.is_dir()), reverse=True):
                if not any(d.iterdir()):
                    d.rmdir()
        print(f"cleared {len(pairs)} files from output/ and input/; the copies are verified")


if __name__ == "__main__":
    main()
