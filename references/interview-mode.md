# Interview mode: prep a builder to explain their own project

Use this when the person who built the repo (often with AI coding agents)
needs to explain it in a recruiter screen or a technical interview. The reader
is now **the speaker**. The output is a prep pack they study and rehearse, not
a document they hand over.

## What's different from the default guide

| | Default guide | Interview prep pack |
|---|---|---|
| Who reads it | a non-technical person | the builder, then they speak it aloud |
| Technical terms | avoided or translated | **used**, because interviewers expect them, each defined in a "know it cold" list |
| Structure | parts + one analogy world | **layers** → components → connections → data → trade-offs |
| Analogy | one world, used throughout | one or two at most, only to open the recruiter pitch |
| "Why" | labelled reasons | labelled reasons **plus alternatives and what changes at scale** |
| Extras | retelling help | talk tracks, a whiteboard diagram, a question bank, an honest "how I used AI" story |
| Checker targets | grade ≤ 9, jargon defined, word budget | apply grade and jargon checks to the **recruiter pitch only**; the rest is technical on purpose |

## How interviewers actually judge AI-built projects

Interviewers increasingly accept AI-assisted work. What they score is
judgment, verification and ownership, not whether AI was used. A strong
candidate can (a) explain every major component and why it exists, (b) defend
the important code under questioning, even the lines an agent wrote,
(c) describe concrete times they caught and fixed an agent's mistake, and
(d) say what they would change. "I used Claude to generate the first version,
then reviewed it and caught three problems..." beats "I used AI". Being vague
or evasive about AI use is a red flag. Pretending they hand-wrote everything
is worse, because it collapses under one follow-up question.

So the pack's job is to make the builder **genuinely understand** their
system, and to give them honest language for their role.

## Investigation additions

On top of the normal investigation (intent, shape, entry points, history,
freshness):

1. **Map the layers that actually exist.** Use this checklist and drop any
   layer the repo doesn't have. Don't invent a layer to complete the picture.
   - Client / presentation (web UI, mobile, CLI, browser extension)
   - Edge / API (routes, webhooks, auth middleware, rate limiting)
   - Application / business logic (domain rules, orchestration, state machines)
   - Integrations (third-party APIs, AI models, payment, messaging)
   - Data / persistence (database, schema, caches, files, queues)
   - Infrastructure / deployment (hosting, containers, CI/CD, cron, regions)
   - Cross-cutting (auth, observability/logging, testing, security, config)
2. **Data model.** Find the main entities and relationships from migrations,
   ORM models or SQL. Note which component owns writes to each.
3. **Two request lifecycles.** One happy path in full detail, using real
   component names, protocols and the files involved. One failure path: what
   happens when the most important dependency is down. Trace both in the code
   (the "is it actually live?" rule applies with extra force here, because an
   interviewer can ask to see the code).
4. **Verification stories from history.** Search the git log for bugs found
   and fixed, reverts, regressions, migrations, security fixes and "why didn't
   this work" moments:
   `git log -i --grep='fix\|bug\|revert\|regression\|security\|broke\|race\|leak' --format='%h %ad %s' --date=short | head -60`.
   These become the builder's "I caught this" stories. **You can't tell from
   git whether the human or an agent noticed the problem**, so present each as
   "this happened in the project. If you were the one who caught or decided
   this, here's how to tell it." Never assert that they did.
5. **Code to know line by line.** Pick and rank at most 3 files or functions an
   interviewer is most likely to ask them to walk through: the core business
   rule, the trickiest integration, the main data write. Give paths and line
   ranges.
6. **Honest numbers only.** Pull real figures (tests, commits, files,
   languages, measured latency, users) from the repo. Never invent traffic,
   users, revenue or performance numbers. An interviewer will ask "how did you
   measure that?"

## Prep pack template

Save as `<repo-name>-interview-prep.md`. Aim for 2,500 to 4,000 words. It's a
study document, so completeness beats brevity, but every section must earn its
place.

