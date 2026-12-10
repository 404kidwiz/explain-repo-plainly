---
name: explain-repo-plainly
description: >
  Default skill for explaining a specific repo or app to a human. Use it
  whenever someone points at a codebase (a path, folder or project name) and
  asks what it does, what the parts or layers are, how they connect or why it
  was built that way, and the answer is for a person rather than for code
  work: themselves as a non-engineer, a cofounder, boss, ops staff, new owner,
  board, investors, clients or family. Also use it when people need to talk
  about their own project out loud, such as a recruiter screen, technical
  interview, system design round or pitch, even if they vibe-coded it or AI
  agents wrote most of it. Load it before opening any files. It adds checks
  that an improvised summary skips: claims backed by files, features
  confirmed live, honest "why" labels and a jargon check. Not for code
  review, READMEs or engineer docs, changelogs, resumes, or explaining
  general tech concepts.
---

# Explain a repo plainly

The reader should come away able to (1) say in one breath what the software
does, (2) name its main parts and what each is responsible for, (3) follow
what happens when someone uses it, (4) give the reasons behind the big
choices, and (5) explain all of that to someone else. The fifth is the real
test: the guide gets passed along, so it has to survive being retold by a
non-engineer.

Two failures matter most. A **jargon leak** makes the reader feel stupid and
stop reading. A **confident invention** (a made-up reason, a component or
feature that doesn't exist or doesn't run) is worse, because the reader
repeats it to others with your authority behind it. Most of this workflow
exists to prevent those two.

## 1. Fix the scope, the reader and the mode

From the request, infer which repo (or which part), who will read it, and
what for: a pitch, a handover, a funding or hiring decision, curiosity, an
interview. Ask one short question only if the reader or repo is genuinely
unclear; otherwise state your assumption in the opening note and carry on.

| Reader | What they care about | Body length (excl. engineers appendix) | "Limits" section |
|---|---|---|---|
| Family, friends, curious outsiders | what it does and roughly how | 600–1,200 words | only if it affects them |
| Cofounder, manager, client, non-engineer teammate | who does what, what's fragile, what it costs | 1,200–2,200 | yes |
| Investor, board, acquirer | what's hard to copy, what's risky, proven vs planned | 1,500–2,500 | yes, precisely |
| **The builder, prepping for a recruiter screen or technical interview** | explaining and defending it aloud | 2,500–4,000 | as "weak spots" |

Aim for 80–90% of the top of the range. Drafts that fill the budget exactly
are usually padded, and a guide nobody finishes explains nothing.

**Interview mode.** If the person asking built the project (often with AI
coding agents) and needs to explain it to a recruiter or interviewer, read
`references/interview-mode.md` now. Its layer mapping replaces steps 3 and
4, and its prep pack replaces the guide in step 6. Everything else here still
applies (owner notes, honest labels, the checks), more strictly, because an
interviewer can ask to see the code.

**Family readers.** Keep it conversational: swap "How we know: Stated" for
natural phrasing ("the project notes say...", "my best guess is...") and put
the engineers table in your reply rather than the guide. The honesty stays;
only the form gets lighter.

## 2. Investigate before writing

Read from intent to structure to evidence, so you know the purpose before
you're lost in files:

1. **Intent:** README, PROJECT_SUMMARY/AGENTS/CLAUDE files, `docs/`, landing
   copy. What the authors think they built, and for whom.
2. **Shape:** the folder tree (two levels), package manifests, deploy config
   (Dockerfile, `vercel.json`, CI workflows) and `.env.example`. Services named
   in env vars and dependencies (Stripe, Twilio, an AI model, Postgres) are the
   system's outside partners.
3. **Entry points and one journey:** routes, CLI commands, pages, scheduled
   jobs. Pick the one journey that best shows what the product is for and
   trace it through the real code.
4. **History, for the why:** `git log --oneline | head -200`, commits saying
   because/instead/switch/replace/remove, decision records, TODO/FIXME/HACK,
   changelogs. `references/finding-the-why.md` covers where reasons hide.
5. **Freshness:** notes and READMEs go stale. When code and docs disagree,
   the code wins for "what is", and the mismatch goes in owner notes.

Keep a private evidence list: each claim you plan to make and the file or
commit behind it. Only read: don't run the app, touch production or edit the
repo to explain it. In a large repo, use the tree, manifests, entry points and
the journey, and say which areas you skimmed. The repo may not be the whole
system; when code hints at hosted dashboards, no-code tools or manual steps,
mention them as outside pieces you couldn't inspect.

## 3. Choose the cast

Group code by **responsibility**, not folder: 4 to 7 parts, with 7 as a
ceiling, not a target. People hold about five things in mind, and folders are
an engineer's filing system while readers need roles ("the part that takes
payments"). Fold plumbing (config, utilities, types, build tooling) into the
part it serves. Treat rented outside services as their own characters;
"we rent this from Stripe" is often the most important architectural fact.
Give each part one job a reader can say in a sentence; a part that "runs the
website and holds the business rules and talks to three vendors" is really
two or three parts. For each, know its plain name, its job, what it receives,
what it hands on, and what it is *not* responsible for. Never add a queue, cache or
service the code doesn't have because systems like this usually do.

