---
name: job-search-profile
description: Builds the evidence bank that every other skill in the Job Search Skills pack draws on - what the person has really done, with facts, numbers, their exact role and proof - from CVs, LinkedIn exports, publications, reviews and a focused interview. Use when the user says "here is my CV, get to know me", "build my career profile", "interview me about my experience", "I don't know what to put on my CV", "update my profile", "what are my strengths", or before tailoring if no profile.json exists.
---

# Build the evidence bank

People forget or undersell half of what they have done, and a CV holds perhaps a
tenth of it. This skill collects the raw material once, so every later document can
be specific and true. Format: `references/files.md`. Rules: `references/truth-rules.md`.

## 1. Read before asking

Take whatever they have: old CVs, a LinkedIn export (Settings, Data privacy, Get a
copy of your data, or "Save to PDF" on their own profile), publication lists,
appraisals, project pages, code. Do not scrape LinkedIn. Draft the profile from
these with each `source` noted. Where two versions disagree on a date or title,
list it and ask.

## 2. Interview for what the documents miss

Ask three or four questions at a time, starting with the most recent and most
relevant role. These questions get facts; "what are your strengths?" does not.

- What was broken, slow or missing when you arrived? What was different when you left?
- What did people come to you for?
- What would have gone wrong if you had been away for three months?
- Who used what you made? How many, how often, and what did they stop doing?
- What was the hardest decision, and what did you choose against?
- When did something fail, and what did you do next?
- Which part was yours and which was the team's?

**When they say "I have no numbers"**, walk down this list and stop at the first
true one: money or time saved; volume (users, patients, images, orders, sites);
frequency; before and after; rank or selection ("1 of 12 out of 300"); scale of what
they were trusted with; adoption ("still in use two years later"). Approximate is
fine if they say so and could defend it: store "about 40", not "40".

**When they say "we"**, ask which part was theirs and set `contribution` from it.

**When it sounds ordinary to them**, ask what a newcomer would find hard about it.
Experts stop seeing their own skill.

Accept "I'd rather not say" at once. Mark sensitive items `private`, or leave them out.

## 3. Collect stories

Interviews run on stories, so store 6 to 8 as `kind: story`: a hard problem, a
conflict, a failure, leading without authority, learning something fast, a decision
with poor information, helping someone else succeed, something they are proud of.
For each: situation, their own choice, result, and what they would do differently.

## 4. Preferences and voice

Ask for target roles, places, days on site, languages with honest levels, right to
work, the lowest pay they would accept, start date and deal-breakers. Then ask what
made their best and worst working weeks good or bad; it predicts fit better than a
list of values.

For `voice`, ask for two or three things they wrote themselves, such as emails, and
note phrases they would never use. Letters depend on it.

## 5. Play it back

Show, in one page: the three things they are most credible for, evidence that is
strong but missing from their CV, claims that are thin, and open questions. Ask what
is wrong. Save `profile.json` only after that, and say where it is.

Describe what the evidence supports. Do not flatter, and do not infer personality or
health.

## Short version

For a quick application: draft from the CV alone, then ask only the five questions
whose answers would most change this one score. Mark the rest `stated`, unverified.
