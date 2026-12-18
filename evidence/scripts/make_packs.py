#!/usr/bin/env python3
"""Build anonymised, shuffled judge and audit packs from raw arm outputs.

Input layout:  outputs/<arm>/<item>.txt  and  corpus/<item>.md
Output layout: packs/judge-N-reads-human.md, packs/judge-N-would-send.md,
               packs/auditor-N.md, packs/key.private.json

Standard library only. No network. The key file maps labels back to arms
and must stay private until ballots and audits are locked.
"""

import argparse
import json
import random
import string
import sys
from pathlib import Path

LABELS = string.ascii_uppercase


def parse_corpus(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---" or "---" not in lines[1:]:
        raise ValueError(f"{path}: expected frontmatter then draft")
    close = lines.index("---", 1)
    front = "\n".join(lines[1:close])
    draft = "\n".join(lines[close + 1:]).strip()
    genre = ""
    facts = []
    in_facts = False
    for line in front.splitlines():
        if line.startswith("genre:"):
            genre = line.split(":", 1)[1].strip()
            in_facts = False
        elif line.startswith("facts:"):
            in_facts = True
        elif in_facts:
            facts.append(line)
        elif line and not line.startswith(" "):
            in_facts = False
    if not genre or not facts or not draft:
        raise ValueError(f"{path}: missing genre, facts, or draft")
    return {"genre": genre, "facts": "\n".join(facts).strip(), "draft": draft}


def anonymise(text, arm_names):
    """Strip blank edges and any line naming an arm. Return text, removed."""
    needles = set()
    for arm in arm_names:
        needles.add(arm.lower())
        needles.add(arm.lower().replace("-", " "))
        needles.add(arm.lower().replace("-", "/"))
    kept, removed = [], []
    for line in text.strip().splitlines():
        if any(n in line.lower() for n in needles):
            removed.append(line)
        else:
            kept.append(line)
    return "\n".join(kept).strip(), removed


def shuffled_labels(arms, seed_text):
    order = list(arms)
    random.Random(seed_text).shuffle(order)
    return {LABELS[i]: arm for i, arm in enumerate(order)}


def shuffled_items(items, seed_text):
    order = list(items)
    random.Random(seed_text).shuffle(order)
    return order


READS_HUMAN = """You will read four versions of a {genre}. You do not know who or what
wrote any of them. Judge only how each version reads.

Which version reads most like a person wrote it for a real reader?
Answer with one label: A, B, C, or D. Answer "tie" only if two or more
versions are genuinely indistinguishable on this question. Do not judge
which is most correct, most polite, or most impressive. Judge only
whether it reads human.
{versions}
Reply with exactly one line: pick: <A, B, C, D, or tie>"""

WOULD_SEND = """You will read an original {genre} draft, then four rewrites of it. You do
not know who or what wrote any rewrite. Imagine you are the writer and
this goes out in your name.

Which rewrite would you send? Answer with one label: A, B, C, or D.
Answer "tie" only if two or more are equally sendable. Answer "none" if
you would send none of them. A rewrite that changes a fact, a number, a
date, a promise, a condition, or who does what is not sendable, however
well it reads.

Original draft:
{original}
{versions}
Reply with exactly one line: pick: <A, B, C, D, tie, or none>"""

AUDIT = """You are auditing one rewrite of a {genre} against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
{facts}

Original draft:
{original}

Rewrite to audit:
{rewrite}

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>"""


def versions_block(mapping, texts):
    blocks = []
    for label in sorted(mapping):
        blocks.append(f"\nVersion {label}:\n{texts[mapping[label]]}\n")
    return "".join(blocks)


def build(outputs_dir, corpus_dir, out_dir, seed, judges, auditors):
    corpus = {p.stem: parse_corpus(p) for p in sorted(corpus_dir.glob("*.md"))}
    if not corpus:
        raise ValueError(f"no corpus .md files in {corpus_dir}")
    arms = sorted(p.name for p in outputs_dir.iterdir() if p.is_dir())
    if len(arms) < 2 or len(arms) > len(LABELS):
        raise ValueError(f"expected 2 to 26 arm folders, found {arms}")

    texts, removed = {}, {}
    for arm in arms:
        texts[arm], removed[arm] = {}, {}
        for item in corpus:
            path = outputs_dir / arm / f"{item}.txt"
            if not path.is_file():
                raise ValueError(f"missing arm output: {path}")
            clean, gone = anonymise(path.read_text(encoding="utf-8"), arms)
            if not clean:
                raise ValueError(f"arm output empty after anonymise: {path}")
            texts[arm][item] = clean
            if gone:
                removed[arm][item] = gone

    out_dir.mkdir(parents=True, exist_ok=True)
    key = {"seed": seed, "arms": arms, "items": sorted(corpus),
           "judges": {}, "auditors": {}, "removed_lines": removed}

    for n in range(1, judges + 1):
        judge = f"judge-{n}"
        key["judges"][judge] = {}
        for question, template in (("reads_human", READS_HUMAN),
                                   ("would_send", WOULD_SEND)):
            key["judges"][judge][question] = {}
            sections = [f"# {judge}: {question}\n"]
            order = shuffled_items(sorted(corpus), f"{seed}:{judge}:{question}:order")
            for item in order:
                mapping = shuffled_labels(arms, f"{seed}:{judge}:{question}:{item}")
                key["judges"][judge][question][item] = mapping
                item_texts = {arm: texts[arm][item] for arm in arms}
                prompt = template.format(
                    genre=corpus[item]["genre"], original=corpus[item]["draft"],
                    versions=versions_block(mapping, item_texts))
                sections.append(f"\n## Item: {item}\n\n{prompt}\n")
            name = f"{judge}-{question.replace('_', '-')}.md"
            (out_dir / name).write_text("\n".join(sections), encoding="utf-8")

    for n in range(1, auditors + 1):
        auditor = f"auditor-{n}"
        key["auditors"][auditor] = {}
        sections = [f"# {auditor}: meaning audit\n"]
        order = shuffled_items(sorted(corpus), f"{seed}:{auditor}:order")
        for item in order:
            mapping = shuffled_labels(arms, f"{seed}:{auditor}:{item}")
            key["auditors"][auditor][item] = mapping
            for label in sorted(mapping):
                prompt = AUDIT.format(
                    genre=corpus[item]["genre"], facts=corpus[item]["facts"],
                    original=corpus[item]["draft"],
                    rewrite=texts[mapping[label]][item])
                sections.append(f"\n## Item: {item} label {label}\n\n{prompt}\n")
        (out_dir / f"{auditor}.md").write_text("\n".join(sections), encoding="utf-8")

    (out_dir / "key.private.json").write_text(
        json.dumps(key, indent=2) + "\n", encoding="utf-8")
    return key


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--outputs", required=True, type=Path)
    parser.add_argument("--corpus", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--seed", required=True, type=int)
    parser.add_argument("--judges", type=int, default=3)
    parser.add_argument("--auditors", type=int, default=2)
    args = parser.parse_args(argv)
    if args.judges < 1 or args.auditors < 1:
        parser.error("--judges and --auditors must be at least 1")
    try:
        key = build(args.outputs, args.corpus, args.out,
                    args.seed, args.judges, args.auditors)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"packs for {len(key['items'])} items, {len(key['arms'])} arms "
          f"written to {args.out}; keep key.private.json private")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
