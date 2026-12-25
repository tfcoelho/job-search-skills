---
name: job-search-scout
description: Finds real, open jobs in a chosen field and place, from employers' own career feeds, official and specialist job boards and web search, then filters out scams, expired adverts and poor fits, and ranks what is left with reasons. Can run as a weekly scheduled search that reports only what is new. Use when the user says "find me jobs in X", "what openings are there in Lisbon", "search for vacancies", "watch these companies", "send me new jobs every Monday", "which companies should I target", or asks where to look for work.
---

# Scout for jobs

The aim is five listings worth an evening each. A list of eighty is worth nothing.

Read `references/sources.md` for where to look and `references/truth-rules.md`.
Preferences come from `profile.json` (`references/files.md`). If they are missing, ask only for role, place,
days on site, languages and deal-breakers.

## 1. Set the target

- **Titles.** The same work has many names. List 4 to 8, including one level up and
  down, and the local language. Check them against live adverts.
- **Employers.** Ask for 5 dream places, then add 15 to 25 like them: competitors,
  suppliers, customers, partners, firms that hired former colleagues, spin-offs of
  relevant labs. This list is the best asset of the search. Save it as
  `companies.json`.

## 2. Search

1. **Employers' own feeds.** Find the career page, then
   `python scripts/fetch_boards.py --detect <careers URL>`. For supported ones, run the
   script with keywords, places and `--seen seen.json`. If the network blocks it, fetch
   the career pages with the web tool. For unsupported systems, open the career page.
2. **Boards that fit the field and country**, from `sources.md`.
3. **Web search** for the titles with the place, limited to recent results.
4. **LinkedIn and Indeed**: do not scrape them, log in to them or automate them. Help
   the person set up precise alerts there, and work with the links or alert emails
   they share.

Say which sources were checked, which failed, and which were not tried. An empty
result from a blocked source is not "no jobs".

## 3. Check each one is real

Open the employer's own page for every listing you recommend. Confirm it is open, and
note its date and closing date. Be careful with adverts more than 60 days old, reposted
again and again, or found only on aggregators: say it may be filled or a talent pool.

**Stop signs**: an offer without an interview; a request for money, bank details or an
ID scan early on; chat-app-only contact; a sender domain that differs from the
company's; pay far above the market. Say why it looks wrong and how to check through
the official website. Never send personal data to test it.

## 4. Rank

Apply the deal-breakers first, then judge quickly, without the full scoring:

- **Fit**: how many musts are clearly met, by name.
- **Level**: right, a step up, or a step down.
- **Way in**: do they know someone, or someone who would?
- **Timing**: fresh, or closing soon.
- **What you do not know**: pay not given, language unclear.

Show at most eight, best first: title, employer, place, date, pay if stated, link, one
sentence on why, one on the catch. Then list near misses in one line, with the reason,
so they can correct the filter. Ask which to score in full. Save the adverts they
pick, and add them to the tracker as `saved`.

Include one they would not have thought of, and say why it is there.

## 5. Make it regular

If they want it repeated, use the session's scheduled task feature and write a
self-contained instruction, because the later run will not remember this chat. Fill in
the template in `references/scheduled-search.md`. Weekly suits most searches. Agree the
day, and say where results and `seen.json` will be kept. If no scheduler is
available, say so, and offer the same instruction to run by hand.
