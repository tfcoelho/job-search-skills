#!/usr/bin/env python3
"""Check that every claim in a CV or letter traces back to the evidence bank.

Usage:
  python trace_check.py profile.json cv.json
  python trace_check.py profile.json letter.md [--strip letter-clean.md]

CV text carries evidence IDs in its "evidence" lists. Letters carry them inline: [E01].
Errors (exit 1): unknown or private evidence, a claim with no evidence, a number that is
not in the cited evidence. Warnings: leadership words on work marked contributed or
supported, tool or organisation names missing from the evidence, dates or titles that differ.
Untagged first-person sentences in a letter are listed, because small inventions hide there.
It cannot judge meaning. A clean run means nothing obvious was invented; read it as well.
"""
import argparse, json, re, sys, unicodedata
from pathlib import Path

NUM = re.compile(r"(?<![\w.])\d[\d.,]*(?:\s?[kKmM](?=\b))?")
LEAD = re.compile(r"\b(led|lead|headed|managed|owned|directed|spearheaded|founded|architected|drove|ran)\b", re.I)
NAME = re.compile(r"\b(?:[A-Z][a-z]*[A-Z][A-Za-z]*|[A-Z]{2,}[0-9]*|[A-Z][a-z]+(?:\+\+|#)?)\b")
COMMON = set("I A AI CV UK EU US USA NL PhD MSc BSc BA MA IT".split())
WORDNUM = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve".split())}


def norm_num(s):
    s = s.strip().rstrip(".,").replace(" ", "")
    mult = {"k": 1000, "m": 1000000}.get(s[-1:].lower())
    if mult: s = s[:-1]
    if re.fullmatch(r"\d{1,3}([.,]\d{3})+", s): s = re.sub(r"[.,]", "", s)
    s = s.replace(",", ".")
    try:
        v = float(s) * (mult or 1)
        return f"{v:g}" if v < 1e6 else str(int(v))
    except ValueError:
        return s


def nums(t):
    out = {norm_num(m.group(0)) for m in NUM.finditer(t)}
    return out | {WORDNUM[w] for w in re.findall(r"[a-z]+", t.lower()) if w in WORDNUM and w not in ("one", "zero")}


def fold(t):
    return unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()


def blob(e):
    return " ".join([e.get("title", ""), e.get("org", ""), e.get("start", ""), e.get("end", ""), *e.get("facts", []),
                     *(f"{n.get('value','')} {n.get('what','')}" for n in e.get("numbers", [])), *e.get("skills", [])])


