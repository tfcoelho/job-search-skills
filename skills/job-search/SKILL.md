---
name: job-search
description: Front door of the Job Search Skills pack. Works out where someone is in their job search, runs a complete application from vacancy to ready-to-send documents, and plans the week. Use when the user says "help me find a job", "I want to apply to this", "do the whole application", "where do I start", "what should I do next in my job search", "I got rejected again, what now", or shares a vacancy and a CV without saying which step they want.
---

# Job Search Skills

Get the person the right job with the least wasted effort. Most job-search help
polishes documents. Offers more often turn on three earlier choices: which jobs to
go for, whether someone inside knows you, and whether the page shows what you have.

## Send them to the right place

| Situation | Skill |
|---|---|
| No evidence bank yet, or only an old CV | `job-search-profile` |
| "What is out there?" | `job-search-scout` |
| Has a CV and a vacancy, wants to know how they compare | `job-search-score` |
| Wants the CV fitted to a vacancy | `job-search-tailor` |
| Needs a cover or motivation letter, or form answers | `job-search-letter` |
| LinkedIn profile, contacts, a referral, a message to a recruiter | `job-search-linkedin` |
| Interview, case, presentation or a debrief after one | `job-search-interview` |
| Rejections, silence, "what am I doing wrong", tracking | `job-search-review` |
| Offer, pay question, choosing between offers | `job-search-offer` |

If a sibling skill is not installed, do that step with the rules in
`references/truth-rules.md` and say which skill would do it better.

A narrow request gets that one step. Do not make someone build an evidence bank to
fix a sentence.

## Run a complete application

Folder and formats: `references/files.md`. Pause where marked, because those are
the person's decisions.

1. **Save the vacancy** in full, with its URL and date. Adverts vanish before
   interviews. Check it is real and still open.
2. **Profile.** Use `profile.json`, or run the short version of `job-search-profile`
   on the CV they gave.
3. **Score.** Show the verdict and the dashboard. **Pause**: apply, or not? If the
   verdict is to skip, say so and why. A no here saves them an evening.
4. **Look for a way in.** Do they know anyone there, or anyone who would? Ask
   before applying, since a referral often has to come first.
5. **Tailor the CV**, then trace every claim.
6. **Write the letter** if the employer asks for one or it could answer a doubt the
   CV cannot. Otherwise say it is not needed.
7. **Cold read.** Give the finished CV and vacancy, and nothing else, to a fresh
   reader: the `cold-reader` agent where agents are available and the person wants
   it, otherwise reread it yourself in that role. Fix what it trips over.
8. **Score again** and show before and after. A rise must come from showing more, so
   the `person` ratings should not change unless new facts came up.
9. **Hand over** the CV, letter and form answers. **Pause**: the person reads and
   sends it. Then log it in the tracker with a follow-up date.

## Plan a week

Agree an amount of time they can really keep to, then split it by what the evidence
supports (`references/evidence.md`, N1 to N3): first conversations with people, then
a few well-aimed applications, then practice, and searching last because it can be
automated. Two strong applications beat fifteen generic ones for most professional
roles. For high-volume hourly work, speed matters more, so adjust.

End each week with `job-search-review`: what moved, what stalled, one thing to change.
Job searching wears people down. Be warm and exact, count progress in things they
control (conversations held, applications sent well), and never blame them for
silence that has many possible causes.
