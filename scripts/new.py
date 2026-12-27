#!/usr/bin/env python3
"""Create a workspace from a starter, or from a list of stages. Run it from the icm-architect skill.

    python -I scripts/new.py DEST --starter app-feature [--name "Client portal"]
    python -I scripts/new.py DEST --stages research:standard,outline:deep,draft:standard [--name NAME]
    python -I scripts/new.py --list

A stage is name or name:tier (script, light, standard, deep; standard when left out). DEST must be
new or empty: nothing is ever overwritten. Standard library only.

It writes the entry file with a pointer for Claude Code and Gemini CLI, the contracts, _shared/,
_meta/, setup/ and _tools/, then lists every file that still has {blanks} to fill in. Commands are written with python3 where
this machine has no python.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SKILL = Path(__file__).resolve().parent.parent
TEMPLATES, STARTERS = SKILL / "assets" / "templates", SKILL / "assets" / "starters"
TIERS = ("script", "light", "standard", "deep")
TOOLS = ("status.py", "budget.py", "runs.py", "models.py", "links.py", "index.py", "lessons.py", "privacy.py", "viz.py")
MODELS = {"{smallest model, e.g. haiku}": "haiku", "{middle model, e.g. sonnet}": "sonnet", "{strongest model, e.g. opus}": "opus"}


def template(name):
    return (TEMPLATES / name).read_text(encoding="utf-8")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def parse_stages(spec):
    stages = []
    for part in filter(None, (p.strip() for p in spec.split(","))):
        name, _, tier = part.partition(":")
        slug, tier = re.sub(r"[^\w]+", "-", name.lower()).strip("-_"), tier.strip().lower() or "standard"
        if not slug or tier not in TIERS:
            sys.exit(f"cannot use stage '{part}': write name or name:tier, tier one of {', '.join(TIERS)}")
        stages.append((f"{len(stages) + 1:02d}_{slug}", slug, tier))
    if not stages:
        sys.exit("--stages needs at least one stage")
    return stages


def from_stages(dest, stages):
    rows = "\n".join(f"| `{folder}` | {{five words}} |" for folder, _, _ in stages)
    text = re.sub(r"(?:^\| `\d\d_\{name\}` \|.*\n)+", lambda m: rows + "\n", template("CONTEXT.md"), flags=re.M)
    write(dest / "CONTEXT.md", text.replace("`_shared/{voice.md, rules.md, ...}`", "`_shared/`"))
    write(dest / "_shared" / "rules.md", "# Rules - what holds for every run\n\n- {a rule that never bends: length, format, brand, compliance}\n")
    previous = None
    for folder, slug, tier in stages:
        source = f"`../{previous[0]}/output/{previous[1]}.md`" if previous else "`input/` (what this run starts from)"
        text = template("stage-CONTEXT.md")
        for old, new in (("{NN}_{stage-name}", folder), ("`../{prev-stage-folder}/output/{file}` (the previous folder's real name; renumbering the pipeline means editing this path)", source),
                         ("{rules-file}", "rules"), ("{script | light | standard | deep}", tier), ("{artifact}", slug)):
            if old not in text:
                sys.exit(f"stage-CONTEXT.md no longer contains {old}; update new.py")
            text = text.replace(old, new)
        text = "\n".join(x for x in text.splitlines() if "{stage-specific-guide}" not in x and not x.startswith(("- Example (optional)", "{For a shelf")))
        write(dest / "stages" / folder / "CONTEXT.md", re.sub(r"\n{3,}", "\n\n", text) + "\n")
        write(dest / "stages" / folder / "output" / ".gitkeep", "")
        if not previous:
            write(dest / "stages" / folder / "input" / ".gitkeep", "")
        previous = (folder, slug)


def main():
    ap = argparse.ArgumentParser(description="Create an ICM workspace.")
    ap.add_argument("dest", nargs="?")
    ap.add_argument("--starter")
    ap.add_argument("--stages")
    ap.add_argument("--name")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    starters = {d.name: d for d in sorted(STARTERS.iterdir()) if (d / "CONTEXT.md").is_file()} if STARTERS.is_dir() else {}
    if a.list:
        for name, d in starters.items():
            print(f"{name}: {(d / 'CONTEXT.md').read_text(encoding='utf-8').splitlines()[2]}")
        return
    if not a.dest or bool(a.starter) == bool(a.stages):
        sys.exit("give DEST and either --starter or --stages; --list shows the starters")
    if a.starter and a.starter not in starters:
        sys.exit(f"no starter called {a.starter}; there are: {', '.join(starters)}")
    stages = parse_stages(a.stages) if a.stages else None
    dest = Path(a.dest).expanduser().resolve()
    if dest == SKILL or SKILL in dest.parents:
        sys.exit("choose a folder outside the skill")
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        sys.exit(f"not created: {dest} already exists and is not empty")

    if a.starter:
        shutil.copytree(starters[a.starter], dest, dirs_exist_ok=True)
    else:
        from_stages(dest, stages)
    first = sorted(d.name for d in (dest / "stages").iterdir() if d.is_dir())[0]
    title = " ".join((a.name or dest.name.replace("-", " ").replace("_", " ").capitalize()).split())
    context = (dest / "CONTEXT.md").read_text(encoding="utf-8")
    entry = template("entry.md").replace("{Workspace name}", title).replace("01_{name}", first).replace("| {previous stage} passed", "| a stage passed")
    if a.starter:
        entry = entry.replace("{One sentence: what this workspace is and what leaves it.}", context.splitlines()[2])
    else:
        write(dest / "CONTEXT.md", context.replace("{Workspace name}", title))
    write(dest / "AGENTS.md", entry)
    write(dest / "CLAUDE.md", "@AGENTS.md\n")
    write(dest / "GEMINI.md", "@./AGENTS.md\n")
    models = template("models.md")
    for old, new in MODELS.items():
        models = models.replace(old, new)
    write(dest / "_shared" / "models.md", models)
    write(dest / "_meta" / "keep-out.txt", "".join(x + "\n" for x in template("keep-out.txt").splitlines() if not x.startswith("{")))
    write(dest / "setup" / "questionnaire.md", template("questionnaire.md"))
    (dest / "_templates").mkdir(exist_ok=True)
    shutil.copy2(TEMPLATES / "stage-CONTEXT.md", dest / "_templates" / "stage-CONTEXT.md")
    (dest / "_tools").mkdir(exist_ok=True)
    for tool in TOOLS:
        shutil.copy2(SKILL / "scripts" / tool, dest / "_tools" / tool)

    if not shutil.which("python") and shutil.which("python3"):  # name the command this machine has
        for f in dest.rglob("*.md"):
            text = f.read_text(encoding="utf-8")
            if re.search(r"\bpython (?=-I |_tools/)", text):
                write(f, re.sub(r"\bpython (?=-I |_tools/)", "python3 ", text))
    print(f"created {title} at {dest}")
    print("fill in the {blanks} in:")
    for f in sorted(dest.rglob("*.md")):
        n = len(re.findall(r"\{[^{}\n]+\}", f.read_text(encoding="utf-8")))
        if n and "_templates" not in f.relative_to(dest).parts:
            print(f"    {f.relative_to(dest).as_posix()} ({n})")
    print(f"then put what the run starts from in stages/{first}/input/")


if __name__ == "__main__":
    main()
