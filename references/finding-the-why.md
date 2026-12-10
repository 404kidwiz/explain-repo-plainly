# Finding the "why"

The reasons behind a design are rarely written in one place. Look in these
places, roughly from most to least reliable.

| Source | What to look for | Usual label |
|---|---|---|
| Decision records (`docs/adr/`, `decisions/`, `DESIGN.md`) | "We decided X because Y" | Stated |
| README / product docs / PROJECT_SUMMARY / AGENTS / CLAUDE files | goals, constraints, "we use X so that..." | Stated |
| Commit messages | `git log --grep='because\|instead\|switch\|replace\|migrat\|remove\|revert' -i --oneline` | Stated (if the message gives the reason) or Strongly implied |
| Code comments | `// we do X because`, `HACK`, `TODO`, `FIXME`, `NOTE`, `workaround` | Stated / Strongly implied |
| History shape | a dependency added then removed; a file rewritten; a folder renamed | Strongly implied (describe the evidence) |
| Config & deploy files | host choice (Vercel, Railway, Fly), serverless vs long-running, cron jobs, regions | Strongly implied for *what*; often a guess for *why* |
| Dependencies | a heavy framework vs a tiny one; a managed service vs self-hosted | Educated guess unless docs say |
| Common practice | "teams usually do X because..." | Educated guess, and say so |

## Useful commands (read-only)

```bash
git log --oneline | head -200                        # overall story
git log --diff-filter=A --format='%ad %s' --date=short -- <path> | tail -1   # when a part first appeared
git log -i --grep='because\|instead\|switch\|migrat\|replace' --format='%h %ad %s' --date=short
git log --format='%ad' --date=short | sort | uniq -c | sort -k2 | head -3    # project start
grep -rn -i 'because\|workaround\|hack\|todo\|fixme' --include='*.{ts,tsx,js,py,go,rs}' . | head -50
```

Only run git commands that read. No checkout, reset, stash or pull.

## Turning a reason into reader language

Map every reason to what it gains, and name the cost:

| Engineering reason | Reader language | Typical cost |
|---|---|---|
| managed service / SaaS | "rented instead of built, so it works on day one and someone else keeps it running" | monthly fees; depends on that company |
| serverless / hosted platform | "the hosting company handles the servers and scales up automatically" | less control; can get pricey at volume |
| monolith | "one program, so it's simpler to build and change while the team is small" | harder to split work across big teams later |
| separate services | "split into separate programs so one part can fail or change without taking down the rest" | more moving parts to watch |
| background jobs / queue | "slow work happens behind the scenes so the person isn't kept waiting" | results arrive a moment later; another thing to monitor |
| cache | "keeps a ready copy of frequent answers so it's faster and cheaper" | the copy can briefly be out of date |
| typed language (TypeScript, etc.) | "catches many mistakes before the software ever runs" | a bit more up-front work |
| tests / CI | "every change is checked automatically before it goes live" | slower to ship small changes |
| feature flags / config | "behavior can be switched without rewriting code" | more settings to keep track of |

## Honesty rules

- Say what the evidence is, not just the label: "Strongly implied: the
  project switched from OpenAI to a local model in March, in a commit titled
  'cut API costs'."
- Don't promote a guess to a fact because it sounds right.
- "The repo doesn't say why" is a valid and useful answer.
- If docs and code disagree (README says Postgres, code uses SQLite), trust
  the code for *what is*, mention the docs for *what was intended*, and flag
  the mismatch.
