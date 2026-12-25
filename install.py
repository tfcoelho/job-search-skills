#!/usr/bin/env python3
"""Install Job Search Skills into Claude Code. Works on macOS, Linux and Windows.

  python install.py --all                          every skill and both agents
  python install.py job-search-score job-search-tailor   only these
  python install.py --all --project path/to/folder  for one project only
  python install.py --list                         show what is available

A skill that is already installed is left alone unless you add --force.
"""
import argparse, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS = sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file())
AGENTS = sorted((ROOT / "agents").glob("*.md"))

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("skills", nargs="*", help="names of the skills to install")
ap.add_argument("--all", action="store_true")
ap.add_argument("--list", action="store_true")
ap.add_argument("--project", type=Path, help="install into this project instead of your home folder")
ap.add_argument("--force", action="store_true", help="replace skills that are already there")
a = ap.parse_args()

if a.list:
    for s in SKILLS:
        d = re.search(r"^description: (.+)$", (ROOT / "skills" / s / "SKILL.md").read_text(encoding="utf-8"), re.M).group(1)
        print(f"{s}\n    {re.split(r' Use when |[.] ', d)[0]}")
    sys.exit()
names = SKILLS if a.all else a.skills
if not names: ap.error("name one or more skills, or use --all (--list shows them)")
unknown = [n for n in names if n not in SKILLS]
if unknown: sys.exit(f"Not in this pack: {', '.join(unknown)}. Available: {', '.join(SKILLS)}")
if a.project and not a.project.is_dir(): sys.exit(f"No such folder: {a.project}")

base = (a.project or Path.home()) / ".claude"
jobs = [(ROOT / "skills" / n, base / "skills" / n) for n in names]
if a.all: jobs += [(f, base / "agents" / f.name) for f in AGENTS]
kept = 0
for src, dst in jobs:
    if dst.exists() and not a.force:
        print(f"already there, left alone: {dst}"); kept += 1; continue
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        if dst.is_symlink(): sys.exit(f"{dst} is a link to another folder. Remove it first.")
        if dst.exists(): shutil.rmtree(dst)
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns("evals", "__pycache__"))
    else: shutil.copyfile(src, dst)
    print(f"installed: {dst}")
if kept: print("Add --force to replace the ones left alone.")
print("Start a new Claude Code session and type /skills to see them.")
