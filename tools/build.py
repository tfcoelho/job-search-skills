#!/usr/bin/env python3
"""Copy shared files into each skill, check the pack, and package each skill.

  python tools/build.py            sync and check
  python tools/build.py --package  also write dist/*.skill

Each skill has to work when installed alone, so shared files are copied into it.
Edit them in shared/, never in the copies.
"""
import re, shutil, sys, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
REFS = {
    "job-search": ["evidence", "truth-rules", "files"], "job-search-profile": ["truth-rules", "files"],
    "job-search-scout": ["truth-rules", "files"], "job-search-score": ["evidence", "employer-view", "truth-rules", "files"],
    "job-search-tailor": ["employer-view", "truth-rules", "files"], "job-search-letter": ["evidence", "truth-rules", "files"],
    "job-search-linkedin": ["evidence", "truth-rules"], "job-search-interview": ["evidence", "employer-view", "truth-rules", "files"],
    "job-search-review": ["truth-rules", "files"], "job-search-offer": ["evidence", "truth-rules"],
}
SCRIPTS = {"job-search-score": ["cv_check"], "job-search-tailor": ["cv_check", "trace_check"], "job-search-letter": ["trace_check"]}

bad = []
for name in sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir()):
    d = ROOT / "skills" / name
    for sub, table, ext in (("references", REFS, "md"), ("scripts", SCRIPTS, "py")):
        for f in table.get(name, []):
            (d / sub).mkdir(exist_ok=True)
            src = ROOT / "shared" / ("scripts" if ext == "py" else "") / f"{f}.{ext}"
            shutil.copyfile(src, d / sub / f"{f}.{ext}")
    for c in d.rglob("__pycache__"): shutil.rmtree(c)
    text = (d / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    if not m or m.group(1) != name: bad.append(f"{name}: front matter"); continue
    if len(m.group(2)) > 1024 or re.search(r"[<>]", m.group(2)) or ": " in m.group(2): bad.append(f"{name}: description too long, or has < > or ': '")
    docs = {p: p.read_text(encoding="utf-8") for p in d.rglob("*.md")}
    used = set()
    for p, t in docs.items():
        for ref in re.findall(r"(?:references|scripts|assets)/[\w.-]+\.\w+", t):
            used.add(ref)
            if not (d / ref).exists(): bad.append(f"{name}: {p.name} points to missing {ref}")
    allt = " ".join(docs.values())
    for p in d.rglob("*"):
        if p.is_file() and p.name != "SKILL.md" and p.parent.name in ("references", "scripts") and p.name not in allt:
            bad.append(f"{name}: {p.name} is never mentioned")
    if "--package" in sys.argv and not bad:
        (ROOT / "dist").mkdir(exist_ok=True)
        with zipfile.ZipFile(ROOT / "dist" / f"{name}.skill", "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(d.rglob("*")):
                if p.is_file() and "evals" not in p.relative_to(d).parts: z.write(p, Path(name) / p.relative_to(d))
print("\n".join(bad) or "All skills are consistent.")
sys.exit(bool(bad))
