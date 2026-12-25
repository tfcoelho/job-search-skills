# Job Search Skills

A pack of ten skills for Claude. It covers the whole path from "what should I aim for" to
"should I take this offer".

![A CV scored against a vacancy](docs/dashboard.png)

Most CV tools count matching keywords. This pack scores each requirement twice: what your
**CV shows**, and what **you have**. In the example above, the CV shows 30 out of 100 and
the person has at least 80. That gap can be fixed this evening. A gap in the person
cannot, and it helps to know which one you are looking at.

## What is in it

| Skill | What you get |
|---|---|
| `job-search` | Where to start, a full application run, a weekly plan |
| `job-search-profile` | An interview that turns your experience into a bank of facts |
| `job-search-scout` | Open jobs by field and place, checked and ranked, weekly if you like |
| `job-search-score` | Your CV against a vacancy: fit, level, line by line, in a dashboard |
| `job-search-tailor` | A CV fitted to the vacancy, as clean Word and PDF files |
| `job-search-letter` | Letters and form answers that sound like you |
| `job-search-linkedin` | A profile that gets found, and messages to the right people |
| `job-search-interview` | Likely questions, your stories, graded mock interviews |
| `job-search-review` | Where your applications stall, and one thing to change |
| `job-search-offer` | Pay research, offers side by side, a polite negotiation |

Two agents check the result: `cold-reader` sees only the CV and the vacancy, as a
recruiter would. `claim-checker` looks for overstatement.

## What makes it different

- **It starts from the employer's scorecard**, rebuilt from the advert, before it looks at your CV.
- **Nothing is invented.** Each line points to a fact you confirmed. A script stops any
  number that is not in those facts, and flags "led" where you said "contributed".
- **Sources are graded.** [evidence.md](shared/evidence.md) separates experiments from
  surveys and folklore, and lists popular claims that did not hold up.
- **It will tell you not to apply.**
- **It does not automate LinkedIn, hide keywords in white text, or send anything for you.**

## Install in Claude Code

Pick **one** of these ways. Using two gives you every skill twice.

### A. Everything, from inside Claude Code

```
/plugin marketplace add tfcoelho/job-search-skills
/plugin install job-search-skills@job-search-skills
```

This brings all ten skills and both agents. Their names start with the pack's name, for
example `/job-search-skills:job-search-score`.

### B. Only the skills you want

Download the repository once:

```bash
git clone https://github.com/tfcoelho/job-search-skills.git
cd job-search-skills
```

No git? Use **Code > Download ZIP** on the GitHub page and unzip it. Then run the line for
each skill you want:

| Skill | Command |
|---|---|
| Start here, plans the rest | `python install.py job-search` |
| Fact bank about you | `python install.py job-search-profile` |
| Finding jobs | `python install.py job-search-scout` |
| CV score and dashboard | `python install.py job-search-score` |
| Tailored CV | `python install.py job-search-tailor` |
| Letters and form answers | `python install.py job-search-letter` |
| LinkedIn and contacts | `python install.py job-search-linkedin` |
| Interview practice | `python install.py job-search-interview` |
| Learning from rejections | `python install.py job-search-review` |
| Offers and pay | `python install.py job-search-offer` |
| **All ten, plus both agents** | `python install.py --all` |

On macOS and Linux the command may be `python3`. You can name several skills in one line.
They go into `.claude/skills/` in your home folder, so every project can use them. Add
`--project path/to/folder` to install for one project only.

### C. By hand, without Python

Copy a folder from `skills/` into `.claude/skills/` in your home folder (on Windows,
`C:\Users\YOU\.claude\skills\`). To add the agents, copy the files in `agents/` into
`.claude/agents/`.

### Check that it worked

Start a new session and type `/skills`. Then try: *"Here is my CV and a vacancy. How good
is my CV for this?"*

### Update or remove

- **A**: `/plugin marketplace update job-search-skills`, or `/plugin uninstall job-search-skills@job-search-skills`.
- **B**: `git pull`, then the same command with `--force`. This replaces your copy, including
  any edits you made to it. To remove a skill, delete its folder from `.claude/skills/`.

## Install in the Claude app

Download the file you want from [`dist/`](dist) and upload it as a skill in Claude. Skills
saved to your Claude account also load in Claude Code when you sign in with that account
([how that works](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).

## What the scripts need

Python 3.11 or later. Building Word files also needs `pip install python-docx`. Making PDFs
needs LibreOffice, and reading them needs poppler or `pip install pypdf`. Without Python the
skills still work, and Claude makes the checks by hand.

## Try it

> Here is my CV and a vacancy. How good is my CV for this?

> Interview me and build my profile.

> Find research engineer jobs in Utrecht or Copenhagen, and check again every Monday.

> I had twelve applications and one interview. What is going wrong?

A complete fictional example is in [examples/maya](examples/maya).

## Limits

- The score is a structured opinion. It is not a chance of being hired, and its cut-offs
  have not been tested against real hiring results.
- Job boards and laws change. Evidence was checked on 25 December 2026.
- Not legal, tax or financial advice.
- Your job-search folder holds personal data. `.gitignore` excludes it; keep it that way.

## Contribute

Edit shared files in `shared/`, run `python tools/build.py --package`, then
`python -m unittest discover tests`. New evidence needs a link, a trust level and its limits.

MIT licence.
