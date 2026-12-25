#!/usr/bin/env python3
"""Track applications and show where they stop. Standard library only.

  python tracker.py tracker.csv add --company Acme --role "Data Analyst" --channel referral [--url ...]
  python tracker.py tracker.csv update 3 --stage interview --next "Send thank-you" --next-date 2026-02-01
  python tracker.py tracker.csv update 3 --outcome rejected --reason "Chose someone with pharma experience"
  python tracker.py tracker.csv list | due | stats

Stages: saved, applied, screen, interview, final, offer. `stage` is the furthest point reached and
stays when an outcome is recorded. Outcomes: open, rejected, no_reply, withdrawn, accepted, declined.
"""
import argparse, csv, datetime as dt, math, os, sys
from pathlib import Path

STAGES = ["saved", "applied", "screen", "interview", "final", "offer"]
OUTCOMES = ["open", "rejected", "no_reply", "withdrawn", "accepted", "declined"]
FIELDS = ["id", "company", "role", "url", "channel", "applied", "stage", "outcome", "last_update", "next", "next_date",
          "fit_cv", "fit_person", "cv_version", "reason", "notes"]
MIN_N = 10


def load(p):
    if not Path(p).exists(): return []
    with open(p, newline="", encoding="utf-8") as f: return list(csv.DictReader(f))


def save(p, rows):
    tmp = f"{p}.tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS, extrasaction="ignore", restval=""); w.writeheader(); w.writerows(rows)
    os.replace(tmp, p)


def wilson(k, n, z=1.96):
    if not n: return 0, 1
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)


def line(name, k, n):
    if not n: return f"  {name:<30} nothing to measure yet"
    lo, hi = wilson(k, n)
    return f"  {name:<30} {k}/{n} = {k/n:.0%}  (plausible range {lo:.0%} to {hi:.0%})"


def stats(rows):
    sent = [r for r in rows if STAGES.index(r["stage"]) >= 1]
    print(f"{len(rows)} tracked, {len(sent)} sent, {sum(r['outcome']=='open' for r in sent)} still open\n")
    print("How far they get (applications still waiting at a step are left out of it)")
    for a, b in zip(STAGES[1:], STAGES[2:]):
        i = STAGES.index(a)
        at = [r for r in sent if STAGES.index(r["stage"]) >= i and not (r["stage"] == a and r["outcome"] in ("open", "withdrawn"))]
        print(line(f"{a} to {b}", sum(STAGES.index(r["stage"]) > i for r in at), len(at)))
    print("\nReached a first conversation, by route")
    done = [r for r in sent if not (r["stage"] == "applied" and r["outcome"] in ("open", "withdrawn"))]
    for ch in sorted({r["channel"] or "not recorded" for r in done}):
        g = [r for r in done if (r["channel"] or "not recorded") == ch]
        print(line(ch, sum(STAGES.index(r["stage"]) >= 2 for r in g), len(g)))
    if len(done) < MIN_N:
        print(f"\nOnly {len(done)} finished application(s). Below {MIN_N}, treat every percentage as noise and learn from single cases instead.")
    said = [r for r in rows if r["reason"]]
    if said:
        print("\nReasons given")
        for r in said: print(f"  #{r['id']} {r['company']}, {r['role']} (reached {r['stage']}): {r['reason']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file"); sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("add", "update"):
        s = sub.add_parser(name)
        if name == "update": s.add_argument("id")
        for f in ("company", "role"): s.add_argument("--" + f, required=name == "add")
        for f in ("url", "channel", "applied", "next", "next-date", "fit-cv", "fit-person", "cv-version", "reason", "notes"): s.add_argument("--" + f)
        s.add_argument("--stage", choices=STAGES); s.add_argument("--outcome", choices=OUTCOMES)
    for name in ("list", "due", "stats"): sub.add_parser(name)
    a = ap.parse_args(); rows = load(a.file); today = dt.date.today().isoformat()
    if a.cmd in ("add", "update"):
        vals = {k: v for k, v in vars(a).items() if k in FIELDS and k != "id" and v is not None}
        for k in ("applied", "next_date"):
            if vals.get(k):
                try: dt.date.fromisoformat(vals[k])
                except ValueError: sys.exit(f"{k} must be a date like 2026-02-01")
        if a.cmd == "add":
            dup = [r for r in rows if (vals.get("url") and r["url"] == vals["url"]) or (r["company"].lower(), r["role"].lower()) == (a.company.lower(), a.role.lower())]
            if dup: sys.exit(f"Already tracked as #{dup[0]['id']} ({dup[0]['stage']}, {dup[0]['outcome']}). Use update.")
            row = {f: "" for f in FIELDS} | {"id": str(max([int(r["id"]) for r in rows], default=0) + 1), "stage": "saved", "outcome": "open"}
            rows.append(row)
        else:
            row = next((r for r in rows if r["id"] == a.id), None) or sys.exit(f"No application #{a.id}")
            if vals.get("stage") and STAGES.index(vals["stage"]) < STAGES.index(row["stage"]):
                print(f"Note: this moves #{a.id} back from {row['stage']} to {vals['stage']}.")
        row.update(vals); row["last_update"] = today
        if STAGES.index(row["stage"]) >= 1 and not row["applied"]: row["applied"] = today
        save(a.file, rows); print(f"#{row['id']} {row['company']}, {row['role']}: {row['stage']}, {row['outcome']}")
    elif a.cmd == "stats": stats(rows)
    else:
        for r in rows:
            quiet = r["outcome"] == "open" and r["stage"] != "saved" and r["last_update"] and (dt.date.today() - dt.date.fromisoformat(r["last_update"])).days
            if a.cmd == "due" and not (r["outcome"] == "open" and ((r["next_date"] and r["next_date"] <= today) or (quiet and quiet >= 14 and not r["next_date"]))): continue
            print(f"#{r['id']:<3} {r['company']}, {r['role']} | {r['stage']} | {r['outcome']} | " + (f"{r['next']} by {r['next_date']}" if r["next_date"] else f"quiet for {quiet} days" if quiet else "no next step"))
