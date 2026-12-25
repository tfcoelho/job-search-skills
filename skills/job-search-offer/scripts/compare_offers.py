#!/usr/bin/env python3
"""Put offers on the same yearly footing, before tax. Standard library only.

Usage: python compare_offers.py offers.json
[{"name": "Acme", "currency": "EUR", "monthly": 4500, "months": 12, "holiday_pct": 8,
  "bonus_target": 5000, "bonus_likelihood": 0.5, "employer_pension": 4000, "other_yearly": 0,
  "equity_yearly": 0, "one_off": 2000, "hours_week": 40, "leave_days": 25,
  "commute_cost_month": 120, "commute_hours_week": 5}]
Give "yearly" instead of "monthly" if the offer states a yearly figure that includes everything paid
monthly. holiday_pct is added only when the offer pays it on top. Equity in a private company is
listed apart and never added to the total. Tax is not calculated: use an official calculator.
"""
import json, sys
from pathlib import Path


def one(o):
    if ("yearly" in o) == ("monthly" in o): raise ValueError(f"{o.get('name')}: give either yearly or monthly")
    base = o["yearly"] if "yearly" in o else o["monthly"] * o.get("months", 12)
    hol = base * o.get("holiday_pct", 0) / 100
    like = o.get("bonus_likelihood", 0)
    if not 0 <= like <= 1: raise ValueError(f"{o.get('name')}: bonus_likelihood must be between 0 and 1")
    fixed = base + hol
    exp = fixed + o.get("bonus_target", 0) * like + o.get("employer_pension", 0) + o.get("other_yearly", 0)
    commute = o.get("commute_cost_month", 0) * 12
    days = 260 - o.get("leave_days", 25) - o.get("public_holidays", 8)
    weeks = days / 5
    hours = weeks * (o.get("hours_week", 40) + o.get("commute_hours_week", 0))
    return dict(fixed=fixed, expected=exp, after_commute=exp - commute, per_hour=(exp - commute) / hours, hours=hours)


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    offers = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    if len({o.get("currency") for o in offers}) > 1: print("WARNING: different currencies. Convert first; these figures are not comparable.\n")
    print("| Yearly, before tax | " + " | ".join(o["name"] for o in offers) + " |\n|---|" + "---:|" * len(offers))
    res = [one(o) for o in offers]
    for lab, k, f in (("Guaranteed pay", "fixed", "{:,.0f}"), ("Expected total", "expected", "{:,.0f}"), ("After commuting costs", "after_commute", "{:,.0f}"),
                      ("Per hour, commuting time included", "per_hour", "{:,.2f}"), ("Hours a year, commuting included", "hours", "{:,.0f}")):
        print(f"| {lab} | " + " | ".join((o.get("currency", "") + " " if k != "hours" else "") + f.format(r[k]) for o, r in zip(offers, res)) + " |")
    for lab, k in (("One-off payments (first year only)", "one_off"), ("Equity on paper (not in the total)", "equity_yearly")):
        if any(o.get(k) for o in offers): print(f"| {lab} | " + " | ".join(f"{o.get(k,0):,.0f}" for o in offers) + " |")
