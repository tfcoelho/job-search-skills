# assessment.json

```json
{
  "meta": {"candidate": "", "role": "", "company": "", "date": "2026-01-15", "cv_file": "CV.docx"},
  "scorecard": [
    {"id": "K1", "type": "knockout", "text": "Allowed to work in the EU", "status": "pass",
     "quote": "valid EU work permit required", "note": "EU citizen, stated in the CV"},
    {"id": "R1", "type": "must", "text": "Builds and maintains data pipelines",
     "quote": "you own our data pipelines end to end",
     "cv": 1, "cv_evidence": "Skills: SQL, Airflow",
     "person": 3, "person_evidence": "E04: built the nightly import used by two teams",
     "note": "The CV names the tool but not what was built",
     "fix": "Move E04 into the current role as its first line"}
  ],
  "level": [
    {"name": "Scope", "cv": 3, "role": 4, "why": ""},
    {"name": "Autonomy", "cv": 3, "role": 3, "why": ""},
    {"name": "Complexity", "cv": 3, "role": 4, "why": ""},
    {"name": "Influence", "cv": 2, "role": 3, "why": ""},
    {"name": "Ownership", "cv": 3, "role": 3, "why": ""}
  ],
  "quality": {
    "evidence": {"rating": 2, "why": ""}, "relevance": {"rating": 2, "why": ""},
    "clarity": {"rating": 3, "why": ""}, "structure": {"rating": 3, "why": ""},
    "language": {"rating": 4, "why": ""}
  },
  "skim": {"seen": "", "missing": ""},
  "lines": [
    {"section": "Data Analyst, Acme", "text": "Responsible for reporting", "rating": 1,
     "why": "", "supports": ["R1"], "rewrite": "", "needs": "How many people used the reports?"}
  ],
  "actions": [{"priority": 1, "title": "", "detail": "", "time": "10 minutes"}],
  "questions": [""],
  "risks": [{"concern": "", "answer": ""}],
  "sources": [{"title": "Vacancy, saved 15 January 2026", "url": "https://..."}]
}
```

- `status` is only for knockouts; `cv` and `person` only for `must` and `nice`.
- `person` may be `"U"`. `cv` may not.
- Write every text field in the person's language, in plain words. It is shown as is.
- The `file` part of quality comes from `--check`. Leave it out here.

The script stops with a message if a rating has no evidence, an ID is repeated or a
value is out of range. Fix the judgement, not the script.

**How it adds up.** Fit = sum of weight x rating / 4, over all weights; musts weigh 3
and nice-to-haves 1. For an unknown `person`, the lower end uses the CV rating and the
upper end full marks. Quality weights: evidence 25, relevance 25, clarity 20,
structure, language and file 10 each. Verdicts by the lower end of `person`: 70 or
more with no missing must, apply; 50, apply with a plan; 35, a stretch; below that,
skip. A failed knockout overrides them all. These cut-offs are this pack's judgement,
not a published standard.
