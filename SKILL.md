---
name: explain-repo-plainly
description: >
  Explain a codebase so a person can understand it and retell it: what the
  software does, its main parts or layers, how they connect, one real request
  traced end to end, and why it was likely built this way (with honest
  confidence levels). Two modes. (1) A plain-English guide for non-technical
  readers: use when someone wants a repo, app or system explained "in layman's
  terms", "for a non-technical person", "for my cofounder / investor / client /
  boss / family", or wants handover notes for non-engineers. (2) An interview
  prep pack for the person who built it (including projects built with AI
  coding agents): use when someone needs to explain or defend their own
  project in a recruiter screen, technical interview or system design
  discussion, e.g. "help me explain my project in an interview", "prep me to
  walk an interviewer through this repo", "I built this with Claude and need to
  explain the architecture". Not for code review, API reference docs, or
  general job-search coaching.
---

# Explain a repo plainly

(In interview mode the reader is the builder, who will speak it to an
interviewer. See step 1. Everything below about honesty and evidence applies
even more strictly there, because an interviewer can ask to see the code.)

By default the reader is a smart adult who does not write code: a founder, investor,
client, manager, relative or new non-engineering teammate. After reading, they
should be able to (1) say in one breath what the software does, (2) name its
main parts and what each is responsible for, (3) follow what happens when
someone uses it, (4) give the reasons behind the big choices, and (5) explain
all of that to someone else. That last one is the real test. The guide exists
so it can be passed along, so it has to survive being retold by a
non-engineer without turning into nonsense.

Two failures matter most. A **jargon leak** makes the reader feel stupid and
stop reading. A **confident invention** (a made-up reason, a component that
doesn't exist) is worse, because the reader will repeat it to others with your
authority behind it. Everything below is designed to prevent those two.

## Workflow

### 1. Fix the scope and the reader

Infer from the request: which repo (or which part), who will read it, and what
they need it for (pitch, handover, deciding whether to fund or hire, curiosity).
That purpose decides what to emphasize *and how long the guide is*. Ask one
short question only if the reader or the repo is genuinely unclear. Otherwise
state your assumption in the document's opening note and carry on.

| Reader | What they care about | Guide body length (excluding the "For engineers" appendix) | Include "Limits" section? |
|---|---|---|---|
| Family, friends, curious outsiders | "so what does it do, and how does it work" | 600 to 1,200 words | Only if it affects them; otherwise skip |
| Cofounder, manager, client, new non-engineer teammate | who does what, what's fragile, what it costs | 1,200 to 2,200 words | Yes |
| Investor, board, acquirer | what's hard to copy, what's risky, what's proven vs planned | 1,500 to 2,500 words | Yes, and be precise |
| **The builder, preparing for a recruiter screen or technical interview** | being able to explain and defend the system aloud | 2,500 to 4,000 words | Yes, as "weak spots and what I'd do next" |

**Interview mode.** If the person asking built the project and needs to
explain it to a recruiter or interviewer, read `references/interview-mode.md`
now and follow it. The investigation, evidence labels and "is it actually
live?" checks below still apply in full. The output, structure and writing
rules come from that file: technical terms are used and defined rather than
avoided, the system is organized by layers, and the pack includes talk
tracks, a whiteboard diagram, a question bank and an honest account of how AI
was used. Steps 3 and 4 below (parts and analogy world) are replaced by its
layer mapping.

Treat the top of each range as a ceiling and aim for roughly 80 to 90% of it.
Drafts that fill the budget exactly tend to be padded. Length matters because
a guide nobody finishes explains nothing, and a guide meant to be forwarded is
read by people with even less patience than the first reader.

For family and curious readers, keep the tone conversational. Swap the formal
"How we know: Stated" lines for natural phrasing ("the project notes say...",
"my best guess is..."), and put the "For engineers" table in your reply
instead of the guide. The honesty stays. Only the form gets lighter. When you have more true things to say than the budget allows,
keep the ones this reader needs and move the rest to the appendix or drop them.

### 2. Investigate before writing anything

Read in this order. It moves from intent to structure to evidence, so you
understand the purpose before you're lost in files:

1. **Intent:** README, PRODUCT/PROJECT_SUMMARY/AGENTS/CLAUDE files, `docs/`,
   landing-page copy, marketing folders. These say what the authors think they
   built and for whom.
2. **Shape:** the top-level folder tree (two levels), package manifests
   (`package.json`, `pyproject.toml`, etc.), deploy config (Dockerfile,
   `vercel.json`, `railway.toml`, CI workflows), and `.env.example`. External
   services named in env vars and dependencies (Stripe, Twilio, OpenAI,
   Postgres) are the system's outside partners.
3. **Entry points:** where a user or another program first touches the code.
   This means server routes, CLI commands, page routes, scheduled jobs or
   exported functions. Pick the **one journey** that best shows what the
   product is for and trace it end to end through the real code.
4. **History, for the "why":** `git log --oneline | head -200`, any commit
   messages that say "because/instead/switch/replace/migrate/remove", decision
   records (ADRs), TODO/FIXME/HACK comments, and changelogs. See
   `references/finding-the-why.md` for where reasons hide and how to grade them.
5. **Freshness:** status notes, summaries and READMEs go stale. Before stating
   a limit or an open item, check whether a newer commit, the changelog's
   unreleased section, or the code itself has already changed it. When code
   and notes disagree, the code wins for "what is", and the disagreement goes
   in your owner notes (step 6).

Keep a private evidence list as you go: each claim you plan to make and the
file (or commit) that supports it. Don't run the app, touch production, or
change the repo just to explain it. Reading is enough, and the repo isn't
yours to modify.

Large repos: don't try to read everything. Use the folder tree, manifests,
entry points and the one journey. Say plainly which areas you skimmed.

### 3. Choose the cast (the components)

Group the code by **responsibility**, not by folder. Use 4 to 7 parts, and
treat 7 as a ceiling, not a target. Fewer is better when it stays honest,
especially for casual readers. People hold about five things in mind. Folders are an engineer's filing
system; the reader needs roles ("the part that takes payments"). Fold plumbing
(config loaders, utilities, type definitions, build tooling) into the part it
serves, or mention it once as "supporting machinery". Treat outside services
(payment provider, AI model, database host) as separate characters. Readers
understand "we rent this from Stripe" instantly, and it's often the most
important architectural fact.

For each part, know: its plain name, its one-line job, what it receives, what
it hands on, and what it is *not* responsible for.

### 4. Pick one analogy world, and say where it breaks

Choose a single familiar setting that fits *this* system's shape (a
restaurant, a post office, a library, a shop with a warehouse, a switchboard)
and map every part onto it. One consistent world beats a new metaphor per
paragraph. Mixed metaphors make readers rebuild the picture each time and
remember none of it. Pick the world from how the system actually behaves (does
it take orders? store things? route messages? watch and alert?). Don't pick it
from the product's branding. `references/analogy-bank.md` has tested mappings.

