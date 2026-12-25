#!/usr/bin/env python3
"""List open roles from employers' own public job feeds. Standard library only.

Usage:
  python fetch_boards.py --detect https://jobs.lever.co/acme
  python fetch_boards.py companies.json --keywords "data scientist,machine learning" \
      --locations "netherlands,amsterdam,remote" --seen seen.json --out jobs.json

companies.json: [{"name": "Acme", "ats": "lever", "slug": "acme"}]
Supported: greenhouse, lever, ashby, recruitee, smartrecruiters, personio.
Reads published roles only, one request per second, no login. LinkedIn and Indeed are left
out on purpose: their terms do not allow it.
"""
import argparse, datetime as dt, html, json, re, sys, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

URLS = {
    "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{s}/jobs?content=true",
    "lever": "https://api.lever.co/v0/postings/{s}?mode=json",
    "ashby": "https://api.ashbyhq.com/posting-api/job-board/{s}?includeCompensation=true",
    "recruitee": "https://{s}.recruitee.com/api/offers/",
    "smartrecruiters": "https://api.smartrecruiters.com/v1/companies/{s}/postings?limit=100&offset={o}",
    "personio": "https://{s}.jobs.personio.de/xml?language=en",
}
DETECT = [
    ("greenhouse", r"(?:job-)?boards(?:\.eu)?\.greenhouse\.io/(?:embed/job_board\?for=)?([\w-]+)"),
    ("lever", r"jobs\.(?:eu\.)?lever\.co/([\w.-]+)"), ("ashby", r"jobs\.ashbyhq\.com/([\w.%-]+)"),
    ("recruitee", r"([\w-]+)\.recruitee\.com"), ("personio", r"([\w-]+)\.jobs\.personio\.(?:de|com)"),
    ("smartrecruiters", r"(?:jobs|careers)\.smartrecruiters\.com/([\w-]+)"),
]


def detect(url):
    for ats, pat in DETECT:
        m = re.search(pat, url)
        if m: return {"ats": ats, "slug": m.group(1)}


def plain(t):
    t = html.unescape(html.unescape(t or ""))
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def day(v):
    if isinstance(v, (int, float)): return dt.datetime.fromtimestamp(v / 1000, dt.timezone.utc).date().isoformat()
    m = re.match(r"\d{4}-\d\d-\d\d", str(v or "")); return m.group(0) if m else ""


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "shortlist-job-search/1.0 (personal use)"})
    with urllib.request.urlopen(req, timeout=25) as r: return r.read()


def parse(ats, slug, raw):
    if ats == "personio":
        if b"<!DOCTYPE" in raw or b"<!ENTITY" in raw: raise ValueError("unexpected DTD in the feed")
        g = lambda p, k: (p.findtext(k) or "").strip()
        return [dict(title=g(p, "name"), location=", ".join([g(p, "office")] + [o.text or "" for o in p.findall("additionalOffices/office")]).strip(", "),
                     posted=day(g(p, "createdAt")), url=f"https://{slug}.jobs.personio.de/job/{g(p,'id')}", pay="",
                     text=plain(" ".join(v.text or "" for v in p.iter("value")))) for p in ET.fromstring(raw).iter("position")]
    d = json.loads(raw)
    if ats == "greenhouse":
        return [dict(title=j["title"], location=(j.get("location") or {}).get("name", ""), posted=day(j.get("first_published") or j.get("updated_at")),
                     url=j["absolute_url"], pay="", text=plain(j.get("content"))) for j in d["jobs"]]
    if ats == "lever":
        out = []
        for j in d:
            c, s = j.get("categories") or {}, j.get("salaryRange") or {}
            pay = f"{s.get('currency','')} {s.get('min','')}-{s.get('max','')}".strip() if s else ""
            loc = ", ".join(c.get("allLocations") or [c.get("location") or ""])
            if j.get("workplaceType") == "remote": loc += " (remote)"
            body = " ".join([j.get("descriptionPlain") or "", *(plain(l.get("text", "") + " " + l.get("content", "")) for l in j.get("lists", []))])
            out.append(dict(title=j["text"], location=loc, posted=day(j.get("createdAt")), url=j["hostedUrl"], pay=pay, text=body))
        return out
    if ats == "ashby":
        return [dict(title=j["title"], location=", ".join([j.get("location") or ""] + [x.get("location", "") for x in j.get("secondaryLocations") or []])
                     + (" (remote)" if j.get("isRemote") else ""), posted=day(j.get("publishedAt")), url=j["jobUrl"],
                     pay=(j.get("compensation") or {}).get("compensationTierSummary") or "", text=j.get("descriptionPlain") or "")
                for j in d["jobs"] if j.get("isListed", True)]
    if ats == "recruitee":
        return [dict(title=j["title"], location=j.get("location") or ", ".join(x for x in (j.get("city"), j.get("country")) if x),
                     posted=day(j.get("published_at")), url=j["careers_url"], pay="", text=plain((j.get("description") or "") + " " + (j.get("requirements") or "")))
                for j in d["offers"]]
    if ats == "smartrecruiters":
        out = []
        for j in d["content"]:
            l = j.get("location") or {}
            out.append(dict(title=j["name"], location=", ".join(x for x in (l.get("city"), l.get("country")) if x) + (" (remote)" if l.get("remote") else ""),
                            posted=day(j.get("releasedDate")), url=f"https://jobs.smartrecruiters.com/{slug}/{j['id']}", pay="", text=""))
        return out


