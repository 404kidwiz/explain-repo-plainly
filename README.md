# explain-repo-plainly

An agent skill that reads a codebase and explains it so a person can understand it **and retell it**: what the software does, its main parts or layers, how they connect, one real request traced from start to finish, and why it was probably built this way. Each reason is labelled with how sure the explanation is.

It works in two modes.

| Mode | Who it's for | What you get |
|---|---|---|
| **Plain-English guide** | Someone non-technical: an investor, a co-founder, a parent, a client | A short guide using one everyday comparison (a restaurant, a post office...) and a few defined terms, plus help for retelling it to someone else |
| **Interview prep pack** | The person who built the project, often with AI coding agents, getting ready for a recruiter screen or a technical interview | A 30-second pitch, a 2-minute walkthrough, the architecture by layer, a whiteboard diagram of 7 boxes or fewer, how the pieces connect, design trade-offs, likely questions with answers, and an honest way to talk about building it with AI |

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
evals/                        # test cases (see below)
```

## How it was tested

Each test case ran twice on the same prompt: once with the skill and once without it. Graders scored each output against 15 written checks.

| Test | With the skill | Without |
|---|---|---|
| Plain-English guide, 3 cases (iteration 2) | 15/15 on each | 7 to 9 of 15 |
| Interview prep, 2 cases (iteration 3) | 14/15 on each | 5/15 and 3/15 |

Both interview misses were design decisions missing a "what changes at 10× scale" line. The interview reference was tightened afterwards, and that change hasn't been re-tested yet.

The cases in `evals/` use the folder format that `claude plugin eval` reads. They point at the author's own projects (`~/Projects/...`), so to run them yourself, change each `prompt.md` to point at a repo you have.

## License

MIT
