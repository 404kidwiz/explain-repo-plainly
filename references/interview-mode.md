# Interview mode: prep a builder to explain their own project

Use this when the person who built the repo (often by directing AI coding
agents) needs to explain it in a recruiter screen or technical interview. The
reader is now **the speaker**. The output is a prep pack they study and
rehearse, not a document they hand over.

| | Default guide | Interview prep pack |
|---|---|---|
| Reader | a non-technical person | the builder, who then speaks it aloud |
| Technical terms | avoided or translated | **used**, because interviewers expect them, and each defined in "Know it cold" |
| Structure | parts + one analogy world | **layers** → components → connections → data → trade-offs |
| Analogy | one world throughout | at most one, only to open the recruiter pitch |
| Why | labelled reasons | labelled reasons **plus alternatives, cost and what changes at scale** |
| Checker | whole guide | grade and length on the pitch only; on the whole pack, its undefined-terms list becomes the glossary to-do list |

## What interviewers actually score

AI-assisted work is increasingly accepted. What gets scored is judgment,
verification and ownership. A strong candidate can explain every major
component and why it exists, defend the important code under questioning
(even lines an agent wrote), describe concrete times they caught an agent's
mistake, and say what they'd change. "I had Claude draft the first version,
reviewed it and caught three problems" beats "I used AI". Being vague about AI
is a red flag; pretending to have hand-written everything is worse, because it
collapses under one follow-up.

So the pack's job is to make the builder **genuinely understand** the system,
and to give them honest language for their role. The single most important
rule: **never script a claim the repo can't back up.** Code shows what was
built, not who decided it or did it. Anything only the builder knows becomes a
marked blank, `[fill in: your team size]` or `[confirm: you chose Postgres]`,
so they claim only what was theirs.

## Investigation additions

On top of the normal investigation:

1. **Map the layers that exist.** Drop any the repo doesn't have; never
   invent one to complete the picture.
   - Client / presentation (web, mobile, CLI, extension)
   - Edge / API (routes, webhooks, auth middleware, rate limits)
   - Application logic (domain rules, orchestration, state machines)
   - Integrations (third-party APIs, AI models, payments, messaging)
   - Data (database, schema, caches, files, queues)
   - Infrastructure (hosting, containers, CI/CD, cron, regions)
   - Cross-cutting (auth, logging, testing, security, config)
2. **Data model.** Main entities and relationships from migrations, ORM models
   or SQL, and which component writes each.
3. **Two lifecycles.** One happy path in full, with real component names,
   protocols and files. One failure path: what happens when the most important
   dependency is down, traced in the code, not assumed.
4. **Verification stories.** Search for fixes, reverts and regressions:
   `git log -i --grep='fix\|bug\|revert\|regression\|security\|broke\|race\|leak' --format='%h %ad %s' --date=short | head -60`.
   Git can't show whether a person or an agent noticed a problem, so frame each
   as "this happened in the project; if you were the one who caught it,
   here's how to tell it".
5. **Scale risks.** Look for state that lives inside one server process:
   in-memory maps, subscriber lists, caches, timers. They break once there are
   two instances, and "what happens at 10×?" is a favourite question.
6. **Honest numbers.** Tests, commits, files, measured latency: real figures
   only. Never invent users, traffic or revenue; expect "how did you measure
   that?". When a doc and the code disagree on a figure, the code wins, and
   say so ("the privacy page says 90 days; the code deletes at 30"). Dated
   notes change over time: for each flag or status, use the most recent
   entry, not an older blanket line like "all flags are off".

## Prep pack template

Save as `<repo-name>-interview-prep.md`, 2,500 to 4,000 words. It's a study
document, so completeness beats brevity, but every section must earn its place.

