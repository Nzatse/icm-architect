#!/usr/bin/env python3
"""Look for blocked phrases and personal details before a workspace, or part of it, is shared.

Copy to _tools/ in a workspace and run from anywhere:
    python -I _tools/privacy.py [PATH] [--details] [--all] [--allow N,N]
PATH is a file or folder to share; it defaults to the folder that holds _tools/. Exit 1 on any hit.
Standard library only. Reads only; changes nothing.

Phrases come from _meta/keep-out.txt in the workspace that holds PATH: one per line, whole words,
any case. File and folder names are checked too. Reads text files of any type, and Word, Excel and
PowerPoint files. Files it cannot read (PDFs, images, archives) are listed: check those by eye.
  --details   also look for email addresses, phone-like numbers, and what look like keys or passwords
  --allow     skip these lines of keep-out.txt, such as a client's own name in a letter to that client
  --all       include raw/ folders, which are skipped by default because names are allowed there
_meta/, _tools/, .git/ and node_modules/ are always skipped: never share _meta/keep-out.txt.
A hit names the line in keep-out.txt, not the phrase. This cannot catch synonyms, misspellings, or a
person who is recognizable from context.
"""
import html
import re
import sys
import zipfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SKIP = {"_meta", "_tools", ".git", "node_modules"}
OFFICE = {".docx", ".dotx", ".xlsx", ".xlsm", ".pptx", ".potx"}
DETAILS = [
    ("an email address", re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")),
    ("a phone-like number", re.compile(r"(?<![\w.:/-])(?:\+\d[\d ().-]{7,16}\d|\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4})(?![\w-])")),
    ("what looks like a key or password", re.compile(
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:sk|pk|rk)[-_][\w-]{16,}|\bgh[pousr]_\w{20,}|\bAKIA[0-9A-Z]{16}\b|"
        r"\b(?:password|passwd|secret|api[_-]?key|token)\b[\"']?\s*[:=]\s*[\"']?[^\s\"'{}<>]{8,}|"
        r"\b(?:password|passwd|passcode|pwd)\b[^\n:=]{0,40}?(?:\bis\b|[:=])\s*[\"']?(?=\S*[\d!#$%&*@^])[^\s\"'{}<>]{5,}", re.I)),
]


def workspace_of(path):
    for folder in [path, *path.parents]:
        if (folder / "_meta" / "keep-out.txt").is_file():
            return folder
    return None


def load_phrases(root):
    if root is None:
        return []
    lines = (root / "_meta" / "keep-out.txt").read_text(encoding="utf-8-sig").splitlines()
    return [(i, re.compile(r"(?<!\w)" + r"\s+".join(map(re.escape, p.split())) + r"(?!\w)", re.I))
            for i, p in enumerate((x.strip() for x in lines), 1)
            if p and not p.startswith("#") and not (p.startswith("{") and p.endswith("}"))]


def text_of(path):
    """The file's text, or None if it cannot be read as text."""
    if path.suffix.lower() in OFFICE:
        try:
            with zipfile.ZipFile(path) as z:
                parts = [z.read(n).decode("utf-8", "replace") for n in z.namelist() if n.endswith((".xml", ".rels"))]
        except (zipfile.BadZipFile, RuntimeError, NotImplementedError):
            return None
        joined = re.sub(r"</(?:w:p|a:p|si|c|row|Relationship)>|<w:(?:br|tab)[^>]*/>", "\n", "\n".join(parts))
        targets = "\n".join(re.findall(r'Target="([^"]*)"', joined))
        return html.unescape(re.sub(r"<[^>]+>", "", joined) + "\n" + targets)
    data = path.read_bytes()
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16", "replace")
    if data[:5] == b"%PDF-" or b"\0" in data[:8192]:
        return None
    return data.decode("utf-8-sig", "replace")


def main():
    argv, allowed = sys.argv[1:], set()
    if "--allow" in argv:
        i = argv.index("--allow")
        if i + 1 >= len(argv) or not re.fullmatch(r"\d+(,\d+)*", argv[i + 1]):
            sys.exit("--allow needs line numbers from keep-out.txt, such as 7,8")
        allowed = {int(n) for n in argv[i + 1].split(",")}
        del argv[i:i + 2]
    flags = {a for a in argv if a.startswith("--")}
    args = [a for a in argv if not a.startswith("--")]
    if flags - {"--details", "--all"} or len(args) > 1:
        sys.exit(__doc__)
    target = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent
    if not target.exists():
        sys.exit(f"no such file or folder: {target}")
    phrases = load_phrases(workspace_of(target))
    if not phrases:
        print("warning: no phrases found in _meta/keep-out.txt, so no names are being checked")
    if allowed:
        phrases = [(i, p) for i, p in phrases if i not in allowed]
        print(f"allowed: keep-out.txt line {', '.join(map(str, sorted(allowed)))}")
    skip = SKIP if "--all" in flags else SKIP | {"raw"}

    base = target if target.is_dir() else target.parent
    files = [target] if target.is_file() else sorted(
        f for f in target.rglob("*") if f.is_file() and not skip & set(f.relative_to(target).parts[:-1]))
    hits, unread = 0, []
    for f in files:
        rel = f.relative_to(base).as_posix()
        for i, p in phrases:
            if p.search(re.sub(r"[-_./]+", " ", rel)):
                hits += 1
                print(f"{rel}: the file's own path matches keep-out.txt line {i}")
        text = text_of(f)
        if text is None:
            unread.append(rel)
            continue
        found = [(f"keep-out.txt line {i}", p) for i, p in phrases]
        found += DETAILS if "--details" in flags else []
        for label, p in found:
            lines = sorted({text.count("\n", 0, m.start()) + 1 for m in p.finditer(text)})
            if lines:
                hits += len(lines)
                where = "" if f.suffix.lower() in OFFICE else " on line " + ", ".join(map(str, lines[:5])) + (" ..." if len(lines) > 5 else "")
                print(f"{rel}: {label}{where}")
    if unread:
        print(f"{len(unread)} file(s) not readable here, check by eye:")
        for u in unread:
            print("    " + u)
    print(f"{len(files)} files checked for {len(phrases)} phrase(s), {hits} hit(s)")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
