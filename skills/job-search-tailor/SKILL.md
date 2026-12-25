---
name: job-search-tailor
description: Fits a CV to one vacancy using only true, traceable facts - picks and orders evidence by what the employer needs, rewrites lines, sets the headline and level, builds a clean Word and PDF file that hiring software can read, and checks every claim and number against the person's evidence bank. Use when the user says "tailor my CV", "adapt my resume to this job", "rewrite my CV for this vacancy", "improve my bullet points", "shorten my CV", "turn my academic CV into an industry one", or after job-search-score.
---

# Tailor a CV to a vacancy

Tailoring is choosing and ordering. The facts stay the same; what the reader meets
first changes. If the result would surprise a former colleague, it has gone too far.

Read `references/truth-rules.md`, `references/line-craft.md` and, for how employers
read, `references/employer-view.md`. Formats: `references/files.md`.

Start from `assessment.json` if there is one: the `hidden` requirements are the work
list. If not, rebuild the scorecard first (quickly, no dashboard needed). With no
`profile.json`, build a short one from the CV, so claims can be traced.

## Steps

1. **Decide the argument.** One sentence: "For [their problem], this person is a safe
   choice because [two pieces of evidence]." Everything in the CV supports it, is
   needed for completeness, or goes.
2. **Give space by relevance.** The two or three experiences that answer the most
   `must` items get the most lines and come first within their role. Older or
   unrelated roles shrink to one line. Keep the order by date, because readers check
   it.
3. **Write the top third for the skim.** The headline says what they are in the
   employer's terms, if true. Three lines of summary at most: what they do, best
   proof, what they want next if it is not obvious. No adjectives about character.
4. **Rewrite the lines** following `line-craft.md`. Use the advert's term where it
   names the same thing.
5. **Answer the likely doubt** without drawing attention to it.
6. **Write `cv.json`**, giving every line its evidence IDs.
7. **Trace**: `python scripts/trace_check.py profile.json cv.json`. Fix every error by
   correcting the text or asking the person, and never by adding to the profile what
   they did not say. Judge each warning and tell them about any you keep.
8. **Build**: `python scripts/build_cv.py cv.json CV.docx --pdf`, then
   `python scripts/cv_check.py CV.docx`. Open the pages and look: bad breaks, a last
   page with three lines, an entry split from its title.
9. **Three-question test.** For each line in the top half: how exactly, what was hard,
   how do you know it worked? If the profile cannot answer, soften the line or ask.
10. **Show what changed**: what moved up, what was cut, what was reworded, which
    lines need their yes, and the new fit score if there was one before.

Keep their own designed CV if they want one. Edit that file, test it with
`cv_check.py`, and offer the plain version for upload portals.

## Length and local habits

Two pages suits most experienced people outside academia, one early on. Follow the
advert if it sets a limit. To fit, cut words. Do not shrink type below 10 pt.

Check local practice when unsure, as it changes: photo and personal details, paper
size, language of the CV, reference habits. In the Netherlands, for example, two
pages and a direct tone are normal and a photo is optional. For academic posts, keep the full
list of publications and follow the call's own format, including narrative CVs.

Write in the language of the advert unless it says otherwise, and only if the person
can hold the interview in it. Name the file `Firstname-Lastname-CV.pdf`.
