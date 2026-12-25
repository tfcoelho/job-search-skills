# The job-search folder

Every skill reads and writes the same folder, so work carries over from one to the
next. Default name `job-search/`, in the person's project or connected folder.
Without persistent storage, hand over the files and ask for them back next time.

```
job-search/
  profile.json             evidence bank and preferences   (job-search-profile)
  companies.json           employers to watch               (job-search-scout)
  seen.json                listings already shown           (job-search-scout)
  tracker.csv              every application and outcome    (job-search-review)
  applications/
    2026-01-15-acme-data-scientist/
      vacancy.md           full advert, URL, date saved; adverts disappear
      assessment.json      judgements                       (job-search-score)
      dashboard.html       the score, to look at
      cv.json  cv.docx     tailored CV                      (job-search-tailor)
      letter.md            letter                           (job-search-letter)
      prep.md  debrief.md  interview notes                  (job-search-interview)
```

This folder holds personal data. Never commit it to a public repository.

## profile.json

```json
{
  "person": {"name": "", "headline": "", "email": "", "phone": "", "location": "", "links": []},
  "preferences": {
    "roles": [], "locations": [], "work_mode": "", "languages": [{"name": "", "level": ""}],
    "work_authorisation": "", "minimum_pay": "", "start": "", "deal_breakers": [], "priorities": []
  },
  "evidence": [
    {
      "id": "E01",
      "kind": "role",
      "title": "Data Analyst", "org": "Acme BV", "start": "2022-03", "end": "present",
      "facts": ["Rebuilt the weekly stock report in Python; planners stopped keeping their own copies"],
      "numbers": [{"value": "6 hours", "what": "saved per week, compared with the old spreadsheet"}],
      "skills": ["Python", "SQL"],
      "contribution": "led",
      "confidence": "stated",
      "source": "CV 2026, line 4; confirmed in conversation",
      "private": false
    }
  ],
  "voice": {"samples": [], "avoid": []}
}
```

- `kind`: role, project, education, publication, award, skill, volunteering, story.
- `contribution`: led, co-led, contributed, supported. Ask; do not guess.
- `confidence`: documented (seen in a file or link) or stated (the person said so).
- `private`: true for anything they told you but do not want written down anywhere.
- One item per role or project. IDs never change or get reused, because documents
  point to them.
