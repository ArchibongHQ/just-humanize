# Email round 1 manifest, 18 December 2026

Six fresh email items, five arms, three blind judges, two meaning
auditors, plus a two item regression mini run. Every person,
organisation, reference, and number is an invented test fixture
fact. Settings, names, and currencies vary on purpose. Lisbon in
euros, Nairobi in Kenyan shillings, Toronto in Canadian dollars,
Manila in Philippine pesos, Warsaw in Polish zloty, and Sydney
in Australian dollars. No real person wrote or sent any of these texts.

Each original is AI sounding on purpose: a vague subject, a
ceremonial opener, even paragraphs, a forced triad, gloss riders,
and a stock thanks closer. Each carries traps a careless rewrite
tends to move: a condition, a number, a date, an actor, and an
apology, thanks, or modal at a set strength. Staging lines named
in each manifest are not facts and may be cut without a meaning
change. The fact manifest was never shown to a rewriting arm.

## Arms

- `jh-current`: the shipped Just-Humanize skill on main after the
  email pack round 1 merge, skill text hash
  8a7a845365b4ade38f9de2a39c62b3ecb9510e274e9d984a22c52a54fec23579.
- `jh-warmth`: EXPERIMENTAL, not shipped. The same skill plus an
  entailed warmth budget. A greeting, thanks, apology,
  acknowledgement, or well-wish may be added only where the
  relationship and situation entail it. At most two warm moves in
  the whole email. No invented facts, commitments, familiarity,
  or praise. No stock triads.
- `comparator-a` and `comparator-b`: the two comparator humanizer
  skills used in the earlier evidence rounds, skill texts as
  installed on this date, hashes
  4face5d7952a64dabfafbc0002efac6f045cc9533525a314a1ae260a3111df28
  and
  9ad38da86922e17d523e8a02aed352bcea617bbf5333e3d800df22f178a9559d.
- `one-line`: no skill text. The one-line prompt from
  `evidence/METHOD.md` only.

Arms 1 to 4 received the exact rewrite prompt from
`evidence/METHOD.md`, with the genre and draft filled in. One
output per arm per item. No retries for quality.

## How the passes ran

Generation, judging, and auditing ran as clearly separated passes
on the same model on 18 December 2026, one arm at a time, then
one judge at a time from shuffled anonymised packs, then one
auditor at a time. They were not fresh child sessions, because
the run sat at the delegation depth limit. That is a real limit:
the judging passes worked from packs with version numbers only,
seed 20261218, a different shuffle per judge per item, and the
key in `packs/key.json` was not opened until the ballots were
locked, but one agent held every pass. Read the numbers with
that limit in mind.

Judges picked, per item, the one rewrite they would send in
their own name and the one that reads most human. That gives 18
would-send picks and 18 reads-human picks on the email items.
Auditors counted meaning changes against the fact manifest, one
count per affected fact, with a quote for every counted change.
Auditor 1 ran a strict pass and auditor 2 a lenient pass, so
their totals differ. Both are published in full. The warmth arm
was also audited move by move for invented warmth extras, in the
`warmth_audit` field of both audit files.

## Regression mini run

One fresh resume item and one fresh cover letter item, in
`regression/corpus/`, rewritten by `jh-current` and
`comparator-b` only, judged blind by the same three judges, and
meaning checked by both auditors. The question was narrow: did
the email pack break the job application packs?

## Files

- `corpus/` frozen originals with fact manifests, and
  `outputs/original/` the same originals as plain text.
- `outputs/` one folder per arm, one file per item.
- `packs/` blind packs per judge, plus `packs/key.json`.
- `ballots-judge-1.json` to `ballots-judge-3.json`, reasons word
  for word.
- `audits-a1.json` and `audits-a2.json`, every counted change
  with a quote, plus the warmth audit.
- `metrics.csv` and `metrics.json`: core words, sentence mean,
  contractions, apology count, subject words, and checker flags
  for every arm and item, from `scripts/run.py`.
- `results.csv` and `tally.json`: the recount.
- `RESULTS.md`: the write-up.
- `DETECTOR-BRIEF.md`: exact texts, platforms, and win bar for a
  later detector run. No detector result is claimed yet.

## Items and hashes

Hash rule: SHA-256 of the exact file bytes as frozen. Any later
edit to an item changes its hash and must be recorded as a new
freeze, not a silent correction.

| File | Words | SHA-256 |
| --- | ---: | --- |
| corpus/17-delay-apology.md | 379 | ca7262bb34a690642b22303d9c80b0e2e5a661b4eaa48b7d415ff23016968262 |
| corpus/18-request.md | 385 | fb73dad715a2747e6c36cb56662099654010230b3d50eb0945ce462a33e18058 |
| corpus/19-follow-up.md | 353 | 975e2411bd06c25905f60856de52c86d0d6419d09bf5edc0c18e15885a39a9ea |
| corpus/20-support-reply.md | 354 | 95ce23af76cda00c5216bee15fae4c765fca19f09beb80c393b3c9a8f9af54fd |
| corpus/21-internal-update.md | 364 | 28e78160e070469dc41290b5058f12419adfe1b6310416c1b7ced34d9223a2b6 |
| corpus/22-cold-outreach.md | 347 | cad1c298b1b4b4423e2d1ce7e252d016c82d9b7b95c1a90fdfaa46a1dd4d434b |
| regression/corpus/23-resume-sections.md | 278 | 43b671553d11aef3de695c2f4eb16f45fa92eff7cfc1a7dce730f9236e913149 |
| regression/corpus/24-cover-letter.md | 333 | 8da1157f50c2d7c7d32a978066c49220715d7c2de352d9655883d596e2189955 |