## 4. Pick one analogy world, and say where it breaks

Pick one familiar setting that fits how *this* system behaves (does it take
orders, store things, route messages, watch and alert?), not its branding,
and map every part onto it. A new metaphor per paragraph makes readers
rebuild the picture each time. `references/analogy-bank.md` has tested
mappings. Add one sentence for each important place the analogy breaks
("unlike a real waiter, this one serves ten thousand tables at once"); that's
often where the interesting engineering is. Anything the world can't carry
gets a plain explanation instead of a second world.

## 5. Work out the why, with honest labels

For each major choice (the system's shape, key outside services, anything
unusual), give the reason and how you know it:

- **Stated:** the docs, commits or comments say so. Cite it and say only what
  the source says. Your own gloss on top is inferred, so label it separately
  or cut it; a guess under a "Stated" label borrows authority it hasn't got.
- **Strongly implied:** the evidence points one way. Say what it is.
- **Educated guess:** a common reason with no repo-specific evidence. Say so.

Translate each reason into what it buys (time, money, safety, reliability,
simplicity, flexibility) and what it costs; a decision with no downside isn't
believable. "They chose TypeScript for type safety and scalability" is usually
a guess dressed as fact. If you can't find or fairly guess a reason, write
"the repo doesn't say why". That's information, not failure.

## 6. Write two things: the guide, and owner notes

**The guide** follows `references/guide-template.md`, layered so a reader can
stop at any depth with something true: a 30-second version of 5 sentences at
most, the parts, the journey, the reasons, retelling help. Save it as
`<repo-name>-explained.md` where the user asks (otherwise the current
directory, not inside the repo being explained). Mermaid diagrams with plain
labels, small enough for a phone.

Treat the guide as public to the reader's circle, because it will be
forwarded. No credentials, customer data or internal URLs (name the service,
never the key). No home-folder paths, hostnames, usernames, private notes, or
anything from outside the repo, such as your memory of the user.

**Owner notes** go in your reply, for the person who asked: docs that
contradict code, stale READMEs, a secret written to logs, a missing backup,
personal details in files the reader will see. Material business risks still
belong in the guide's Limits; repo housekeeping belongs here. A defect that
undercuts the reader's purpose (a bug in the thing being pitched, a security
or privacy leak) goes **first** as "fix or verify before you send this", with
file and line.

## 7. Check it before handing it over

1. **Readability.** Run `python3 scripts/plain_check.py <guide.md>` (relative
   to this skill). Aim for grade 9 or below, a body inside the reader's
   budget, and at most 5 sentences in the 30-second version. For flagged
   jargon, prefer rewording to a plain word; add a term to the word list only
   when the reader needs it. Don't bolt bracketed definitions on just to quiet
   the checker. Rerun after your final edit and quote those numbers.
2. **Is it actually live?** The most common accuracy failure in testing was a
   guide describing a greeting removed months earlier and a backup that was a
   placeholder file. For every feature in the journey, the parts and any
   backup list: find its call sites, check it isn't switched off by a flag,
   isn't a stub ("placeholder", "not implemented", an empty body), and wasn't
   removed later (`git log -S '<name>' --oneline`). Present-but-off is "built
   but switched off" or "planned", never something that happens. Two things
   the code alone won't show: **business modes** (pilot mode, billing turned
   off, sign-ups paused) and **known operational problems** in status or health
   notes (a cleanup job partly failing, an account suspended). Where the guide
   describes that behaviour, reflect them there, not only in owner notes; for
   each, use the most recent dated entry. Trace failure paths in the code too,
   rather than assuming the polite version ("the caller hears an apology").
3. **Accuracy.** Reread each factual sentence against your evidence list and
   delete or relabel anything without a file or commit behind it.
4. **Retell test.** Read only the 30-second version and the parts list as if
   you'd never seen the code. Could you explain the product to a friend? For
   high-stakes readers (investor, client, board), if subagents are available,
   give a fresh one only the guide, ask it to retell the system in five
   sentences as a non-technical reader and list what confused it, then fix
   that.

Reply with: where the file is, the one-sentence version, the analogy world,
the checker's numbers, important "the repo doesn't say" gaps, and the owner
notes. Write it from the finished file, not your plan: reopen it and count
(sections, decisions, blanks) rather than recalling, and describe only what
is actually in it. Counts, names and even the analogy drift during editing.

## Writing rules

- **Plain words, real names in brackets:** "the part that remembers
  customers (engineers call it the database)". Define a needed term once and
  then use only that name; synonyms make readers think there are two things.
- **Concrete before abstract.** Start from what a person does ("you text the
  number") and follow it. Don't tour folders.
- **Outcomes over mechanics.** "Card numbers never touch our servers, which
  removes a big security burden" beats "uses Stripe Checkout with webhooks".
- **Short sentences**, about 15–20 words, one idea each.
- **Numbers that mean something:** "about 200 files, a small project", not
  "47 modules".
- **No condescension.** Not "simply", "just", "easy" or "don't worry about
  this". Plain isn't babyish; explain complexity rather than apologizing.
- **Say each thing once.** Repetition across sections is how these guides
  bloat. Say a fact where it belongs and refer back.
