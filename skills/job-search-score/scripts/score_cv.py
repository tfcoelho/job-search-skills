#!/usr/bin/env python3
"""Turn CV judgements into scores and a dashboard. Standard library only.

Usage: python score_cv.py assessment.json --out dashboard.html [--check cv_check.json] [--json scores.json]

The model judges each item from 0 to 4 with a quoted reason; this script does all arithmetic,
so the same judgements always give the same scores. Format: references/assessment-format.md
"""
import argparse, json, statistics, sys
from pathlib import Path

WEIGHT = {"must": 3, "nice": 1}
QUALITY = {"evidence": 25, "relevance": 25, "clarity": 20, "structure": 10, "language": 10, "file": 10}
LEVELS = {1: "Student or intern", 2: "Entry", 3: "Professional", 4: "Senior", 5: "Lead or principal", 6: "Director and up"}


def rating(v, where, unknown=True):
    if v == "U" and unknown: return None
    if isinstance(v, bool) or not isinstance(v, int) or not 0 <= v <= 4:
        sys.exit(f"{where}: rating must be a whole number from 0 to 4{' or U' if unknown else ''}, got {v!r}")
    return v


def weighted(pairs):
    """pairs of (weight, rating or None) -> low, high, coverage. Unknowns span zero to full marks."""
    tot = sum(w for w, _ in pairs)
    if not tot: return None
    low = sum(w * (r or 0) for w, r in pairs) / 4 / tot * 100
    unk = sum(w for w, r in pairs if r is None) / tot * 100
    return {"low": round(low), "high": round(low + unk), "known": round(100 - unk)}


