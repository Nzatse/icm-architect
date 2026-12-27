#!/usr/bin/env python3
"""Show where each pipeline stands and what comes next. Exit 1 if a check failed or a gate was skipped.

Copy to _tools/ in a workspace and run from anywhere:
    python -I _tools/status.py [ROOT]
ROOT defaults to the folder that holds _tools/. Standard library only. Reads only; changes nothing.

A stage is a folder named NN_name or NN-name with a CONTEXT.md. Its state comes from its output/:
  waiting   no artifact yet (check.md, model.md and dotfiles are not artifacts)
  done      an artifact, and check.md says pass
  done?     an artifact and no check.md: fine if a person checks this stage, so confirm they did
  FAILED    check.md's first line is anything but  pass  or  pass: <note>
A gate was skipped when a stage has an artifact although an earlier stage is waiting or FAILED.
"""
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SKIP = {"node_modules", "_archive", "_runs", "_templates", "raw", "input", "output"}
STAGE = re.compile(r"^(\d+)[_-]")
NOT_ARTIFACTS = {"check.md", "model.md"}


def read(path):
    return path.read_text(encoding="utf-8-sig", errors="replace")


def holds_stages(folder):
    """True for a numbered pipeline (its stages are inside it), which is not a stage itself."""
    return (folder / "stages").is_dir() or any(STAGE.match(f.parent.name) for f in folder.glob("*/CONTEXT.md"))


def find_pipelines(root):
    """{folder that holds the stages: [stage folders in order]}"""
    found = {}
    for f in root.rglob("CONTEXT.md"):
        stage = f.parent
        parts = stage.relative_to(root).parts
        if not parts or not STAGE.match(stage.name) or any(p.startswith(".") or p in SKIP for p in parts):
            continue
        if holds_stages(stage):
            continue
        found.setdefault(stage.parent, []).append(stage)
    return {k: sorted(found[k], key=lambda s: (int(STAGE.match(s.name).group(1)), s.name)) for k in sorted(found)}


def artifacts(stage):
    out = stage / "output"
    if not out.is_dir():
        return []
    return sorted(f for f in out.rglob("*") if f.is_file()
                  and not any(p.startswith(".") for p in f.relative_to(out).parts)
                  and not (f.parent == out and f.name.lower() in NOT_ARTIFACTS))


def state_of(stage):
    """Return (state, detail)."""
    check = stage / "output" / "check.md"
    if check.is_file():
        first = next((x.strip() for x in read(check).splitlines() if x.strip()), "")
        if not re.match(r"^pass(\s*$|\s*[:.,;]|\s+[-–—(])", first, re.I):
            return "FAILED", re.sub(r"^fail(ed)?\b:?\s*", "", first, flags=re.I) or "no reason given in check.md"
        return ("done", "") if artifacts(stage) else ("waiting", "check.md says pass, but there is no artifact")
    return ("done?", "no check.md: confirm a person checked it") if artifacts(stage) else ("waiting", "")


def models_used(stage):
    f = stage / "output" / "model.md"
    return re.findall(r"^\s*(?:[-*]\s+)?Model used:\s*(.+?)\s*$", read(f), re.M | re.I) if f.is_file() else []


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        sys.exit(f"no such folder: {root}")
    pipelines, problems = find_pipelines(root), 0
    if not pipelines:
        print("no stages found")
    for home, stages in pipelines.items():
        print(f"{home.relative_to(root).as_posix()}/")
        blocker = None  # the first stage that has not passed
        for stage in stages:
            state, detail = state_of(stage)
            line = f"  {stage.name}: {state}" + (f" - {detail}" if detail else "")
            if models_used(stage):
                line += f" [{', then '.join(models_used(stage))}]"
            if state == "FAILED":
                problems += 1
            if blocker and artifacts(stage):
                problems += 1
                line += f"  << GATE SKIPPED: {blocker[0].name} is {blocker[1]}"
            print(line)
            if state in ("waiting", "FAILED") and not blocker:
                blocker = (stage, state)
        if not blocker:
            print("  next: every stage has output; save the run with runs.py")
        else:
            print(f"  next: fix what failed {blocker[0].name}'s check, in the stage that caused it, then rerun from there"
                  if blocker[1] == "FAILED" else f"  next: run {blocker[0].name}")
    print(f"{sum(map(len, pipelines.values()))} stages, {problems} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
