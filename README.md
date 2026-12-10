# explain-repo-plainly

<p align="center"><img src="assets/hero-dashboard.jpg" alt="A SaaS analytics dashboard on a glass slab, with its API, application logic and database layers stacked beneath it in a dark hall, payment, email, AI and phone services linked at the side, and one amber beam tracing a request down to the database and back into a chart" width="820"></p>

An agent skill that reads a codebase and explains it so a person can understand it **and retell it**: what the software does, its main parts or layers, how they connect, one real request traced from start to finish, and why it was probably built this way. Each reason is labelled with how sure the explanation is.

<p align="center"><img src="assets/how-it-works.svg" alt="How it works, in three steps. 1, you give it: a repo (web, api, lib, db, docs and git history), built by you, a team or AI agents, and who it is for: an investor, a cofounder, your family or your interviewer. 2, it reads and checks: maps the parts and layers, follows one real request, checks what is actually live, labels every why as stated, strongly implied or educated guess, and checks the words. 3, you get: a plain-English guide built on one everyday comparison, or an interview prep pack with a pitch, walkthrough, layers, trade-offs, likely questions and an honest way to say you built it with AI." width="900"></p>

It works in two modes.

| Mode | Who it's for | What you get |
|---|---|---|
| **Plain-English guide** | Someone non-technical: an investor, a co-founder, a parent, a client | A short guide using one everyday comparison (a restaurant, a post office...) and a few defined terms, plus help for retelling it to someone else |
| **Interview prep pack** | The person who built the project, often with AI coding agents, getting ready for a recruiter screen or a technical interview | A 30-second pitch, a 2-minute walkthrough, the architecture by layer, a whiteboard diagram of 7 boxes or fewer, how the pieces connect, design trade-offs, likely questions with answers, and an honest way to talk about building it with AI |

<p align="center"><img src="assets/rosetta-repo.jpg" alt="A Rosetta Stone carved in three bands: code symbols at the top, five connected boxes in the middle, and a picture story at the bottom of a customer ordering, a cook cooking and a plate arriving" width="640"><br><em>One order, said three ways: as code, as a diagram, as a story anyone can retell.</em></p>

## Why the interview mode exists

More and more people ship real projects by directing AI coding agents. In an interview, what gets scored is judgment, checking the AI's work, and ownership. Whether AI was used matters much less. The risk is a candidate who can't explain their own system, or who claims work they didn't do and gets caught on a follow-up question.

So the prep pack:

- helps the builder **actually understand** each layer and connection, with file paths to study;
- marks anything only the builder knows as `[fill in: ...]` or `[confirm: ...]`, instead of scripting claims the repo can't back up;
- frames "a bug I caught" stories from the git history as "if you were the one who caught this, here's how to tell it", because git can't show whether a person or an agent spotted the problem;
- turns known weak spots into prepared answers rather than surprises.

## What it checks before handing anything over

- **Is it actually live?** Code that's present isn't necessarily running. Before describing a feature as working, it checks for stubs, removed features, features switched off by a flag, and fallback paths that are never wired up.
- **Honest reasons.** Each "why" is labelled *Stated* (the docs or commits say so), *Strongly implied*, or *Educated guess*.
- **Safe to forward.** No secrets, home-folder paths, hostnames, usernames or private notes in the guide. Anything the owner should fix goes in separate owner notes in the reply, not in the guide.
- **Readability.** `scripts/plain_check.py` reports reading grade, word count against a budget for the reader, long sentences, undefined jargon and condescending words.

## Install

Copy the folder into your agent's skills directory. For example, for Claude Code:

```bash
git clone https://github.com/404kidwiz/explain-repo-plainly ~/.claude/skills/explain-repo-plainly
```

Other agents that load `SKILL.md` folders (Codex, Cursor, Gemini CLI, OpenCode...) work the same way, using their own skills folder. You don't need to copy `evals/`.

Then ask in plain words, for example:

- "Explain the repo at ~/code/my-app in layman's terms for an investor."
- "Help me prep to explain this project in a technical interview. I built it mostly with Claude Code."

## The readability checker

```bash
python3 scripts/plain_check.py my-guide.md          # readable report
python3 scripts/plain_check.py my-guide.md --json   # for scripts
```

It uses only the Python 3.8+ standard library. It always exits 0, because it's advice for the writer rather than a gate.

## Layout

```
SKILL.md                      # the workflow the agent follows
references/
  guide-template.md           # structure of the plain-English guide
  interview-mode.md           # the interview prep pack and its rules
  finding-the-why.md          # where reasons come from, and how to label them
  analogy-bank.md             # comparison worlds, and where each one breaks
scripts/plain_check.py        # readability checker
assets/                       # README images (not needed to use the skill)
evals/                        # test cases (see below)
```

## How it was tested

Each test case ran the same prompt with and without the skill (or against an earlier version of it). Graders scored each output against 15 written checks and spot-checked its claims against the real repo.

| Round | What was compared | Result |
|---|---|---|
| 2 | Plain-English guide, 3 cases: skill vs no skill | 15/15 on each vs 7–9 of 15 |
| 3 | Interview prep, 2 cases: skill vs no skill | 14/15 on each vs 5/15 and 3/15 |
| 4 | Trimmed skill vs the pre-trim version, 3 cases | 42/45 vs 43/45 (one run each, so within noise) |
| 5 | Interview prep after fixes, 2 cases, stricter grader | 12/15 on each |

Round 5's grader also read for gaps by eye: glossary terms the checker doesn't list, and design decisions without a concrete "at 10×" answer. That makes it harsher than earlier rounds. Its findings went into the last edit of `references/interview-mode.md`, which hasn't been re-tested yet. The misses that remain are about wording: one confident first-person line in the AI script, thin scale answers, and missing glossary entries. In every round, the facts checked against the code held up.

**Triggering.** `evals/trigger-eval.json` has 20 realistic requests, 9 that should use the skill and 11 near-misses (code review, wiki docs, resumes, behavioural interviews...). In a clean Claude Code setup the skill never fired on a near-miss. It fired on only about 1 in 5 of the requests it should catch, because Claude often answers directly instead. No description change moved that much, so if you want the skill, ask for it by name.

The cases in `evals/` use the folder format that `claude plugin eval` reads. They point at the author's own projects (`~/Projects/...`), so to run them yourself, change each `prompt.md` to point at a repo you have.

## License

MIT
