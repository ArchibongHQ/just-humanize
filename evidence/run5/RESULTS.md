# Run 5 results

Date: 18 December 2026 WAT.

This run does not support an overall claim for Just-Humanize. Judges picked
its rewrites least often on both questions. Its meaning counts were the
lowest in this run, but the counts are tiny and the auditor caveat below
limits what they can show. The README is unchanged, because this run has no
win to show there.

## Method

The corpus is 13 fresh texts, written for this test and frozen before any
tuning on them. `MANIFEST.md` lists each file, its genre, its draft word
count, and its sha256 hash. The fact list for each text is in the manifest
and in the corpus file. No rewrite arm saw a fact list.

Four arms rewrote each text: `just-humanize`, `comparator-a`,
`comparator-b`, and `one-line`. That gives 52 rewrites, 13 per arm. The raw
rewrites are in `outputs/`, the source drafts are in `drafts/`, and the
frozen corpus files are in `corpus/`.

Three blind judges answered two questions for each text. Would send asks
which rewrite the judge would send in the writer name, with the original
draft shown. Reads human asks which rewrite reads most like a person wrote
it, with no original shown. Labels were shuffled per item and per judge
with seed 20261220. Each question has 39 ballots. Ties stay in the
denominator, so shares need not sum to 100 percent. The packs are in
`packs/`, and the ballots are in `ballots.jsonl` plus one file per judge.

Two auditors checked every rewrite against the fact list for its text and
counted meaning changes. Each auditor produced 52 records, one per rewrite.
Their records are in `audits-auditor-1.jsonl` and `audits-auditor-2.jsonl`.
Ballots and audits were locked before the label key was published. The key
is `packs/key.private.json`, and it is publishable now that judging is done,
so anyone can resolve every label back to its arm and check the tally.

No detector was run. No detector claim follows from these numbers.

## Would send and reads human

| Arm | Would send | Reads human |
| --- | --- | --- |
| comparator-b | 20/39 (51.3%) | 18/39 (46.2%) |
| one-line | 10/39 (25.6%) | 9/39 (23.1%) |
| comparator-a | 6/39 (15.4%) | 7/39 (17.9%) |
| just-humanize | 2/39 (5.1%) | 4/39 (10.3%) |
| tie | 1/39 (2.6%) | 1/39 (2.6%) |

## Meaning changes

Totals are counts of meaning changes across the 13 rewrites from each arm.
Per rewrite is the total divided by 13.

| Arm | Auditor 1 total | Auditor 1 per rewrite | Auditor 2 total | Auditor 2 per rewrite |
| --- | --- | --- | --- | --- |
| just-humanize | 0 | 0.00 | 0 | 0.00 |
| comparator-a | 1 | 0.08 | 0 | 0.00 |
| one-line | 1 | 0.08 | 0 | 0.00 |
| comparator-b | 2 | 0.15 | 1 | 0.08 |

## Caveats

Auditor leniency: the meaning totals in this run are far lower than in
prior runs. That gap is too large to take at face value. Strictness drift
between auditor passes is suspected, meaning these auditors may have
counted more leniently than the auditors in earlier runs. So the meaning
numbers here support a comparison within this run only. They do not support
a comparison against prior runs, and they do not show that meaning changes
fell over time. Even within this run, the spread is 0 to 2 instances across
13 rewrites, so one or two calls by one auditor would change the order.

Thirteen texts is a small sample. One text swinging moves a share by about
8 percentage points at item level. These results are a signal, not proof of
a general edge for any arm.

The corpus was written by the same team that built Just-Humanize. The
drafts, genres, and fact traps reflect that team judgement. A corpus
written by someone else could rank the arms differently.

One run on one date. A different model, or a later version of any skill,
can change the ranking.

The fact list is a human judgement of what matters in each draft. A reader
who cares about a detail left off a list would count differently. The lists
are published in the manifest so that judgement can be checked.

Meaning counts treat every instance alike. One invented promise can matter
more than a dropped hedge. The raw audit records carry quotes so severity
can be judged by the reader.
