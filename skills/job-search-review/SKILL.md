---
name: job-search-review
description: Tracks applications and works out why they stall - reads past applications, rejections and interview notes, finds the stage where things stop, separates patterns from bad luck, and picks one change to test. Also drafts follow-ups, feedback requests and requests for the notes an employer kept. Use when the user says "I keep getting rejected", "why am I not hearing back", "look at my previous applications", "track my applications", "what am I doing wrong", "follow up on this application", "ask for feedback", or for a weekly job-search review.
---

# Learn from what happened

Rejection letters say almost nothing, and one rejection proves nothing. What does
help is **where** applications stop, and whether the same thing keeps happening. Read
`references/truth-rules.md`; formats are in `references/files.md`.

## Track

`python scripts/tracker.py job-search/tracker.csv add --company X --role Y --channel referral`

Then `update`, `list`, `due` and `stats`. For channel use: referral, contact, recruiter,
company-site, job-board, linkedin. Record the furthest stage reached as well as the
outcome. For past applications, rebuild the history from what they have: sent emails,
saved CVs, portals. If an email connector is available and they agree, search it for
application confirmations and replies, and show the list before saving. Leave blanks
where nobody remembers.

## Diagnose

Run `stats`. The script gives a plausible range with each percentage. With fewer than
about ten finished applications, the ranges are so wide that numbers cannot decide
anything, so read the individual cases.

| Where it stops | Usual causes, most likely first | What to check |
|---|---|---|
| Sent, no reply | Aim: wrong level, missing musts, applied late, eligibility answer. Then the page: evidence hidden. Then no contact | Score three past applications as they were sent. If the person fits at 70 and the CV shows 45, it is the page. If the person fits at 40, it is the aim |
| After the recruiter call | Pay, notice, language, motivation, a story that differs from the CV | What was asked last? Was pay discussed? |
| After the manager interview | Thin examples, unclear own part, a doubt left unanswered | Grade the debriefs with `job-search-interview` |
| Final round | Often a close call or an internal candidate. Sometimes references or level | Ask for feedback. This stage is where it is most likely to be useful |
| Offers that disappoint | Target or level | `job-search-offer` |

Compare the ones that went further with the ones that did not: channel, level, sector,
how soon after posting, letter or not, CV version. List other explanations too,
including plain volume: popular roles get hundreds of applicants, and good people hear
nothing.

**Say how sure you are.** "Four of five stopped after the technical round, and your
notes mention the same topic each time" is a finding. "Your letters are too formal",
based on two silences, is a guess: call it one.

## Change one thing

End with **one** change for the next five to eight applications, what result would show
it is working, and a date to look again. Changing five things at once teaches nothing.

If the evidence says they are doing well in a hard market, say that. If it says the
target is wrong, say that kindly and offer the nearest targets that fit.

## Write the messages

- **Follow-up**: once, a week after the promised date, or about two weeks after
  applying. Three sentences: the role, still interested, one useful new fact if any.
- **Feedback request**: the same day or the next, while they remember. Thank them, accept
  the decision, ask one narrow question: "What would have made my application stronger
  for this role?" Never argue.
- **Request for the data they hold** (GDPR, Article 15; EU and similar in the UK): the
  person can ask for their personal data, which can include interview notes about
  them. Use it when it matters, such as repeated final-round rejections, a decision
  that seems automated, or suspected discrimination, since it can cool the
  relationship. Employers have a month to answer, and may leave out information about
  others. In the Netherlands, data is normally deleted about four weeks after the
  process ends, so ask quickly. This is general information, not legal advice; the
  national data protection authority can help.
- **Declining or withdrawing**: warm, brief, prompt. The field is small.

Always show the text before it goes out. The person sends it.

## After a hard no

Acknowledge it before analysing it. Ask whether they want to look at it now or later.
If the search is affecting their sleep, mood or safety, put the job talk aside and
encourage them to talk to someone they trust or their doctor.
