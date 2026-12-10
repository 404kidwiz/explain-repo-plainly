# Guide template

Use these sections in this order. Headings may be reworded to fit the project,
but keep the layering: each section should be useful even if the reader stops
right after it. Drop a section only if it truly has nothing to say (e.g. no
outside services), and never pad one to fill the template.

```markdown
# <Project name>, explained in plain English

> Written for: <reader, e.g. "a non-technical cofounder">. Based on the code as
> of <date / commit>. <One line on scope, e.g. "Covers the whole repo; the
> voice-calling part was only skimmed.">

## The 30-second version
Three to five sentences. Count them; this section drifts long. What it is, who it's for, what problem it solves, and
the single most important thing about how it works. A reader who stops here
should be able to explain the product at dinner.

## What it does for people
Who uses it (customers, staff, other software) and what they get. Concrete
scenarios, not feature lists. Mention what it deliberately does NOT do if that
prevents a common misunderstanding.

## The big picture
One Mermaid diagram at "context" level: the system as one box, the people who
use it, and the outside services it relies on. 3 to 7 boxes, plain labels, no
technology names unless the reader would recognize them (Stripe, Google).
Then 2 to 4 sentences walking through the diagram.

## The main parts
The analogy world in one sentence ("Think of it as a restaurant...").
Then one short block per part (4 to 7 parts):

### <Plain name> (<what engineers call it>)
- **Its job:** one sentence.
- **In our <analogy world>:** the matching role.
- **It hands off to:** which other part(s), and what it passes.
- (optional) **Worth knowing:** a limit, a risk, or where the analogy breaks.

Then a second Mermaid diagram showing the parts inside the system and the
arrows between them, labelled with what moves along each arrow ("order
details", "payment result"). Still plain labels.

## Follow one <request / order / message / day> through the system
The single journey, as a numbered story of 5 to 10 steps from the moment a
person acts to the moment they see a result. Name the part responsible at each
step. Optionally a simple sequence diagram. This section is where the reader
finally *gets* it, so make it concrete ("Maria texts 'two large pizzas'...").

## Why it's built this way
One short block per major decision (3 to 6):

### <Decision in plain words, e.g. "Renting payments from Stripe instead of building them">
- **What they chose:** ...
- **What it buys:** time / money / safety / simplicity / reliability / flexibility.
- **What it costs:** the honest downside.
- **How we know:** Stated (cite) / Strongly implied (what evidence) / Educated guess.

## Limits, risks and unfinished parts
Include for cofounder, client and investor readers; for family or curious
outsiders, skip it unless a limit affects them. Material business risks only.
Repo housekeeping (stale docs, code/doc mismatches, log hygiene) goes in the
owner notes in your reply, not here. That includes remarks about which
document is out of date ("older notes say $299"): give the current fact and
leave the paper trail to owner notes. Plain bullets: single points of failure, things that depend on one outside
company, parts that look experimental or unfinished, known gaps. Neutral tone.
This is useful information, not criticism.

## How to explain it to someone else
- **One sentence:** ...
- **One minute:** a short spoken-style paragraph.
- **Questions people usually ask, with answers:** 3 to 5, e.g. "Is my data
  safe?", "What happens if X goes down?", "Could we swap out Y?", "Why not
  just use <obvious alternative>?" Answer only from evidence; say when the repo
  doesn't say. For investors, include the questions they actually ask: could
  a bigger company copy this, how many customers use it, and what each
  customer costs to serve. Answer from the repo, or say "ask the founder".

## Word list
Every technical term used above, with a one-line plain definition, in the same
words used in the body. Alphabetical.

## For engineers: where things live
Keep it short for casual readers (a few rows) or move it to the reply. A compact table mapping each part to its folders/files and each key claim to
the evidence (file path or commit). This lets a technical person verify the
guide and lets the reader point an engineer at the right place. Technical
language is fine here and only here.
```

## Mermaid notes

- Use `flowchart LR` for the big picture and parts, `sequenceDiagram` for the
  journey. Keep labels short and quoted: `A["Customer's phone"]`.
- No more than about 7 nodes per diagram. If you need more, the grouping is
  too fine. Merge parts.
- Label arrows with what moves, not with protocol names (`-- "order details" -->`,
  not `-- "POST /api/orders" -->`).
