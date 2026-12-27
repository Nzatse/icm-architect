#!/usr/bin/env python3
"""Estimate how much each stage loads. Exit 1 if any stage is over the limit.

Copy to _tools/ in a workspace and run from anywhere:
    python -I _tools/budget.py [ROOT] [--limit TOKENS]
ROOT defaults to the folder that holds _tools/; the limit defaults to 8000. Standard library only.
Reads only; changes nothing.

A stage's load is the nearest AGENTS.md above it, its CONTEXT.md, and every backticked path in a
list item under its Inputs heading (relative to the stage or to ROOT; a folder counts every text
file in it). Tokens are estimated as bytes / 4, so treat a result near the limit as over it.
Inputs that do not exist yet, and files that are not text, are named but not counted.
"""
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SKIP = {"node_modules", "_archive", "_runs", "_templates", "raw", "input", "output"}
STAGE = re.compile(r"^\d+[_-]")
TICK = re.compile(r"`([^`\n]+)`")


def looks_like_path(s):
    if any(c in s for c in "{}<>*?|") or re.match(r"^[a-z]+:", s):
        return False
    return "/" in s or bool(re.search(r"\.\w{1,5}$", s))


def input_paths(text):
    inside, fence = False, False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        elif fence:
            continue
        elif re.match(r"^#{1,6}\s", line):
            inside = line.strip("# \t").lower() == "inputs"
        elif inside and re.match(r"\s*[-*]\s", line):
            yield from (p for p in TICK.findall(line) if looks_like_path(p))


def tokens(path):
    """Estimated tokens, or None if the file is not text."""
    data = path.read_bytes()
    return None if b"\0" in data[:8192] or data[:5] == b"%PDF-" else (len(data) + 3) // 4


def holds_stages(folder):
    """True for a numbered pipeline (its stages are inside it), which is not a stage itself."""
    return (folder / "stages").is_dir() or any(STAGE.match(f.parent.name) for f in folder.glob("*/CONTEXT.md"))


def main():
    args, limit = sys.argv[1:], 8000
    if "--limit" in args:
        i = args.index("--limit")
        try:
            limit = int(args[i + 1])
        except (IndexError, ValueError):
            sys.exit("--limit needs a number")
        del args[i:i + 2]
    root = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        sys.exit(f"no such folder: {root}")

    total = over = 0
    for contract in sorted(root.rglob("CONTEXT.md")):
        stage = contract.parent
        parts = stage.relative_to(root).parts
        if not parts or not STAGE.match(stage.name) or any(p.startswith(".") or p in SKIP for p in parts):
            continue
        if holds_stages(stage):
            continue
        total += 1
        files, missing = [contract], []
        for up in stage.parents:
            if (up / "AGENTS.md").is_file():
                files.append(up / "AGENTS.md")
                break
            if up == root:
                break
        for p in input_paths(contract.read_text(encoding="utf-8-sig", errors="replace")):
            hit = next((h for h in ((stage / p).resolve(), (root / p).resolve()) if h.exists()), None)
            if hit is None:
                missing.append(p)
            elif hit.is_dir():
                files += sorted(f for f in hit.rglob("*") if f.is_file() and not f.name.startswith("."))
            else:
                files.append(hit)
        sizes, not_text = {}, []
        for f in dict.fromkeys(f.resolve() for f in files):
            n = tokens(f)
            if n is None:
                not_text.append(f.name)
            else:
                sizes[f] = n
        load = sum(sizes.values())
        print(f"{'/'.join(parts)}: ~{load} tokens" + (f"  OVER {limit}" if load > limit else ""))
        if load > limit:
            over += 1
            for f, n in sorted(sizes.items(), key=lambda x: -x[1])[:3]:
                name = f.relative_to(root).as_posix() if root in f.parents else str(f)
                print(f"    ~{n}  {name}")
        if missing:
            print(f"    not counted, missing or not made yet: {', '.join(missing)}")
        if not_text:
            print(f"    not counted, not text: {', '.join(not_text)}")
    print(f"{total} stages, {over} over {limit} tokens")
    sys.exit(1 if over else 0)


if __name__ == "__main__":
    main()
