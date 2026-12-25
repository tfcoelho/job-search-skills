---
name: job-search-letter
description: Writes cover letters, motivation letters and application-form answers that only this person could have written - a real reason for this employer, one or two proofs, an answer to the likely doubt, in the person's own voice, with every fact traced. Use when the user asks for a cover letter, motivation letter, motivatiebrief, statement of motivation, "why do you want to work here" answers, a short application email, a research statement for a job, or says a letter sounds generic or AI-written.
---

# Write the letter

Fluent, well-matched letters used to signal effort. Now anyone can produce one in
seconds, and studies show employers have stopped rewarding it
(`references/evidence.md`, L1 to L3). What still works is what a tool could not know:
a real reason, a specific story, a view about their problem.

Read `references/truth-rules.md` and `references/letter-guide.md`. Formats:
`references/files.md`.

## First, is one needed?

Required by the advert: write it. Optional: write it if it does a job the CV cannot,
such as a career change, a move, an unusual reason, or a strong link to this
employer. Otherwise say so and put the time into finding a contact.

## Get the raw material

Ask these unless `profile.json` already has the answers. Short, messy replies are
best, and their wording goes into the letter.

1. What made you stop at this advert and not the ten before it?
2. What have you done that is closest to what they need? What was hard about it?
3. What do you think is difficult about their situation?
4. Have you used, met, read or worked with anything of theirs?
5. What would a sceptic say about your application?

If the honest answer to 1 is "I need a job", do not invent a passion. Write about
the work itself and why they would be good at it.

Then check two or three facts about the employer from its own pages or recent news:
what this team does, what changed lately. Record each source. Skip the mission
statement, which everyone quotes.

## Write

Follow the shape in `letter-guide.md`: 200 to 350 words for industry, up to a page
for academic or public-sector posts, or whatever the advert says. Tag as you draft:
`[E04]` for facts about the person, `[C]` for checked facts about the employer, `[V]`
for facts from the vacancy.

Then test it:

1. `python scripts/trace_check.py profile.json letter.md --strip letter-clean.md`
   Read its list of untagged sentences closely. "I spent last year on this" or "nobody
   used it at first" are facts, and are exactly what a fluent draft makes up.
2. **Swap test**: replace the employer's name with a competitor's. Each sentence that
   still works is weak. Make it specific or cut it.
3. **Stranger test**: could another applicant with the same job title send it? If so,
   the story is missing.
4. **Voice test**: against `voice.samples`, would a friend believe they wrote it? Read
   it aloud and remove what nobody would say.
5. **CV test**: if a sentence repeats the CV, it must add the why or the how.

Give one version, marking anything they need to confirm, and name the one sentence
you are least sure of. Ask them to change at least that one in their own words. It
is their letter, and the interviewer may quote it back.

## Form answers

Answer the question in the first sentence, then give the proof. Respect the
character limit. For scored questions, common in government, universities and grants,
cover each listed criterion in order and use its words as signposts, because each is
marked separately. Salary boxes: see `job-search-offer`.

If the employer asks people not to use AI, follow that. Help with questions,
feedback and spelling only as far as their rule allows, and tell the person about the
rule.