def fetch(c, fixtures=None):
    ats, slug = c["ats"], urllib.parse.quote(urllib.parse.unquote(c["slug"]))
    if fixtures: return parse(ats, slug, (Path(fixtures) / f"{ats}-{c['slug']}").read_bytes())
    if ats != "smartrecruiters": return parse(ats, slug, get(URLS[ats].format(s=slug)))
    jobs, o = [], 0
    while o < 1000:
        page = parse(ats, slug, get(URLS[ats].format(s=slug, o=o))); jobs += page; o += 100
        if len(page) < 100: break
        time.sleep(1)
    return jobs


def has(terms, text):
    return any(re.search(rf"(?<!\w){re.escape(t)}(?!\w)", text, re.I) for t in terms)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("companies", nargs="?"); ap.add_argument("--detect")
    for x in ("keywords", "exclude", "locations"): ap.add_argument("--" + x, default="")
    ap.add_argument("--anywhere", action="store_true", help="match keywords in the description too, not only the title")
    ap.add_argument("--seen"); ap.add_argument("--out"); ap.add_argument("--fixtures", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.detect:
        r = detect(a.detect); print(json.dumps(r) if r else "No supported job system recognised in that address."); sys.exit(0 if r else 1)
    if not a.companies: ap.error("give companies.json or --detect URL")
    kw, ex, lo = ([t.strip() for t in v.split(",") if t.strip()] for v in (a.keywords, a.exclude, a.locations))
    seen = json.loads(Path(a.seen).read_text()) if a.seen and Path(a.seen).exists() else {}
    today, new, failed, total = dt.date.today().isoformat(), [], [], 0
    for i, c in enumerate(json.loads(Path(a.companies).read_text(encoding="utf-8"))):
        if i and not a.fixtures: time.sleep(1)
        if c.get("ats") not in URLS: failed.append(f"{c.get('name')}: '{c.get('ats')}' is not supported"); continue
        try: jobs = fetch(c, a.fixtures)
        except (urllib.error.URLError, OSError, ValueError, KeyError, TypeError, ET.ParseError) as e:
            failed.append(f"{c['name']}: {type(e).__name__} {e}"); continue
        total += len(jobs)
        for j in jobs:
            hay = j["title"] + (" " + j["text"] if a.anywhere else "")
            if kw and not has(kw, hay) or ex and has(ex, j["title"]): continue
            # An empty location is kept: the person should decide, not a missing field.
            if lo and j["location"].strip() and not has(lo, j["location"]): continue
            if j["url"] in seen: continue
            seen[j["url"]] = today
            new.append({"company": c["name"], **j, "text": j["text"][:6000]})
    new.sort(key=lambda j: j["posted"], reverse=True)
    if a.out: Path(a.out).write_text(json.dumps(new, indent=2, ensure_ascii=False), encoding="utf-8")
    if a.seen: Path(a.seen).write_text(json.dumps(seen, indent=1), encoding="utf-8")
    for j in new: print(f"- {j['title']} | {j['company']} | {j['location'] or 'location not given'} | {j['posted'] or 'no date'} | {j['pay'] or 'pay not given'}\n  {j['url']}")
    print(f"{total} open role(s) read, {len(new)} new match(es).")
    for f in failed: print("NOT CHECKED:", f)
    sys.exit(2 if failed else 0)
