#!/usr/bin/env python3
"""Email round 1 evidence helper: blind packs, checker metrics, tally.

Packs: seeded shuffle per judge per item. The key maps version
numbers back to arms and is published only after ballots are locked.
Metrics: core words exclude the subject, greeting, sign-off, and
name lines. Checker flags come from the shipped checker in JSON
mode. Tally recounts ballots and audits from the raw JSON files.
"""
import csv
import hashlib
import json
import pathlib
import random
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
ARMS = ["jh-current", "jh-warmth", "comparator-a", "comparator-b", "one-line"]
ITEMS = ["17", "18", "19", "20", "21", "22"]
REG_ARMS = ["jh-current", "comparator-b"]
REG_ITEMS = ["23", "24"]
SEED = 20261218


def original(item, regression=False):
    folder = ROOT / ("regression/corpus" if regression else "corpus")
    path = next(folder.glob(item + "-*.md"))
    text = path.read_text()
    return text.split("# Original\n\n", 1)[1].strip()


def output(arm, item, regression=False):
    base = ROOT / ("regression/outputs" if regression else "outputs")
    return (base / arm / (item + ".txt")).read_text().strip()


def make_packs():
    key = {"seed": SEED, "email": {}, "regression": {}}
    for judge in (1, 2, 3):
        for item in ITEMS:
            arms = ARMS[:]
            random.Random(SEED + judge * 100 + int(item)).shuffle(arms)
            key["email"].setdefault(str(judge), {})[item] = arms
            lines = [f"# Item {item}", "", "## Original", "", original(item), ""]
            for n, arm in enumerate(arms, 1):
                lines += [f"## Version {n}", "", output(arm, item), ""]
            folder = ROOT / "packs" / f"judge-{judge}"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / (item + ".md")).write_text("\n".join(lines))
        for item in REG_ITEMS:
            arms = REG_ARMS[:]
            random.Random(SEED + judge * 100 + int(item)).shuffle(arms)
            key["regression"].setdefault(str(judge), {})[item] = arms
            lines = [f"# Item {item}", "", "## Original", "",
                     original(item, True), ""]
            for n, arm in enumerate(arms, 1):
                lines += [f"## Version {n}", "", output(arm, item, True), ""]
            folder = ROOT / "regression" / "packs" / f"judge-{judge}"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / (item + ".md")).write_text("\n".join(lines))
    (ROOT / "packs" / "key.json").write_text(json.dumps(key, indent=1) + "\n")
    print("packs written, seed", SEED)


def core_text(text):
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if lines and lines[0].startswith("Subject:"):
        lines = lines[1:]
    if lines and re.match(r"(Dear|Hi)\b.*,$", lines[0]):
        lines = lines[1:]
    if len(lines) >= 2 and lines[-2].rstrip(",").lower() in (
            "warm regards", "best", "kind regards", "thanks so much"):
        lines = lines[:-2]
    return " ".join(lines)


def metrics_for(text, path):
    subject = ""
    for ln in text.splitlines():
        if ln.startswith("Subject:"):
            subject = ln.split(":", 1)[1].strip()
    core = core_text(text)
    words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'.,-]*", core)
    sentences = [s for s in re.split(r"[.!?]+", core) if s.strip()]
    proc = subprocess.run(
        [sys.executable, str(REPO / "skills/just-humanize/check.py"),
         "--json", str(path)], capture_output=True, text=True)
    report = json.loads(proc.stdout)
    findings = report["files"][0]["findings"]
    return {
        "core_words": len(words),
        "sentence_mean_words": round(len(words) / max(len(sentences), 1), 1),
        "contractions": len(re.findall(r"[A-Za-z]+'[A-Za-z]+", core)),
        "apology_count": len(re.findall(
            r"\b(sorry|apologise|apologize|apologies|apologised)\b",
            core, re.I)),
        "subject_words": len(subject.split()) if subject else 0,
        "checker_flags": len(findings),
        "checker_checks": ";".join(sorted({f["check"] for f in findings})),
    }


def metrics():
    rows = []
    for item in ITEMS:
        rows.append({"item": item, "arm": "original",
                     **metrics_for(original(item),
                                   ROOT / "outputs" / "original" / (item + ".txt"))})
        for arm in ARMS:
            path = ROOT / "outputs" / arm / (item + ".txt")
            rows.append({"item": item, "arm": arm,
                         **metrics_for(output(arm, item), path)})
    for item in REG_ITEMS:
        for arm in REG_ARMS:
            path = ROOT / "regression" / "outputs" / arm / (item + ".txt")
            rows.append({"item": item, "arm": arm,
                         **metrics_for(output(arm, item, True), path)})
    with open(ROOT / "metrics.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (ROOT / "metrics.json").write_text(json.dumps(rows, indent=1) + "\n")
    for arm in ["original"] + ARMS:
        sel = [r for r in rows if r["arm"] == arm and r["item"] in ITEMS]
        if sel:
            print(arm, "core", round(sum(r["core_words"] for r in sel) / len(sel), 1),
                  "sent", round(sum(r["sentence_mean_words"] for r in sel) / len(sel), 1),
                  "contr", sum(r["contractions"] for r in sel),
                  "apology", sum(r["apology_count"] for r in sel),
                  "subject", round(sum(r["subject_words"] for r in sel) / len(sel), 1),
                  "flags", sum(r["checker_flags"] for r in sel))


def tally():
    key = json.loads((ROOT / "packs" / "key.json").read_text())
    result = {"email": {}, "regression": {}}
    for scope, items in (("email", ITEMS), ("regression", REG_ITEMS)):
        for question in ("would_send", "reads_human"):
            counts = {}
            for judge in (1, 2, 3):
                ballots = json.loads(
                    (ROOT / ("ballots-judge-%d.json" % judge)).read_text())
                for ballot in ballots:
                    if str(ballot["item"]) not in items:
                        continue
                    version = ballot[question]
                    arm = key[scope][str(judge)][str(ballot["item"])][version - 1]
                    counts[arm] = counts.get(arm, 0) + 1
            result[scope][question] = counts
    for name in ("audits-a1.json", "audits-a2.json"):
        audit = json.loads((ROOT / name).read_text())
        totals = {}
        reg = {}
        for row in audit["results"]:
            target = totals if row["item"] in ITEMS else reg
            target[row["arm"]] = target.get(row["arm"], 0) + row["count"]
        result[name] = {"email": totals, "regression": reg}
    print(json.dumps(result, indent=1))
    (ROOT / "tally.json").write_text(json.dumps(result, indent=1) + "\n")


def hashes():
    for folder in ("corpus", "regression/corpus"):
        for path in sorted((ROOT / folder).glob("*.md")):
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            print(path.relative_to(ROOT), len(path.read_text().split()), digest)


if __name__ == "__main__":
    {"packs": make_packs, "metrics": metrics,
     "tally": tally, "hashes": hashes}[sys.argv[1]]()
