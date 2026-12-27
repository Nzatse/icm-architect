#!/usr/bin/env python3
"""Record corrections, and show which ones repeat often enough to become a rule.

Copy to _tools/ in a workspace and run from anywhere:
    python -I _tools/lessons.py                                 list topics; propose rules
    python -I _tools/lessons.py add STAGE TOPIC "what was wrong and what was wanted"
    python -I _tools/lessons.py settle TOPIC                    after the owner decides on a rule
Add --root ROOT to use another workspace. Standard library only.

Corrections are lines in _meta/lessons.md. A topic is a short label (tone, length, missing-source);
reuse one that exists. A topic with 3 open corrections is proposed as a rule. This script never
writes the rule: the owner approves the wording, it goes in _shared/, and settle closes the topic.
"""
import datetime
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

REPEATS = 3
HEAD = ("# Lessons - corrections, one line each\n\nWritten by `_tools/lessons.py`. No stage loads this file: "
        "a lesson that repeats becomes a rule in `_shared/`, once the owner approves it.\n\n")
LINE = re.compile(r"^- \[([ x])\] (\d{4}-\d\d-\d\d) \| ([^|]*) \| ([^|]*) \| (.*)$")


def slug(s):
    return re.sub(r"[^\w]+", "-", s.lower()).strip("-_")


def main():
    args = sys.argv[1:]
    root = Path(__file__).resolve().parent.parent
    if "--root" in args:
        i = args.index("--root")
        if i + 1 >= len(args):
            sys.exit("--root needs a folder")
        root = Path(args[i + 1]).resolve()
        del args[i:i + 2]
    if not root.is_dir():
        sys.exit(f"no such folder: {root}")
    path = root / "_meta" / "lessons.md"
    text = path.read_text(encoding="utf-8-sig") if path.is_file() else HEAD

    if args[:1] == ["add"]:
        if len(args) != 4:
            sys.exit('use: lessons.py add STAGE TOPIC "what was wrong and what was wanted"')
        stage, topic, note = args[1].replace("|", "/").strip(), slug(args[2]), " ".join(args[3].replace("|", "/").split())
        if not (stage and topic and note):
            sys.exit("the stage, topic and note cannot be empty")
        line = f"- [ ] {datetime.date.today().isoformat()} | {stage} | {topic} | {note}\n"
        path.parent.mkdir(exist_ok=True)
        text = text if text.endswith("\n") else text + "\n"
        path.write_text(text + line, encoding="utf-8", newline="\n")
        text += line
        print(f"recorded under {topic}")
    elif args[:1] == ["settle"]:
        if len(args) != 2:
            sys.exit("use: lessons.py settle TOPIC")
        topic, n, out = slug(args[1]), 0, []
        for line in text.splitlines():
            m = LINE.match(line)
            if m and m.group(1) == " " and m.group(4) == topic:
                line, n = line.replace("- [ ]", "- [x]", 1), n + 1
            out.append(line)
        if not n:
            sys.exit(f"no open corrections under {topic}")
        path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
        print(f"settled {n} under {topic}")
        return
    elif args:
        sys.exit(__doc__)

    topics = {}
    for line in text.splitlines():
        m = LINE.match(line)
        if m and m.group(1) == " ":
            topics.setdefault(m.group(4), []).append((m.group(3), m.group(5)))
    for topic, notes in sorted(topics.items(), key=lambda t: (-len(t[1]), t[0])):
        ready = len(notes) >= REPEATS
        print(f"{topic}: {len(notes)} open" + ("  << PROPOSE A RULE to the owner" if ready else ""))
        if ready:
            for stage, note in notes:
                print(f"    {stage}: {note}")
    if not topics:
        print("no open corrections")


if __name__ == "__main__":
    main()
