#!/usr/bin/env python3
"""Check whether a CV file can be read by hiring software, and in what order.

Usage: python cv_check.py CV.pdf|CV.docx|CV.txt [--json out.json] [--text out.txt]

Tests the import problems Greenhouse documents, plus a few plain hygiene checks.
It measures the file, not the person. DOCX needs only the standard library; PDF uses
pdftotext (poppler) if present, otherwise pypdf.
"""
import argparse, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(?:\+|00)?\d[\d ().-]{7,}\d")
SPACED = re.compile(r"(?:\b\w ){5,}\w\b")
ABBREV = re.compile(r"\b(?:Sr|Jr|Mgr|Exec|Asst|Eng|Dir)\b\.?(?= [A-Z]|$)", re.M)
SECTIONS = {
    "experience": r"experience|employment|work history|werkervaring|berufserfahrung|exp[eé]riences?|experiencia|experi[eê]ncia",
    "education": r"education|opleiding(en)?|ausbildung|bildung|formation|educaci[oó]n|forma[cç][aã]o|educa[cç][aã]o",
    "skills": r"skills|competen(ce|cies|ties|cias)|vaardigheden|kenntnisse|comp[eé]tences|habilidades|expertise|tools",
}


def read_docx(path):
    info = {"tables": 0, "columns": False, "text_boxes": 0, "graphics": 0,
            "header_footer": "", "hidden": []}
    with zipfile.ZipFile(path) as z:
        def load(name):
            raw = z.read(name)
            if b"<!DOCTYPE" in raw or b"<!ENTITY" in raw:
                raise ValueError("document contains an XML DTD; refusing to parse it")
            return ET.fromstring(raw)
        root = load("word/document.xml")
        for n in z.namelist():
            if re.match(r"word/(header|footer)\d*\.xml$", n):
                info["header_footer"] += " " + " ".join(t.text or "" for t in load(n).iter(W + "t"))
        info["tables"] = sum(1 for _ in root.iter(W + "tbl"))
        info["columns"] = any(int(c.get(W + "num", "1") or 1) > 1 for c in root.iter(W + "cols"))
        info["text_boxes"] = sum(1 for _ in root.iter(W + "txbxContent"))
        info["graphics"] = sum(1 for _ in root.iter(W + "drawing")) + sum(1 for _ in root.iter(W + "pict"))
        lines = []
        for p in root.iter(W + "p"):
            buf = []
            for r in p.iter(W + "r"):
                txt = "".join((t.text or "") if t.tag == W + "t" else "\t" if t.tag == W + "tab" else
                              "\n" if t.tag == W + "br" else "" for t in r)
                pr = r.find(W + "rPr")
                if pr is not None and txt.strip():
                    col, sz = pr.find(W + "color"), pr.find(W + "sz")
                    if (col is not None and (col.get(W + "val") or "").upper() in ("FFFFFF", "FEFEFE")
                            or sz is not None and float(sz.get(W + "val") or 22) <= 6
                            or pr.find(W + "vanish") is not None):
                        info["hidden"].append(txt.strip()[:80])
                buf.append(txt)
            lines.append("".join(buf))
        pages = None
    return "\n".join(lines), pages, info


def read_pdf(path):
    info = {"tables": 0, "columns": False, "text_boxes": 0, "graphics": 0, "header_footer": "", "hidden": []}
    pages = None
    if shutil.which("pdftotext"):
        run = lambda *a: subprocess.run(["pdftotext", *a, str(path), "-"], capture_output=True, text=True, check=True).stdout
        text, layout = run(), run("-layout")
        pages = max(1, text.count("\f"))
        # Two real columns: many lines with substantial text on both sides of a wide gap.
        # Right-aligned dates are short, so they do not count.
        rows = [l for l in layout.splitlines() if l.strip()]
        split = [re.split(r"\s{4,}", l.strip()) for l in rows]
        two = sum(1 for s in split if len(s) >= 2 and len(s[0]) >= 12 and len(s[-1]) >= 28)
        info["columns"] = len(rows) >= 8 and two / len(rows) > 0.25
    else:
        try:
            from pypdf import PdfReader
        except ImportError:
            sys.exit("Reading a PDF needs pdftotext (poppler-utils) or the pypdf package.")
        rd = PdfReader(str(path))
        pages, text = len(rd.pages), "\n".join(p.extract_text() or "" for p in rd.pages)
        info["columns"] = None
    try:
        from pypdf import PdfReader
        info["graphics"] = sum(len(p.images) for p in PdfReader(str(path)).pages)
    except Exception:
        info["graphics"] = None
    return text.replace("\f", "\n"), pages, info


