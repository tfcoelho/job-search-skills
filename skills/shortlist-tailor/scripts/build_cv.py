#!/usr/bin/env python3
"""Turn cv.json into a clean single-column Word file, and a PDF if LibreOffice is present.

Usage: python build_cv.py cv.json CV.docx [--pdf] [--paper a4|letter] [--font Calibri] [--size 10.5]
Needs python-docx. Everything goes in the page body: no tables, columns, boxes or headers.
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path
try:
    from docx import Document
    from docx.enum.text import WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Mm, Pt, RGBColor
except ImportError:
    sys.exit("This needs python-docx: pip install python-docx")

INK, SOFT = RGBColor(0x1A, 0x1F, 0x2B), RGBColor(0x4A, 0x52, 0x63)


def build(d, out, paper="a4", font="Calibri", size=10.5):
    doc = Document()
    doc.core_properties.author = d.get("name", ""); doc.core_properties.title = f"CV {d.get('name','')}".strip()
    s = doc.sections[0]
    s.page_width, s.page_height = (Mm(210), Mm(297)) if paper == "a4" else (Mm(215.9), Mm(279.4))
    s.left_margin = s.right_margin = Mm(19); s.top_margin = s.bottom_margin = Mm(16)
    width = s.page_width - s.left_margin - s.right_margin
    for name in ("Normal", "List Bullet", "Heading 1", "Title"):
        st = doc.styles[name]; st.font.name = font
        rpr = st.element.get_or_add_rPr(); rf = rpr.find(qn("w:rFonts"))
        for k in list(rf.attrib): del rf.attrib[k]
        for k in ("ascii", "hAnsi", "cs", "eastAsia"): rf.set(qn(f"w:{k}"), font)
    n = doc.styles["Normal"]; n.font.size = Pt(size); n.font.color.rgb = INK
    n.paragraph_format.space_after = Pt(2); n.paragraph_format.line_spacing = 1.08
    b = doc.styles["List Bullet"].paragraph_format
    b.space_after = Pt(2); b.left_indent = Mm(4.5); b.first_line_indent = Mm(-4.5)
    h = doc.styles["Heading 1"]; h.font.size = Pt(size + 1.5); h.font.bold = True; h.font.color.rgb = INK
    h.paragraph_format.space_before = Pt(11); h.paragraph_format.space_after = Pt(4); h.paragraph_format.keep_with_next = True
    bd = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "4"), ("space", "2"), ("color", "9AA3B2")): bt.set(qn(f"w:{k}"), v)
    bd.append(bt); h.element.get_or_add_pPr().append(bd)

    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(1)
    r = p.add_run(d["name"]); r.bold = True; r.font.size = Pt(size + 9)
    if d.get("headline"):
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(1); p.add_run(d["headline"]).font.size = Pt(size + 1)
    if d.get("contact"):
        p = doc.add_paragraph(); r = p.add_run("  |  ".join(d["contact"])); r.font.color.rgb = SOFT
    if (d.get("summary") or {}).get("text"):
        p = doc.add_paragraph(d["summary"]["text"]); p.paragraph_format.space_before = Pt(6)

    for sec in d.get("sections", []):
        doc.add_heading(sec["title"], 1)
        for en in sec.get("entries", []):
            p = doc.add_paragraph(); f = p.paragraph_format
            f.space_before = Pt(5); f.space_after = Pt(1); f.keep_with_next = bool(en.get("bullets") or en.get("org"))
            f.tab_stops.add_tab_stop(width, WD_TAB_ALIGNMENT.RIGHT)
            p.add_run(en["title"]).bold = True
            if en.get("dates"): p.add_run("\t" + en["dates"]).font.color.rgb = SOFT
            org = ", ".join(x for x in (en.get("org"), en.get("location")) if x)
            if org:
                p = doc.add_paragraph(); p.add_run(org).font.color.rgb = SOFT
                p.paragraph_format.keep_with_next = bool(en.get("bullets"))
            for bl in en.get("bullets", []): doc.add_paragraph(bl["text"], style="List Bullet")
        for l in sec.get("lines", []):
            p = doc.add_paragraph()
            if l.get("label"): p.add_run(l["label"] + ": ").bold = True
            p.add_run(l["text"])
    doc.save(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cv"); ap.add_argument("out"); ap.add_argument("--pdf", action="store_true")
    ap.add_argument("--paper", choices=["a4", "letter"], default="a4")
    ap.add_argument("--font", default="Calibri"); ap.add_argument("--size", type=float, default=10.5)
    a = ap.parse_args()
    if a.size < 10: sys.exit("Below 10 pt is hard to read. Cut words instead.")
    build(json.loads(Path(a.cv).read_text(encoding="utf-8")), a.out, a.paper, a.font, a.size)
    print("Wrote", a.out)
    if a.pdf:
        office = shutil.which("soffice") or shutil.which("libreoffice")
        if not office: sys.exit("No LibreOffice here. Open the Word file and export it as PDF.")
        subprocess.run([office, "--headless", "--convert-to", "pdf", "--outdir", str(Path(a.out).resolve().parent), a.out], check=True, capture_output=True)
        print("Wrote", Path(a.out).with_suffix(".pdf"))