Every analogy breaks somewhere. Add one sentence per important break ("unlike
a real waiter, this one can serve ten thousand tables at once"). That keeps the
reader from drawing wrong conclusions, and it's often where the interesting
engineering is.

### 5. Work out the "why", with honest labels

For each major choice (the shape of the system, key outside services, the
language or framework when it matters to the reader, anything unusual), give
the reason and label how you know it:

- **Stated:** the authors say so in docs, commit messages or comments. Cite it,
  and say only what the source says. If you add your own reading on top
  ("which suits customers who..."), that addition is inferred, so label it
  separately or cut it. A guess under a "Stated" label is worse than an
  honest guess, because it borrows the source's authority.
- **Strongly implied:** the evidence points one way (e.g. a migration commit
  from X to Y after a cost-related issue). Say what the evidence is.
- **Educated guess:** a common reason teams make this choice, with no
  repo-specific evidence. Say so in those words.

Translate each reason into what it buys: time, money, safety, reliability,
simplicity, or flexibility. Also name what it costs. Every real decision has a
downside, and stating it makes the explanation believable. If you can't find a
reason and can't make a fair guess, write "the repo doesn't say why". That
sentence is useful information, not a failure.

### 6. Write two things: the guide, and notes for the owner

**The guide** is for the reader. Follow `references/guide-template.md`. It's
layered so a reader can stop at any depth and still leave with something true:
a 30-second version (5 sentences at most), then the parts, then the journey,
then the reasons, then retelling help. Default output is one markdown file
named `<repo-name>-explained.md`, saved where the user asks (otherwise the
current working directory, never inside the repo being explained unless
asked). Diagrams are Mermaid with plain-English labels, small enough to read on
a phone.

**Owner notes** are for the person who asked, in your reply, not in the guide.
Reading a whole repo carefully surfaces things the owner will want to know but
the reader doesn't need: docs that contradict the code, stale READMEs, a secret
or key written to logs, a missing backup, personal details that shouldn't be
forwarded. Put these in the reply as a short list. Material business risks
(an investor would want to know that payouts are manual) still belong in the
guide's "Limits" section. Repo housekeeping (the README's price is out of date)
belongs in owner notes.

If you find a defect that undercuts the reader's purpose (a bug that breaks
the thing being pitched, a security hole, a privacy leak in a file the reader
will see), put it **first** in owner notes as "fix or verify before you send
this". Give the file and line. The owner would rather fix it than present it.

### 7. Check it before handing it over