```markdown
# <Project>: interview prep pack

> For: <the builder>, preparing for <recruiter screen / technical interview>.
> Based on the code as of <date / commit>. "confirm" marks things inferred
> from the code: claim them only if they were yours.

## The 30-second pitch (recruiter screen)
3 to 5 plain sentences: what it is, who it's for, the hardest problem it
solves, one honest result in everyday words ("over 250 automated checks",
"it's live and taking calls"). No language or framework names and no raw
metrics: say "picks the right file about 9 times in 10", not "92% top-1".
Grade 9 or below. Its status words match the weak-spots section: if no
customer is live yet, the pitch says "built and tested, not live yet", not a
phrase a listener could hear as "in use". Put any [fill in] on its own
optional line after the pitch, so the spoken pitch stays at 5 sentences.

## The 2-minute walkthrough
What a technical interviewer hears first, in natural first-person speech:
layers top to bottom, the main request flow, the most interesting decision,
and your role (with [fill in] where only you know).

## Architecture by layer
Table: Layer | Components (real names) | What it does | Key files.
Then a Mermaid diagram, layered top to bottom, 5 to 9 boxes.

## The whiteboard version
At most 7 boxes with labelled arrows, redrawable from memory in 60 seconds,
plus the drawing order and what to say at each step. If a heading says "six
boxes", the diagram has six.

## How the pieces connect
A table, one row per important connection:
From → To | Mechanism (HTTP, WebSocket, SQL, queue, webhook, SDK) | Sync or async | What moves | If it fails | File.
Fill every cell; "sync or async" and "if it fails" are the follow-ups.

## Follow a request end to end
Happy path, numbered, ending at the result a person sees (the order on the
kitchen screen, the answer in the chat), not at the database write. Every step
names the component, the mechanism and the file or function; a step without
one is the one an interviewer asks about. Then the failure path.

## Data model
Entities, key fields, relationships, which component writes each. A small
Mermaid ER diagram if there are more than 3 entities.

## Design decisions and trade-offs
4 to 7 decisions, every slot filled (an empty slot is the one you'll be
asked about):
- **Decision**
- **Why:** Stated / Strongly implied / Educated guess, with evidence
- **Alternatives:** what else would work, and why this won
- **Cost:** the honest downside
- **At 10×:** the concrete thing that breaks, slows or gets expensive
  first (a number, a resource, a limit), and what you'd change. "No change",
  "that holds" and "scale doesn't matter" aren't answers; if users don't
  stress this decision, name what does (data size, team size, number of
  integrations) and what breaks then
- **Yours?** confirm, or "stated as yours in <doc>"

## Weak spots and what I'd do next
Real limits, known bugs, missing tests, scaling ceilings, security gaps, as
"the problem, why it matters, what I'd do". A known weakness with a plan is a
strong answer.

## How I built it with AI (honest version)
- A short script for "Did you use AI?": what agents did, what the builder did
  (direction, architecture, review, testing, debugging), how output was
  checked, with [fill in] blanks for what only they know.
- 2 to 4 verification stories from the history, each as situation, what went
  wrong, how it was caught, what changed, framed as "if this was you".
- The files to know line by line: at most 3, ranked by how likely an
  interviewer is to ask, with paths, line ranges and one sentence each on
  what to be able to explain.

## Questions you'll likely get
10 to 12, always including "why is X a separate piece?", "what did *you*
do?", "what would you change?" and one concurrency question (two things
updating the same record). Cover architecture, data, failure, scale,
security, testing and AI use. Each answer gives a real answer and cites a file
or function, adding "the repo doesn't show this" only for the part it can't
show. Put answers in <details> for self-quizzing.

## Know it cold
Every technical term the pack uses (protocols, libraries, vendors, acronyms,
patterns like "circuit breaker" or "multi-tenant"), each with a one-line
definition and where it appears in this project. A builder who didn't write
the code will be asked to define exactly these. Use this heading so the
checker treats it as the glossary.

## Practice drills
- Say the pitch, then the walkthrough, aloud. Time both.
- Redraw the whiteboard from memory and explain each arrow.
- Answer three questions without looking, then check.
- Open each "line by line" file and explain it aloud without notes.
```

## Before you hand it over

1. **Glossary gaps.** Run `plain_check.py` on the whole pack and add every
   term it lists to "Know it cold". Its list is short on purpose, so then go
   through the decisions, weak spots, connections and questions sections and
   list every technical noun yourself (databases, protocols, libraries,
   patterns like "connection pool" or "inverted index", acronyms like API,
   SQL, UUID). Each gets a line. The builder didn't write the code, so even
   basics like "repo" or "API" are cheap to define and costly to fumble.
2. **Spoken-claim sweep.** Read every sentence a builder would say aloud
   (pitch, walkthrough, whiteboard talk track, AI script, answers). Each "I
   ..." sentence about doing or deciding something needs a citation or a
   `[confirm]`/`[fill in]` marker. Each generalisation about process ("every
   fix came with a test", "real usage drove the changes") needs a commit or a
   count behind it, or goes. Lesson lines ("the thing I learned is...") are
   always `[fill in]`: only the builder knows what they learned. If the same
   claim is marked in one section, mark it everywhere it appears.
   AI co-author counts include every agent's trailer (Claude, Codex, Cursor,
   others), not just one.
3. **Line references.** Re-check each file:line right before you write it.
   Prefer a function name to an approximate (~) line.
4. **Recount.** Boxes, decisions, questions, blanks and figures, after the
   final edit. The reply reports what's in the file, counted, not recalled.

## Writing rules for the pack

- **Talk tracks are first person, natural speech**: short sentences, no
  marketing adjectives. They're for saying, not reading.
- **Watch every first-person claim.** "I dogfooded it on eight agents", "I ran
  the comparison" and "this is where I put the hard rules" are claims about
  what the builder did or decided. Keep one only if the repo shows it, and
  cite where; otherwise use neutral wording ("the system puts the hard rules
  in finalize") or mark it `[confirm: ...]`. In testing, an unmarked "I ran the
  comparison" turned out to be work six agents did.
- **Depth over breadth.** Interviewers drill into one area. Three decisions
  defended deeply beat a shallow list of twelve.
- **Translate the why for both audiences**: the outcome it buys for the
  recruiter, the mechanism, alternative and trade-off for the engineer.
- **Defects are prep, not confession.** Put "fix before the interview" items
  first in owner notes, as in the default mode.