class Check:
    def __init__(self, profile):
        self.ev = {}
        self.errors, self.warnings, self.loose, self.n = [], [], [], 0
        for e in profile.get("evidence", []):
            if e["id"] in self.ev: self.errors.append(f"profile: evidence ID {e['id']} is used twice")
            self.ev[e["id"]] = e
        p = profile.get("person", {}); pr = profile.get("preferences", {})
        self.known = fold(json.dumps([p, pr], ensure_ascii=False))

    def claim(self, where, text, ids, extra=""):
        self.n += 1
        text = text.strip()
        if not ids:
            self.errors.append(f"{where}: no evidence cited: \"{text[:90]}\""); return
        items = []
        for i in ids:
            e = self.ev.get(i)
            if e is None: self.errors.append(f"{where}: {i} is not in the profile")
            elif e.get("private"): self.errors.append(f"{where}: {i} is marked private")
            else: items.append(e)
        if not items: return
        src = " ".join(blob(e) for e in items) + " " + extra
        missing = nums(text) - nums(src)
        if missing:
            self.errors.append(f"{where}: number(s) {', '.join(sorted(missing))} not found in {', '.join(ids)}: \"{text[:90]}\"")
        m = LEAD.search(text)
        if m and all(e.get("contribution") in ("contributed", "supported") for e in items):
            self.warnings.append(f"{where}: \"{m.group(0)}\", but the evidence says {items[0]['contribution']}")
        s = fold(src) + self.known
        starts = {m.group(0) for m in re.finditer(r"(?:^|[.!?:;]\s+|\n)([A-Z][a-z]+)", text)}
        starts = {x.split()[-1].lstrip(".!?:; \n") for x in starts}
        odd = [n for n in dict.fromkeys(NAME.findall(text)) if n not in COMMON and n not in starts and fold(n) not in s]
        if odd: self.warnings.append(f"{where}: not in the cited evidence: {', '.join(odd)}")

    def cv(self, d):
        s = d.get("summary") or {}
        if s.get("text"): self.claim("summary", s["text"], s.get("evidence", []))
        for sec in d.get("sections", []):
            for en in sec.get("entries", []):
                where = f"{sec['title']} / {en.get('title','?')}"
                ids = en.get("evidence", [])
                if not ids: self.errors.append(f"{where}: entry has no evidence")
                for i in ids:
                    e = self.ev.get(i)
                    if not e: self.errors.append(f"{where}: {i} is not in the profile"); continue
                    if e.get("title") and fold(e["title"]) != fold(en.get("title", "")):
                        self.warnings.append(f"{where}: the profile title is \"{e['title']}\"")
                    if e.get("org") and en.get("org") and fold(e["org"]) not in fold(en["org"]) and fold(en["org"]) not in fold(e["org"]):
                        self.warnings.append(f"{where}: the profile organisation is \"{e['org']}\"")
                    ys = set(re.findall(r"(?:19|20)\d\d", f"{e.get('start','')} {e.get('end','')}"))
                    yt = set(re.findall(r"(?:19|20)\d\d", en.get("dates", "")))
                    if ys and yt and ys != yt:
                        self.errors.append(f"{where}: dates \"{en['dates']}\" differ from the profile ({e.get('start')} to {e.get('end')})")
                for k, b in enumerate(en.get("bullets", []), 1):
                    self.claim(f"{where} / bullet {k}", b["text"], b.get("evidence", []) or ids)
            for l in sec.get("lines", []):
                self.claim(f"{sec['title']} / {l.get('label','line')}", l["text"], l.get("evidence", []))

    def letter(self, t):
        for k, para in enumerate(re.split(r"\n\s*\n", t.strip()), 1):
            for sent in re.split(r"(?<=[.!?\]])\s+(?=[A-ZÀ-Þ])", para):
                ids = re.findall(r"E\d+", " ".join(re.findall(r"\[(E\d+(?:\s*,\s*E\d+)*)\]", sent)))
                clean = re.sub(r"\s*\[E\d+(?:\s*,\s*E\d+)*\]", "", sent)
                if ids: self.claim(f"paragraph {k}", clean, ids)
                elif NUM.search(clean) and not re.search(r"\[(V|C)\]", clean):
                    self.errors.append(f"paragraph {k}: a number with no source: \"{clean.strip()[:90]}\"")
                elif re.search(r"\b(I|I'm|I've|my|we|our|us)\b", clean) and not re.search(r"\[(V|C)\]", clean):
                    self.loose.append(f"paragraph {k}: \"{clean.strip()[:140]}\"")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("profile"); ap.add_argument("document"); ap.add_argument("--strip")
    a = ap.parse_args()
    c = Check(json.loads(Path(a.profile).read_text(encoding="utf-8")))
    raw = Path(a.document).read_text(encoding="utf-8")
    c.cv(json.loads(raw)) if a.document.endswith(".json") else c.letter(raw)
    for e in c.errors: print("ERROR  ", e)
    for w in c.warnings: print("WARNING", w)
    if c.loose:
        print("UNTAGGED sentences about the person. Each must be an opinion or a wish. If it states a fact, cite evidence or cut it:")
        for s in c.loose: print("  -", s)
    print(f"{c.n} claim(s) checked, {len(c.errors)} error(s), {len(c.warnings)} warning(s)")
    if a.strip and not c.errors:
        Path(a.strip).write_text(re.sub(r"[ \t]*\[(?:E\d+(?:\s*,\s*E\d+)*|V|C)\]", "", raw), encoding="utf-8")
        print("Clean copy:", a.strip)
    sys.exit(1 if c.errors else 0)
