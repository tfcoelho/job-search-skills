# What is known about getting hired, and how well

Checked 25 December 2026. Each entry says what was found, how far to trust it, and
what this pack does because of it. When giving advice, use the strength of the
source: "a field experiment found" is not "a CV company says".

Trust levels: **A** peer-reviewed experiment or meta-analysis. **B** vendor or
regulator documentation about its own system or rule, or a working paper.
**C** survey, vendor data or one expert's opinion.

## How employers screen

| ID | Finding | Trust and limits | What the pack does |
|---|---|---|---|
| S1 | "75% of CVs are auto-rejected by software" has no source behind it. In interviews, 23 of 25 recruiters said their system does not reject on content or format. Yes/no eligibility questions are the usual automatic filter. [Enhancv 2025](https://enhancv.com/blog/does-ats-reject-resumes/) | C. A CV company, 25 US recruiters | Writes for a tired human reader. Treats eligibility questions as the real gate |
| S2 | Greenhouse lists what breaks its CV import: files over 2.5 MB, scans, columns, tables, text boxes, graphics, contact details in a header or footer, spaced-out letters, abbreviated job titles. [Greenhouse](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse) | B. One system, but in its maker's own words | `cv_check.py` tests for each of these |
| S3 | Volume is the obstacle. Ashby counted 291 applications per hire in early 2026, up from roughly 100 in early 2021. [Summary](https://www.pin.com/blog/sourcing-benchmarks-report/) | C. Tech-heavy customer data, read through a secondary source | Fewer, better-aimed applications |
| S4 | A 2012 eye-tracking study by TheLadders found the first look goes to name, current and previous title and employer, dates and education. [Summary](https://www.profileops.com/en/blog/where-recruiters-look-on-resume-eye-tracking) | C. 30 recruiters, run by a job board. The exact "6 seconds" is weak; many copies online add invented detail | Runs a skim test on those fields |
| S5 | Language models used as screeners prefer CVs written by the same model. [Xu et al.](https://arxiv.org/abs/2509.00462) | B. Simulation, not live hiring | Nothing to exploit: applicants cannot know the model. Never a reason to add filler |

## What helps a CV

| ID | Finding | Trust and limits | What the pack does |
|---|---|---|---|
| V1 | In a field experiment with nearly half a million jobseekers, help with writing errors raised hiring by 8%, and employers were no less satisfied. Clear writing makes ability easier to see. [Wiles et al., Management Science 2025](https://doi.org/10.1287/mnsc.2024.04528) | A. Online freelance market; the tool corrected text and did not generate it | Clarity and correctness are scored |
| V2 | Five spelling errors cut the stated chance of an interview by 18.5 points; two errors cut it by 7.3. [Sterkens et al., PLOS ONE 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10075394/) | A. 445 recruiters judging made-up graduate CVs | Two errors already count as a real problem |
| V3 | Google's former head of people, after about 20,000 CVs, recommends result + measure + method for each line, and warns about typos, length and lies. [Bock](https://www.weforum.org/stories/business/the-biggest-mistakes-google-sees-in-cvs/) | C. One very experienced opinion | Uses that shape where a true measure exists. Never invents one |
| V4 | One job site found interview rates level off once about half the listed requirements are met. [Reported by CNBC](https://www.cnbc.com/2018/12/12/matching-half-of-a-jobs-requirements-might-still-get-you-an-interview.html) | C. About 6,000 applications, unreviewed, old | Does not tell people to skip a role over a few missing nice-to-haves |

## Letters and AI writing

| ID | Finding | Trust and limits | What the pack does |
|---|---|---|---|
| L1 | Before language models, employers paid extra for tailored applications. Afterwards they did not: polish became free, so it stopped saying anything. [Galdin and Silbert 2025](https://arxiv.org/abs/2511.08785) | B. Working paper, freelance platform | Letters must contain things only this person could write |
| L2 | An AI letter tool raised callbacks for its users, but the link between tailoring and callbacks fell by 51% once it launched. [arXiv 2509.25054](https://arxiv.org/html/2509.25054v2) | B. Same platform | Same: mirroring the advert is not enough |
| L3 | 89% of UK and Irish employers surveyed think they have rejected real people whose applications looked fake or AI-made. [Greenhouse survey, via Fast Company ME](https://fastcompanyme.com/work-life/employers-are-rejecting-real-candidates-because-they-think-their-applications-are-ai-generated/) | C. Vendor survey of beliefs | Keeps the person's own phrasing and removes stock wording |

## Finding openings

| ID | Finding | Trust and limits | What the pack does |
|---|---|---|---|
| N1 | Randomised changes to LinkedIn's suggestions, 20 million users: acquaintances led to more job moves than close contacts. About ten shared connections worked best. In less digital industries, close ties did better. [Rajkumar et al., Science 2022](https://pubmed.ncbi.nlm.nih.gov/36107999/) | A. Moves measured on LinkedIn | Looks for warm acquaintances before cold applications |
| N2 | Referred applicants were hired at 11 times the rate of people applying cold. [Gem 2026](https://www.gem.com/blog/key-takeaways-from-the-2026-recruiting-benchmarks-report) | C. Vendor data. Referred people are often better matched to begin with, so 11x is not the effect of the referral | Checks for a contact before every application. Never promises 11x |
| N3 | Across 47 studies, job-search programmes went with 2.67 times the odds of finding work, and worked when they combined skills with motivation. [Liu et al., Psychological Bulletin 2014](https://research.monash.edu/en/publications/effectiveness-of-job-search-interventions-a-meta-analytic-review/) | A. Mostly programmes for unemployed people | Adds a weekly plan and review, not only documents |
| N4 | LinkedIn bans tools that scrape it or automate activity, and can restrict accounts. [LinkedIn](https://www.linkedin.com/help/linkedin/answer/a1341387) | B | Never automates LinkedIn. Uses its own alerts and what the person pastes |
| N5 | Greenhouse, Lever, Ashby, Recruitee, SmartRecruiters and Personio publish employers' open roles in feeds that need no login. [Greenhouse](https://developers.greenhouse.io/job-board.html), [Lever](https://github.com/lever/postings-api), [SmartRecruiters](https://developers.smartrecruiters.com/docs/posting-api), [Personio](https://developer.personio.de/reference/get_xml) | B. Formats can change | `fetch_boards.py` reads these directly |
| N6 | Signs of a fake job: unsolicited offers, pay too good to be true, pressure, requests for money or bank details. Real employers never charge you. [EURES](https://eures.europa.eu/how-spot-and-avoid-fake-jobs-abroad-2026-12-18_en), [FTC](https://consumer.ftc.gov/node/88591) | B | Screens every new listing |

## Interviews and offers

| ID | Finding | Trust and limits | What the pack does |
|---|---|---|---|
| I1 | Structured interviews are the best single predictor of job performance among common methods; unstructured ones are far weaker, and years of experience predict very little. [Sackett et al. 2022](https://ink.library.smu.edu.sg/lkcsb_research/6894) | A | Prepares for scored, same-for-everyone questions |
| I2 | Google describes grading answers against written rubrics, from poor to excellent, on qualities set in advance. [re:Work](https://rework.withgoogle.com/intl/en/guides/a-guide-to-structured-interviewing-for-better-hiring-practices) | B | Mock answers are graded the same way |
| I3 | Recruiters who suspected exaggeration named mechanical answers (69%), contradictions with the CV (65%) and thin detail (51%). [Robert Half, Brazil](https://www.ynetnews.com/business/article/ry9a6x3s11x) | C. 774 professionals, one country | Every CV line must survive three follow-up questions |
| O1 | Field experiments with over 3,100 US tech jobseekers found that better information changes whether people negotiate. [Cullen et al.](https://marketing.wharton.upenn.edu/wp-content/uploads/2025/10/Negotiations_WP.pdf) | B. US technology jobs | Gathers pay data before any number is said |
| O2 | Employers recalled withdrawing about 6% of offers, often because the candidate was rude. [Harvard PON](https://www.pon.harvard.edu/daily/salary-negotiations/should-you-negotiate-a-job-offer) | C. Recall by about 1,500 employers | Polite, reasoned requests; states the small risk |
| O3 | Going first helps on average (90 studies), but very ambitious first offers cause more breakdowns and leave the other side unhappy. [Petrowsky et al. 2025](https://ink.library.smu.edu.sg/lkcsb_research/7752) | A. Negotiation in general, not only pay | High but defensible opening figure |

## Rules in Europe (changing: check again before relying on them)

| ID | Position on 25 December 2026 | What the pack does |
|---|---|---|
| R1 | The EU pay transparency directive gives applicants the pay range before they negotiate and bans questions on past pay. Countries are late: the Netherlands [aims for 1 July 2027](https://www.lexology.com/library/detail.aspx?g=c26aae83-acf0-42aa-a547-594f24626517) and Spain [adopted its rules in November 2026](https://www.lexology.com/library/detail.aspx?g=b74cf4a8-8209-4c7f-8c37-144bf53fbe37) | Looks up the country's status, then suggests asking for the range |
| R2 | EU duties for employers using AI to screen people [start on 2 December 2027](https://www.sparagus.be/blog/eu-ai-act-recruitment-high-risk-december-2027). GDPR rights already apply | Can draft a request for your data after a rejection |
| R3 | In the Netherlands, rejected applicants' data is normally [deleted within 4 weeks](https://www.salarisvanmorgen.nl/?p=22172) unless they agree to longer | Requests for feedback or notes go out quickly |

## Claims this pack does not rely on

No sound source was found while building it, so do not repeat these as facts:
"75% rejected by robots", "recruiters spend exactly 6 (or 7.4) seconds", "a CV must
be one page", "a match score of 80% gets you through", "women apply only at 100%".
