# Evidence run log

Date: 18 December 2026 WAT. Model: Muse Spark family agent sessions,
same model for every arm, judge, and auditor. Fresh session per arm,
per judge, and per auditor half. Corpus: 12 frozen texts in `corpus/`,
hashes in `run1/items.json`. Comparators are named comparator-a and
comparator-b. Their skill texts were used as published on this date.
Fact lists were withheld from rewriting arms.

Four runs were made. Comparator and one-line outputs were generated
once and frozen. Only the Just-Humanize skill text changed between
runs, after each result was tallied:

- Run 1, seed 20261218: would-send Just-Humanize 2/36, comparator-b
  28/36. Diagnosis: rewrites too clipped and formal.
- Run 2, seed 20261219: would-send Just-Humanize 0/36, comparator-b
  17/36, one-line 15/36. Diagnosis: stock draft phrases retained.
- Run 3, seed 20261220: would-send Just-Humanize 26/36, meaning
  changes 3.08 per rewrite. Diagnosis: warm extras invented.
- Run 4, seed 20261221: would-send Just-Humanize 18/36 (50 percent),
  comparator-b 14/36, reads-human 29/36, meaning changes 0.92 per
  rewrite against 0.25 to 0.33 for the other arms.

Claim rule from METHOD.md: a win needs both endpoints. Run 4 wins
would-send and loses meaning changes, so no overall beating claim is
made. Auditor strictness varied a lot between sets and runs. Raw
ballots, audits with quotes, packs, keys, and results for every run
are in this folder and the run subfolders. Rejected zero-everywhere
audit sets are kept in `rejected/` where they occurred, named as such.

Detector testing: prepared in `detector/BRIEF.md`, not yet run. No
detector score, screenshot, or promise is published until that slice
completes with its full table.