1. Run `python3 scripts/plain_check.py <guide.md>` (path relative to this
   skill). It reports reading grade, body word count, the 30-second version's
   sentence count, long sentences, and technical terms used without a
   definition. Aim for grade 9 or below, a word count inside the reader's
   budget, and 5 sentences or fewer in the 30-second version. For flagged
   terms, prefer rewording the sentence to use a plain word. Add the term to
   the word list only when the reader genuinely needs it. Don't bolt
   bracketed definitions onto sentences just to quiet the checker, because
   that makes the prose worse. The checker is a guide, not a judge. Run it
   again after your final edit and quote those numbers in your reply, not a
   remembered or rounded one.
2. **Accuracy pass:** reread each factual sentence against your evidence list.
   Delete or relabel anything you can't point to a file or commit for. Then
   do a **"is it actually live?" pass** on every feature named in the journey,
   the parts list and any backup/fallback list. Code that exists isn't the
   same as code that runs. Check that each feature is actually called from
   somewhere (search for its call sites), isn't switched off by a setting or
   flag, isn't a stub (comments like "stub", "placeholder", "not implemented",
   "intentionally not called", or a body that does nothing), and wasn't
   removed or disabled later (`git log -S '<name>' --oneline`). A feature
   that's present but off is described as "built but switched off" or "planned",
   never as something that happens. Give claims about what happens when
   something fails ("the caller hears an apology") the same check. Trace the
   failure path in the code rather than assuming the polite version. This
   matters most for investor and client readers, where an overclaim does real
   damage.
3. **Retell test:** read only the 30-second version and the parts list, as if
   you'd never seen the code. Could you explain the product to a friend? If a
   sentence only makes sense once you've seen the code, rewrite it.
4. If subagents are available and the stakes are high (investor, client,
   board), give a fresh subagent only the guide and ask it, playing a
   non-technical reader, to retell the system in five sentences and list
   anything confusing. Fix what it stumbles on.

Then reply with: where the file is, the one-sentence version, the analogy
world used, the checker's numbers, any important "the repo doesn't say"
gaps, and the owner notes from step 6. Write the reply from the finished
guide, not from memory of your plan. Counts and section names drift during
editing ("six decisions" when the guide ended with five).

## Writing rules

- **Plain words, real names in brackets.** Say "the part that remembers
  customers (engineers call it the database)". The reader understands, and can
  still talk to an engineer later. Define each necessary technical term once,
  then use that one name every time. Synonyms make readers think there are two
  things.
- **Concrete before abstract.** Start from what a person does ("you text the
  number") and follow it, rather than opening with layers and services.
- **Outcomes over mechanics.** "Payments go through Stripe, so card numbers
  never touch our servers, which removes a big security and legal burden"
  beats "uses Stripe Checkout with webhook reconciliation".
- **Short sentences.** About 15 to 20 words. One idea each.
- **Numbers that mean something.** "about 200 files, a small project" or "it
  answers in about a second" helps; "47 modules" doesn't.
- **No condescension.** Plain isn't babyish. Don't say "simply", "just", "easy",
  or "don't worry about this". Don't apologize for complexity. Explain it.
- **Be honest about state.** If something is unfinished, experimental, or not
  wired up, say so. Code in the repo isn't proof that a feature is live.
- **Say each thing once.** Repetition across sections is the main way these
  guides bloat. If a fact belongs to a part, say it there and refer back.

## Gotchas

- **Folder-tour syndrome.** Walking through directories one by one is a
  reference manual, not an explanation. Organize by roles and the journey.
- **Present isn't live.** The most common accuracy failure in testing: a
  guide described a pre-recorded greeting that had been removed months
  earlier, and a backup that was only a placeholder file. Detailed claims in
  the step-by-step journey are where this hides, because they come from
  reading code paths that look complete.
- **Inventing infrastructure.** Don't describe a queue, cache, load balancer or
  microservice the code doesn't have because "systems like this usually have
  one". A missing piece can be worth mentioning as a limitation.
- **Reason inflation.** "They chose TypeScript for type safety and
  scalability" sounds authoritative and is usually a guess. Label it.
- **Analogy drift.** Halfway through, the restaurant becomes a factory. Keep
  one world. Use a plain explanation for anything the world can't carry.
- **Secrets.** Never copy API keys, tokens, passwords, customer data or
  internal URLs from env files or configs into the guide. Name the service
  ("a Twilio account"), never the credential.
- **It will be forwarded.** Treat the guide as public to the reader's circle.
  Leave out home-folder paths, machine and host names, usernames, private
  notes and anything from outside the repo (your memory of the user, other
  projects). If a personal detail genuinely helps, keep it general and point
  it out in owner notes so the sender can decide.
- **The repo isn't the whole system.** Hosted dashboards, no-code tools or
  manual steps may sit outside the code. When the code hints at them (a webhook
  from somewhere, a "set this up in the console" note), mention them as outside
  pieces you couldn't inspect.
