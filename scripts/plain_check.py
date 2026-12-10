#!/usr/bin/env python3
"""Plain-language check for an explain-repo-plainly guide.

Reports, for the reader-facing part of the guide (everything except code
blocks, the "Word list" / "Know it cold" glossary and the "For engineers" appendix):
  - Flesch-Kincaid grade level (approximate; syllables are estimated)
  - body word count, and the sentence count of the "30-second version"
  - sentences longer than 25 words
  - technical terms used without a definition
  - condescending filler words ("simply", "just", "obviously", ...)

A term counts as defined if it appears in the "Word list" or "Know it cold" section, or
if its first use in the body sits inside parentheses, e.g.
"the part that remembers customers (engineers call it the database)".

Standard library only, so it runs anywhere Python 3.8+ does.
Usage: python3 plain_check.py GUIDE.md [--json]
Exit code is always 0; this is advice for the writer, not a gate.
"""
from __future__ import annotations

import json
import re
import sys

# Terms a non-technical reader is unlikely to know. Kept deliberately to
# unambiguous software vocabulary: a short, reliable list beats a long noisy
# one. Words that are also everyday English ("build", "rest", "library",
# "model", "process", "package", "index", "port", "agent", "hook") are left
# out on purpose: in test runs they produced only false alarms.
JARGON = [
    "api", "endpoint", "backend", "frontend", "database", "schema", "query",
    "server", "serverless", "sdk", "cli", "repo", "repository",
    "deploy", "deployment", "container", "docker", "kubernetes", "microservice",
    "monolith", "cache", "queue", "webhook", "cron", "middleware", "framework",
    "dependency", "dependencies", "runtime", "typescript", "javascript",
    "react", "next.js", "json", "yaml", "http", "graphql",
    "oauth", "jwt", "authentication", "encryption",
    "latency", "throughput", "scalability", "async", "asynchronous",
    "daemon", "socket", "websocket", "protocol", "payload",
    "mcp", "llm", "embedding", "embeddings", "vector database", "inference",
    "plugin", "refactor", "environment variable", "orm", "sql", "postgres",
    "sqlite", "redis", "regex", "parser", "indexing",
    "stdio", "localhost", "dns", "cdn", "ssr", "compile",
    "linter", "npm", "pnpm", "callback", "rate limit", "idempotent",
    "stateless", "stateful", "multi-tenant", "launchd", "subprocess",
    # Common in interview packs: an interviewer may ask the builder to define
    # any of these, so the "Know it cold" glossary should cover them.
    "pub/sub", "ivr", "replica", "jsonl", "ci/cd", "state machine",
    "circuit breaker", "reranker", "named pipe", "context window",
    "load balancer", "sharding", "message broker",
]

CONDESCENDING = ["simply", "just", "obviously", "easy", "easily", "trivial",
                 "of course", "don't worry"]

EXCLUDED_SECTION = re.compile(
    r"^#{1,6}\s+(word list|glossary|know it cold|for engineers.*|appendix.*)\s*$", re.I)


