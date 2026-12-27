#!/usr/bin/env python3
"""List the model tier each stage names. Exit 1 if a stage has none or an unknown one.

Copy to _tools/ in a workspace and run from anywhere:
    python -I _tools/models.py [ROOT]
ROOT defaults to the folder that holds _tools/. Standard library only.

A stage is a folder named NN_name or NN-name with a CONTEXT.md. Its tier is the line
    Tier: `light`
under a "## Model" heading. Tiers: script, light, standard, deep. If the stage's
output/model.md says  Model used: NAME , that is shown too. Reads only; changes nothing.
"""
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

TIERS = ("script", "light", "standard", "deep")
SKIP = {"node_modules", "_archive", "_runs", "_templates", "raw", "input", "output"}
STAGE = re.compile(r"^\d+[_-]")
TIER = re.compile(r"^\s*(?:[-*]\s+)?Tier:\s*`?([^\s`]+)`?", re.I)


def tier_of(text):
    inside = False
    for line in text.splitlines():
        if re.match(r"^#{1,6}\s", line):
            inside = line.lstrip("#").strip().lower() == "model"
        elif inside:
            m = TIER.match(line)
            if m:
                return m.group(1).lower()
    return ""


def model_used(stage):
    f = stage / "output" / "model.md"
    if not f.is_file():
        return ""
    used = re.findall(r"^\s*(?:[-*]\s+)?Model used:\s*(.+?)\s*$", f.read_text(encoding="utf-8-sig", errors="replace"), re.M | re.I)
    return ", then ".join(used)


def holds_stages(folder):
    """True for a numbered pipeline (its stages are inside it), which is not a stage itself."""
    return (folder / "stages").is_dir() or any(STAGE.match(f.parent.name) for f in folder.glob("*/CONTEXT.md"))


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        sys.exit(f"no such folder: {root}")
    counts, bad, total = dict.fromkeys(TIERS, 0), 0, 0
    for f in sorted(root.rglob("CONTEXT.md")):
        parts = f.relative_to(root).parts[:-1]
        if not parts or not STAGE.match(parts[-1]) or any(p.startswith(".") or p in SKIP for p in parts):
            continue
        if holds_stages(f.parent):
            continue
        total += 1
        tier = tier_of(f.read_text(encoding="utf-8-sig", errors="replace"))
        if tier in counts:
            counts[tier] += 1
            note = tier
        else:
            bad += 1
            note = f"UNKNOWN TIER '{tier}'" if tier else "NO TIER"
        used = model_used(f.parent)
        print(f"{'/'.join(parts)}: {note}" + (f" (ran on {used})" if used else ""))
    print(f"{total} stages: " + ", ".join(f"{n} {t}" for t, n in counts.items()) + f", {bad} to fix")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