```markdown
# <Project>: interview prep pack

> For: <the builder>, preparing for <recruiter screen / technical interview /
> both>. Based on the code as of <date / commit>. Decisions marked
> "confirm" are inferred from the code. Only claim them as yours if they were.

## The 30-second pitch (recruiter screen)
Plain language, 3 to 5 sentences: what it is, who it's for, the hardest
problem it solves, and one honest result in everyday words (e.g. "it has
over 250 automated checks", "it's live and taking calls"). No language or
framework names here; they belong in the 2-minute walkthrough. Grade 9 or below.

## The 2-minute walkthrough
A spoken paragraph a technical interviewer would hear first: layers top to
bottom, the main request flow, the most interesting design decision, and
your role. First person, natural speech.

## Architecture by layer
One table: Layer | Components (real names) | What it does | Key files.
Then one Mermaid diagram, layered top to bottom, 5 to 9 boxes.

## The whiteboard version
The same picture reduced to what they can redraw from memory in 60 seconds:
at most 7 boxes, labelled arrows. Then the order to draw it in, and what to
say while drawing.

## How the pieces connect
For each important connection: who calls whom, how (HTTP, WebSocket, SQL,
queue, webhook, SDK), sync or async, what data moves, and what happens if it
fails.

## Follow a request end to end
Happy path, numbered, with component, protocol and file at each step.
Then the failure path.

## Data model
Main entities, key fields, relationships, which component writes each one.
A small Mermaid ER diagram if there are more than 3 entities.

## Design decisions and trade-offs
Per decision (4 to 7). Fill every slot; an empty slot is the one the
interviewer asks about:
- **Decision:** ...
- **Why:** labelled Stated / Strongly implied / Educated guess (with evidence)
- **Alternatives:** what else would work, and why this was chosen over it
- **Cost:** the honest downside
- **At 10× or 100×:** what would break first and what you'd change
- **Yours?** confirm / stated as your decision in the docs

## Weak spots and what I'd do next
Real limits, known bugs, missing tests, scaling ceilings, security gaps,
found by reading the code. Interviewers respect candidates who know their
system's weaknesses. Phrase each as "the problem, why it matters, what I'd
do". Only material problems.

## How I built it with AI (honest version)
- A short script for "Did you use AI?": what the agents did, what the
  builder did (direction, architecture choices, review, testing, debugging),
  and how output was verified. Leave clearly marked blanks for facts only
  the builder knows.
- 2 to 4 verification stories from the history (see investigation step 4),
  each as situation, what went wrong, how it was caught, what changed,
  framed as "if this was you".
- The files to know line by line (investigation step 5), with one sentence
  on what to be able to explain in each.

## Questions you'll likely get, with strong answers
8 to 15 questions across: architecture ("why separate X and Y?"), data
("what happens on concurrent writes?"), failure ("what if <dependency> is
down?"), scale ("10× traffic?"), security ("how do you handle secrets /
auth?"), testing ("how do you know it works?"), process ("how did you use
AI?"), and "what would you change?". Each answer is grounded in the code with
a file reference, and says "the repo doesn't show this" where true.
Put the answer in <details> so they can self-quiz.

## Know it cold
Every technical term used above, with a one-line definition and where it
appears in this project. These are terms an interviewer may use back at them.

## Practice drills
- Say the 30-second pitch aloud, then the 2-minute walkthrough. Time both.
- Redraw the whiteboard diagram from memory and explain each arrow.
- Answer three questions from the bank without looking, then check.
- Open each "know line by line" file and explain it out loud without notes.
```

## Rules specific to interview mode

- **Write talk tracks in first person, in natural speech.** These are things
  to say, not read. Short sentences. No marketing adjectives.
- **Every first-person activity claim is either evidenced or marked.** In
  talk tracks and the AI script, "I dogfooded it on eight agents" or "I ran
  the model comparison" is a claim about what the builder did. Keep it only
  if the repo shows it, and cite where. Otherwise write
  `[confirm: you dogfooded it across eight agents]`. In testing, an unmarked
  "I ran the comparison" turned out to be work six agents did, which is
  exactly the line a skeptical interviewer pulls on.
- **Complete every decision.** Each design decision has all four parts: why,
  alternative, cost, and what changes at 10× or larger scale. If scale
  genuinely doesn't matter for one, say why in a sentence. Don't drop the
  field.
- **Every trace step names a component, a mechanism and a file.** A step
  without a file ("the hint is shown") is the one an interviewer asks about.
- **Rank the line-by-line files and stop at 3.** The builder has limited prep
  time. Put the most likely target first.
- **Keep the recruiter pitch free of stack names and raw metrics.** Recruiters
  remember outcomes. Say "it picks the right instruction file about 9 times in
  10 on a fixed test set" rather than "92% top-1 on a 62-prompt eval", and keep
  language and framework names for the 2-minute walkthrough.
- **When sources disagree, the code wins.** If a doc says "90 days" and the
  cron deletes at 30, use the code's figure and note the mismatch ("the
  privacy page says 90; the code does 30, so fix one"). Between two docs, use
  the most recent and cite the other. Interviewers read the code, not the
  README.
- **Watch ownership verbs, not just activity claims.** "Finalizing is where I
  put the hard rules" claims a design decision. In talk tracks, prefer "the
  system puts the hard rules in finalizing", or tag it `[confirm: your call]`.
- **The glossary covers every term the pack uses.** After the final edit,
  scan the pack for protocols, libraries, vendors and acronyms (WebSocket,
  webhook, HMAC, KYC, Redis, fuse.js...) and make sure each has a line.
- **Name in-process state as a scale risk.** In-memory maps, subscriber
  lists, caches and timers that live in one server process stop working
  once there are two instances. Find them and put them in "At 10×" and
  weak spots; interviewers love this question.
- **Count what you drew.** Headings like "six boxes" or "three layers" must
  match the diagram after your final edit.
- **Never coach a false claim.** Don't write lines that say or imply they
  hand-wrote code, measured something unmeasured, or had users the repo
  doesn't show. Where only they know (team size, their exact role, users),
  leave a marked blank: `[fill in: ...]`.
- **"Confirm" every inferred decision.** Code shows what was chosen, not who
  chose it. Mark inferred decisions so the builder only claims what was theirs.
- **Prefer depth on fewer things.** An interviewer drills into one area. Being
  able to defend 3 decisions deeply beats a shallow list of 12.
- **Surface defects as prep, not as a confession list.** A known bug the
  builder can explain and has a plan for is a strong answer. Put
  "fix before the interview" items first in owner notes, as in the default mode.
- **Translate the "why" for both audiences.** Recruiter: the outcome it buys.
  Engineer: the mechanism, the alternative and the trade-off.