def split_sections(text: str):
    """Return (body_text, glossary_text). Body excludes code, glossary, appendix."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)  # code + mermaid
    body, gloss = [], []
    mode = "body"
    for line in text.splitlines():
        if re.match(r"^#{1,6}\s+", line):
            if EXCLUDED_SECTION.match(line):
                mode = "gloss" if re.search(r"word list|glossary|know it cold", line, re.I) else "skip"
                continue
            if re.match(r"^#{1,2}\s+", line):
                mode = "body"
        if mode == "body":
            body.append(line)
        elif mode == "gloss":
            gloss.append(line)
    return "\n".join(body), "\n".join(gloss)


BLOCK_START = re.compile(r"^\s*(#{1,6}\s|[-*+]\s|\d+\.\s|\|)")


def unwrap(text: str) -> str:
    """Join hard-wrapped lines into one line per paragraph / list item.

    Writers often wrap markdown at ~80 columns. Without this, every line
    break would look like a sentence end and the grade would read far too low.
    Blocks end at blank lines, headings, list items and table rows.
    """
    blocks, cur = [], []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or BLOCK_START.match(line):
            if cur:
                blocks.append(" ".join(cur))
            cur = [stripped] if stripped else []
            continue
        # blockquote continuation lines carry a leading ">"
        cur.append(re.sub(r"^>\s?", "", stripped) if cur else stripped)
    if cur:
        blocks.append(" ".join(cur))
    return "\n".join(blocks)


def clean(text: str) -> str:
    text = unwrap(text)
    text = re.sub(r"`[^`]*`", " ", text)                      # inline code
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)     # links
    text = re.sub(r"^\s*\|.*\|\s*$", "", text, flags=re.M)   # tables
    # Headings are labels, not prose: drop them so they are not counted as
    # sentences (they skewed grade and the 30-second sentence count).
    text = re.sub(r"^#{1,6}\s+.*$", "", text, flags=re.M)
    text = re.sub(r"^\s*([-*+>]|\d+\.)\s+", "", text, flags=re.M)
    text = re.sub(r"[*_]{1,3}", "", text)
    return text


def sentences(text: str):
    # After unwrap(), a newline means a real block end (heading, list item,
    # paragraph), so it ends a sentence as well as . ! ?
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.strip() for p in parts if len(re.findall(r"[A-Za-z]+", p)) >= 3]


def syllables(word: str) -> int:
    w = word.lower()
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def fk_grade(sents) -> float:
    words = [w for s in sents for w in re.findall(r"[A-Za-z']+", s)]
    if not sents or not words:
        return 0.0
    syl = sum(syllables(w) for w in words)
    return 0.39 * len(words) / len(sents) + 11.8 * syl / len(words) - 15.59


def term_pattern(term: str):
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(term) + r"s?(?![A-Za-z0-9])", re.I)


def first_use_in_parens(body: str, m: re.Match) -> bool:
    before = body[:m.start()]
    # inside parentheses opened on the same line and not yet closed
    line_start = before.rfind("\n") + 1
    seg = before[line_start:]
    return seg.count("(") > seg.count(")")


def main(argv):
    paths = [a for a in argv[1:] if not a.startswith("-")]
    if not paths or "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    try:
        raw = open(paths[0], encoding="utf-8").read()
    except OSError as err:
        print(f"plain_check: cannot read {paths[0]}: {err.strerror}", file=sys.stderr)
        return 0
    body_md, gloss = split_sections(raw)
    body = clean(body_md)
    sents = sentences(body)
    grade = round(fk_grade(sents), 1)
    long_s = [s for s in sents if len(s.split()) > 25]

    undefined = []
    for term in JARGON:
        pat = term_pattern(term)
        hits = list(pat.finditer(body))
        if not hits:
            continue
        if pat.search(gloss) or first_use_in_parens(body, hits[0]):
            continue
        undefined.append({"term": term, "uses": len(hits),
                          "first": body[max(0, hits[0].start() - 50):hits[0].end() + 30].replace("\n", " ").strip()})

    condesc = []
    for word in CONDESCENDING:
        n = len(term_pattern(word).findall(body))
        if n:
            condesc.append({"word": word, "uses": n})

    words = len(re.findall(r"[A-Za-z0-9']+", body))
    summary_sents = None
    m = re.search(r"^#{1,6}\s+[^\n]*(30.second|in a nutshell|short version|tl;?dr)[^\n]*\n(.*?)(?=^#{1,6}\s|\Z)",
                  raw, re.I | re.M | re.S)
    if m:
        summary_sents = len(sentences(clean(m.group(2))))

    report = {
        "grade_level": grade,
        "body_words": words,
        "summary_sentences": summary_sents,
        "target": "9 or below",
        "sentences": len(sents),
        "long_sentences": long_s,
        "undefined_terms": undefined,
        "condescending_words": condesc,
    }
    if "--json" in argv:
        print(json.dumps(report, indent=2))
        return 0

    print(f"Reading grade (Flesch-Kincaid, approx): {grade}  target: 9 or below")
    print(f"Sentences checked: {len(sents)}")
    print(f"Body words (excl. code, word list, engineers appendix): {words}"
          "  budgets: family 600-1,200 / cofounder 1,200-2,200 / investor 1,500-2,500")
    if summary_sents is not None:
        print(f"30-second version: {summary_sents} sentences  target: 5 or fewer")
    else:
        print("30-second version: section not found")
    print(f"\nLong sentences (>25 words): {len(long_s)}")
    for s in long_s[:15]:
        print(f"  - {s[:160]}{'...' if len(s) > 160 else ''}")
    print(f"\nTechnical terms without a definition: {len(undefined)}")
    for u in undefined:
        print(f"  - {u['term']} (x{u['uses']}): ...{u['first']}...")
    print(f"\nCondescending/filler words: {len(condesc)}")
    for c in condesc:
        print(f"  - {c['word']} (x{c['uses']})")
    print("\nPrefer rewording a flagged term into a plain word. Add it to the Word"
          " list only if the reader needs it.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