def check(path):
    path = Path(path)
    ext = path.suffix.lower()
    if ext == ".docx":
        text, pages, info = read_docx(path)
    elif ext == ".pdf":
        text, pages, info = read_pdf(path)
    elif ext in (".txt", ".md"):
        text, pages, info = path.read_text(encoding="utf-8"), None, {
            "tables": 0, "columns": False, "text_boxes": 0, "graphics": 0, "header_footer": "", "hidden": []}
    else:
        sys.exit(f"{ext or 'This file type'} is not supported. Save the CV as .docx or a text-based .pdf.")

    words = re.findall(r"\b[\w'’-]+\b", text)
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    heads = " | ".join(l for l in lines if len(l) <= 45)
    found = []

    def add(level, code, msg, fix):
        found.append({"level": level, "code": code, "message": msg, "fix": fix})

    size = path.stat().st_size
    if size > 2.5 * 1024 * 1024:
        add("problem", "file-size", f"File is {size/1048576:.1f} MB; Greenhouse stops importing above 2.5 MB.", "Remove images or export again at a smaller size.")
    if len(words) < 60 * (pages or 1):
        add("problem", "no-text", "Very little readable text. The page is probably an image.", "Export from the original document instead of scanning.")
    if info["columns"]:
        add("problem", "columns", "The layout uses columns, so lines may be read across the page.", "Use a single column.")
    if info["tables"]:
        add("problem", "tables", f"{info['tables']} table(s) found; cells can be scrambled or dropped.", "Replace tables with normal lines and bullets.")
    if info["text_boxes"]:
        add("problem", "text-boxes", "Text sits inside text boxes, which import software can skip.", "Move it into the main text.")
    if info["graphics"]:
        add("warning", "graphics", f"{info['graphics']} image(s) or drawing(s) found.", "Make sure nothing important exists only as a picture.")
    if info["header_footer"] and (EMAIL.search(info["header_footer"]) or PHONE.search(info["header_footer"])):
        add("problem", "contact-in-header", "Contact details are in the header or footer.", "Put them in the first lines of the page itself.")
    if info["hidden"]:
        add("problem", "hidden-text", "Hidden, white or tiny text found: " + "; ".join(info["hidden"][:3]), "Remove it. Employers can see it, and it reads as cheating.")
    if not EMAIL.search(text):
        add("problem", "no-email", "No email address in the readable text.", "Add it near the top.")
    if not PHONE.search(text):
        add("warning", "no-phone", "No phone number in the readable text.", "Add one, unless leaving it out is deliberate.")
    if SPACED.search(text):
        add("problem", "spaced-letters", "Letters are spaced out, so words are read as single letters.", "Turn off wide letter spacing.")
    for name, pat in SECTIONS.items():
        if not re.search(rf"\b({pat})\b", heads, re.I):
            add("warning", f"no-{name}-heading", f"No plain '{name}' heading recognised.", "Use a standard heading.")
    ab = sorted(set(m.group(0) for m in ABBREV.finditer(text)))
    if ab:
        add("warning", "short-titles", "Abbreviated job titles: " + ", ".join(ab), "Write titles out in full.")
    if pages and pages > 2:
        add("note", "length", f"{pages} pages.", "Normal for academic posts. Elsewhere, aim for two at most.")

    contact = " ".join(lines[:8])
    return {"file": path.name, "pages": pages, "words": len(words), "size_kb": round(size / 1024),
            "email_near_top": bool(EMAIL.search(contact)),
            "problems": sum(f["level"] == "problem" for f in found),
            "warnings": sum(f["level"] == "warning" for f in found),
            "not_tested": [k for k in ("columns", "graphics") if info[k] is None],
            "findings": found}, text


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cv"); ap.add_argument("--json"); ap.add_argument("--text")
    a = ap.parse_args()
    rep, text = check(a.cv)
    if a.json: Path(a.json).write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    if a.text: Path(a.text).write_text(text, encoding="utf-8")
    print(f"{rep['file']}: {rep['pages'] or '?'} page(s), {rep['words']} words, {rep['problems']} problem(s), {rep['warnings']} warning(s)")
    for f in rep["findings"]:
        print(f"  [{f['level']}] {f['message']} {f['fix']}")
