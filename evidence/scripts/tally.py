#!/usr/bin/env python3
"""Tally blind judge ballots and meaning audits into results.

Ballots JSONL: {"item", "judge", "question", "pick"}
  question is reads_human or would_send; pick is a label, tie, or none.
Audits JSONL (adjudicated, one record per rewrite):
  {"item", "label", "auditor", "dropped", "changed_strength",
   "added_invented", "actor_changed"}
Labels resolve to arms through the private key from make_packs.py.
Standard library only. Invalid input fails loudly; nothing is guessed.
"""

import argparse
import json
import sys
from pathlib import Path

CATEGORIES = ("dropped", "changed_strength", "added_invented", "actor_changed")
QUESTIONS = ("reads_human", "would_send")


def load_jsonl(path):
    rows = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{number}: invalid JSON: {exc}") from exc
        if not isinstance(row, dict):
            raise ValueError(f"{path}:{number}: expected a JSON object")
        rows.append(row)
    return rows


def tally(key, ballots, audits):
    arms, items = key["arms"], key["items"]
    stats = {arm: {
        "would_send_picks": 0, "reads_human_picks": 0,
        "meaning_total": 0, "meaning_per_rewrite": 0.0,
        "categories": {c: 0 for c in CATEGORIES},
        "rewrites_zero_changes": 0, "rewrites_with_invented": 0,
    } for arm in arms}
    totals = {q: {"ballots": 0, "ties": 0, "none": 0} for q in QUESTIONS}

    seen = set()
    for row in ballots:
        judge, item, question, pick = (row.get("judge"), row.get("item"),
                                       row.get("question"), row.get("pick"))
        if question not in QUESTIONS:
            raise ValueError(f"ballot: bad question {question!r}")
        try:
            mapping = key["judges"][judge][question][item]
        except (KeyError, TypeError):
            raise ValueError(f"ballot: unknown judge or item {judge!r} {item!r}") from None
        marker = (judge, item, question)
        if marker in seen:
            raise ValueError(f"ballot: duplicate {marker}")
        seen.add(marker)
        totals[question]["ballots"] += 1
        if pick == "tie":
            totals[question]["ties"] += 1
        elif pick == "none":
            if question != "would_send":
                raise ValueError("ballot: none is only valid for would_send")
            totals[question]["none"] += 1
        elif pick in mapping:
            stats[mapping[pick]][f"{question}_picks"] += 1
        else:
            raise ValueError(f"ballot: bad pick {pick!r} for {marker}")

    audited = set()
    for row in audits:
        auditor, item, label = row.get("auditor"), row.get("item"), row.get("label")
        try:
            arm = key["auditors"][auditor][item][label]
        except (KeyError, TypeError):
            raise ValueError(
                f"audit: unknown auditor, item, or label "
                f"{auditor!r} {item!r} {label!r}") from None
        if (item, arm) in audited:
            raise ValueError(f"audit: duplicate adjudicated record for {item} {arm}")
        audited.add((item, arm))
        counts = {}
        for category in CATEGORIES:
            value = row.get(category)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise ValueError(f"audit: {category} must be an integer >= 0, got {value!r}")
            counts[category] = value
            stats[arm]["categories"][category] += value
        total = sum(counts.values())
        stats[arm]["meaning_total"] += total
        if total == 0:
            stats[arm]["rewrites_zero_changes"] += 1
        if counts["added_invented"] > 0:
            stats[arm]["rewrites_with_invented"] += 1

    missing = [(item, arm) for item in items for arm in arms
               if (item, arm) not in audited]
    if missing:
        raise ValueError(f"audit: missing adjudicated records for {missing}")

    for arm in arms:
        for question in QUESTIONS:
            ballots_n = totals[question]["ballots"]
            stats[arm][f"{question}_share"] = round(
                stats[arm][f"{question}_picks"] / ballots_n, 4) if ballots_n else 0.0
        stats[arm]["meaning_per_rewrite"] = round(
            stats[arm]["meaning_total"] / len(items), 4) if items else 0.0

    return {"arms": stats, "ballot_totals": totals,
            "items": len(items), "rewrites_per_arm": len(items)}


def markdown_table(results):
    lines = [
        "| Arm | Would send | Reads human | Meaning changes | Per rewrite | "
        "Dropped | Changed strength | Added or invented | Actor changed | "
        "Zero-change rewrites | Rewrites with invented facts |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    totals = results["ballot_totals"]
    for arm, s in results["arms"].items():
        c = s["categories"]
        lines.append(
            f"| {arm} | {s['would_send_picks']}/{totals['would_send']['ballots']} "
            f"({s['would_send_share']:.1%}) | "
            f"{s['reads_human_picks']}/{totals['reads_human']['ballots']} "
            f"({s['reads_human_share']:.1%}) | {s['meaning_total']} | "
            f"{s['meaning_per_rewrite']:.2f} | {c['dropped']} | "
            f"{c['changed_strength']} | {c['added_invented']} | "
            f"{c['actor_changed']} | {s['rewrites_zero_changes']} | "
            f"{s['rewrites_with_invented']} |")
    lines.append("")
    lines.append(
        f"Ballots: would-send {totals['would_send']['ballots']} "
        f"(ties {totals['would_send']['ties']}, none {totals['would_send']['none']}); "
        f"reads-human {totals['reads_human']['ballots']} "
        f"(ties {totals['reads_human']['ties']}). Ties and none stay in the "
        "denominator, so shares need not sum to 100 percent. "
        f"Items: {results['items']}. No detector was run and no detector "
        "claim follows from these numbers.")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", required=True, type=Path)
    parser.add_argument("--ballots", required=True, type=Path)
    parser.add_argument("--audits", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--table", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        key = json.loads(args.key.read_text(encoding="utf-8"))
        results = tally(key, load_jsonl(args.ballots), load_jsonl(args.audits))
    except (ValueError, OSError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    args.out.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    args.table.write_text(markdown_table(results), encoding="utf-8")
    print(f"wrote {args.out} and {args.table}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