def compute(a, file_check=None):
    reqs = a.get("scorecard") or sys.exit("assessment.json has no scorecard")
    ids = [r["id"] for r in reqs]
    if len(ids) != len(set(ids)): sys.exit("Two requirements share an ID")
    gates, scored = [], []
    for r in reqs:
        if r["type"] == "knockout":
            if r.get("status") not in ("pass", "fail", "ask"): sys.exit(f"{r['id']}: a knockout needs status pass, fail or ask")
            gates.append(r); continue
        if r["type"] not in WEIGHT: sys.exit(f"{r['id']}: type must be knockout, must or nice")
        c = rating(r["cv"], f"{r['id']} cv", unknown=False)
        p = rating(r.get("person", "U"), f"{r['id']} person")
        if c >= 2 and not (r.get("cv_evidence") or "").strip(): sys.exit(f"{r['id']}: a CV rating of 2 or more needs cv_evidence quoted from the CV")
        if p is not None and p < c: sys.exit(f"{r['id']}: person ({p}) is lower than cv ({c}). If the CV overstates it, lower the cv rating and record a risk.")
        if p is not None and p > c and not (r.get("person_evidence") or "").strip(): sys.exit(f"{r['id']}: rating the person above the CV needs person_evidence")
        scored.append((r, WEIGHT[r["type"]], c, p))
    if not scored: sys.exit("The scorecard needs at least one must or nice requirement")
    tot = sum(w for _, w, _, _ in scored)
    cv = weighted([(w, c) for _, w, c, _ in scored])["low"]
    # Where nothing is known about the person beyond the CV, the CV rating is the floor.
    plow = round(sum(w * (c if p is None else p) for _, w, c, p in scored) / 4 / tot * 100)
    phigh = round(sum(w * (4 if p is None else p) for _, w, _, p in scored) / 4 / tot * 100)
    known = round(sum(w for _, w, _, p in scored if p is not None) / tot * 100)
    for r, w, c, p in scored:
        r["gain"] = 0 if p is None else round(w * (p - c) / 4 / tot * 100, 1)
        r["state"] = "shown" if c >= 3 else "unknown" if p is None else "hidden" if p >= 3 else "gap" if p <= 1 else "partial"

    q = []
    for k, wt in QUALITY.items():
        if k == "file":
            if file_check is None: v, why = None, "The CV file itself was not tested."
            else:
                pr, wa = file_check["problems"], file_check["warnings"]
                v = max(0, 4 - 2 * pr - (1 if wa else 0)); why = "; ".join(f["message"] for f in file_check["findings"] if f["level"] != "note") or "No import problems found."
        else:
            it = (a.get("quality") or {}).get(k) or sys.exit(f"quality is missing '{k}'")
            v, why = rating(it["rating"], f"quality {k}"), it["why"]
        q.append({"name": k, "weight": wt, "rating": v, "why": why})
    quality = weighted([(x["weight"], x["rating"]) for x in q])

    lv = None
    if a.get("level"):
        for d in a["level"]:
            for k in ("cv", "role"):
                if d.get(k) not in LEVELS: sys.exit(f"level '{d.get('name')}': {k} must be 1 to 6")
        # An even count can give a midpoint such as 3.5, shown as "between".
        c, r = (statistics.median(d[k] for d in a["level"]) for k in ("cv", "role"))
        name = lambda x: LEVELS[int(x)] if x == int(x) else f"Between {LEVELS[int(x)].lower()} and {LEVELS[int(x)+1].lower()}"
        lv = {"cv": c, "role": r, "cv_name": name(c), "role_name": name(r), "gap": r - c}

    fails, asks = [g for g in gates if g["status"] == "fail"], [g for g in gates if g["status"] == "ask"]
    gaps = [r for r, w, _, p in scored if w == 3 and p is not None and p <= 1]
    hidden = plow - cv
    if fails: v, why = "Do not apply yet", "You do not meet a condition that is usually applied before anyone reads the CV: " + "; ".join(g["text"] for g in fails) + "."
    elif known < 60 and phigh - plow > 15: v, why = "Not enough known to decide", f"The CV alone supports {cv} out of 100. Your real fit lies somewhere between {plow} and {phigh}. Answer the open questions first."
    elif plow >= 70 and not gaps: v, why = "Apply", "You cover what this job needs."
    elif plow >= 50: v, why = "Apply, with a plan", ("Prepare an honest answer on: " + "; ".join(r["text"] for r in gaps[:3]) + ".") if gaps else "You cover most of it, with some parts only partly shown."
    elif plow >= 35: v, why = "A stretch", "Worth it if you have a contact there or care a lot about this one."
    else: v, why = "Skip this one", "Too many of the main requirements are missing. The time is better spent elsewhere."
    if v == "Apply" and hidden >= 15: v = "Apply, once the CV is fixed"
    if not fails and v.startswith("Apply") and hidden >= 8: why += f" The CV leaves out {hidden} points of what you have, so tailor it before sending."
    if not fails and asks: why += " Settle first: " + "; ".join(g["text"] for g in asks) + "."
    return {"verdict": v, "why": why, "fit": {"cv": cv, "person_low": plow, "person_high": phigh, "known": known, "hidden": hidden},
            "quality": quality | {"parts": q}, "level": lv, "level_names": LEVELS, "gates": gates}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("assessment"); ap.add_argument("--out"); ap.add_argument("--check"); ap.add_argument("--json")
    a = ap.parse_args()
    data = json.loads(Path(a.assessment).read_text(encoding="utf-8"))
    fc = json.loads(Path(a.check).read_text(encoding="utf-8")) if a.check else None
    data["result"] = compute(data, fc); data["file_check"] = fc
    r = data["result"]; f = r["fit"]
    print(f"{r['verdict']}. {r['why']}")
    print(f"Fit: CV shows {f['cv']}, you have {f['person_low']}" + (f" to {f['person_high']}" if f["person_high"] != f["person_low"] else "") + f" (known for {f['known']}% of the weight)")
    ql = r["quality"]; print(f"CV quality: {ql['low']}" + (f" to {ql['high']}" if ql["high"] != ql["low"] else ""))
    if r["level"]: print(f"Level: reads as {r['level']['cv_name']}; the role asks for {r['level']['role_name']}")
    if a.json: Path(a.json).write_text(json.dumps(r, indent=2, ensure_ascii=False), encoding="utf-8")
    if a.out:
        tpl = (Path(__file__).resolve().parent.parent / "assets" / "dashboard.html").read_text(encoding="utf-8")
        blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
        Path(a.out).write_text(tpl.replace("/*DATA*/null", blob, 1), encoding="utf-8"); print("Dashboard:", a.out)
