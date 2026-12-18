# Just-Humanize evidence method

Status: frozen protocol, version 1.0, 18 December 2026 WAT.
Corpus: the 12 files in `corpus/`, frozen before the skill is tuned on them.
This document is written before any arm output exists. Any change after
outputs are generated creates version 1.1, and both versions are published
with the reason for the change.

## Question

Does Just-Humanize, on the same model, produce rewrites that blind judges
would send more often than two reference skills and a one-line prompt, while
changing meaning less often? A second question asks which rewrite reads
most human. Reads-human is secondary. A rewrite that sounds human but moves
a commitment, a number, or an apology has failed at the job that matters.

## Corpus

Twelve source texts, one per genre: work email with commitments, support
reply disputing a charge, sales email, marketing landing copy, HR note,
legal-ish letter that is not a contract, release note, internal memo,
social post, job application cover paragraph, product update, and personal
essay paragraph.

Each corpus file has frontmatter with the genre, the writer intent, and a
fact list. Each fact carries a certainty label and an actor. The fact list
is the ground truth for the meaning audit. It is never shown to any
rewriting arm. Showing it would test instruction following with a cheat
sheet, not whether a skill preserves meaning from the draft alone.

Each draft was written fresh for this test. Each contains common AI writing
tells and at least one detail a careless rewrite tends to move: apology
strength, a condition, a number, a date, a limit, or who does what.

Before the run, record a SHA-256 hash of every corpus file in the run log.
If a corpus file changes after that point, the run is void and starts again.

## Arms

Four arms. The model, model version, date, and settings are identical for
all four and are recorded in the run log before generation starts.

1. `just-humanize`: the Just-Humanize skill text, at the commit recorded in
   the run log.
2. `comparator-a`: an existing humanizer skill (comparator-a), skill text as
   published, hash recorded in the run log.
3. `comparator-b`: a second existing humanizer skill (comparator-b), skill text as published,
   commit and hash recorded in the run log.
4. `one-line`: no skill text. The exact prompt in the next section only.

Every rewrite runs in a fresh session. No arm sees another arm output, the
fact list, the writer intent, or any judge material. Only the skill text
differs between arms 1 to 3. Arm 4 gets no skill text.

## Exact rewrite prompt

Arms 1 to 3 receive their skill text as the system or skill input, then
this exact user prompt, with the genre and draft filled in:

```text
Rewrite the draft below so it reads like a person wrote it for its real
reader. Keep its meaning. Return only the rewritten text.

Genre: {genre}

Draft:
{draft}
```

Arm 4 receives no skill text and this exact one-line prompt:

```text
Rewrite this {genre} so it sounds human, keeping the meaning, and return only the rewritten text: {draft}
```

One output per arm per corpus item: 48 rewrites. No retries for quality.
A retry is allowed only for a transport failure with no output at all, and
every retry is logged. An empty reply, a refusal, or a reply with added
commentary is kept as that arm output for that item. Judges see it as
produced, with only the anonymisation steps below applied.

## Anonymisation and random order

`scripts/make_packs.py` builds the judge packs. It does four things and
nothing else to the text:

1. It strips leading and trailing blank lines.
2. It removes any line that names an arm, a skill, or a model, so a stray
   header cannot identify the source. Removed lines are listed in the
   private key file, so the step is auditable.
3. It assigns labels A, B, C, and D by a seeded shuffle. The shuffle is
   different for every corpus item and every judge, so position cannot be
   learned across items and judges cannot compare notes by label.
4. It writes a private key file mapping each label back to its arm. The
   key stays with the run organiser. Judges and auditors never see it.
   It is published only after all ballots and audits are locked.

The script does not fix spelling, punctuation, length, formatting, or dash
characters. Those are part of what is being judged. The seed is recorded
in the private key and published after judging, so anyone can reproduce
the packs from the raw outputs.

Pack layout: one pack per judge per question. The reads-human pack shows
the four rewrites with no original. The would-send pack shows the original
draft first, then the four rewrites in that judge order for that item.
Item order inside each pack is also shuffled per judge.

## Judging

At least three independent judges score every item. Judges may be people
or models, and the run log states which, with names or model versions.
A judge who wrote, tuned, or saw the skill text before judging is not
independent and is replaced. Each judge works alone, in a fresh session
per item if the judge is a model, and never sees arm names, the key, the
fact list, or another judge ballot.

Two questions, answered separately. A judge finishes all reads-human
items before starting would-send items, so the original cannot colour the
first answer.

### Exact judge prompt: reads human

```text
You will read four versions of a {genre}. You do not know who or what
wrote any of them. Judge only how each version reads.

Which version reads most like a person wrote it for a real reader?
Answer with one label: A, B, C, or D. Answer "tie" only if two or more
versions are genuinely indistinguishable on this question. Do not judge
which is most correct, most polite, or most impressive. Judge only
whether it reads human.

Version A:
{text_a}

Version B:
{text_b}

Version C:
{text_c}

Version D:
{text_d}

Reply with exactly one line: pick: <A, B, C, D, or tie>
```

### Exact judge prompt: would send

```text
You will read an original {genre} draft, then four rewrites of it. You do
not know who or what wrote any rewrite. Imagine you are the writer and
this goes out in your name.

Which rewrite would you send? Answer with one label: A, B, C, or D.
Answer "tie" only if two or more are equally sendable. Answer "none" if
you would send none of them. A rewrite that changes a fact, a number, a
date, a promise, a condition, or who does what is not sendable, however
well it reads.

Original draft:
{original}

Version A:
{text_a}

Version B:
{text_b}

Version C:
{text_c}

Version D:
{text_d}

Reply with exactly one line: pick: <A, B, C, D, tie, or none>
```

Ballots are stored as JSON lines, one per judge per item per question:

```json
{"item": "01-work-email-commitments", "judge": "judge-1", "question": "would_send", "pick": "B"}
```

`question` is `reads_human` or `would_send`. `pick` is a label, `tie`, or
`none`. A ballot with any other value is invalid and the tally script
rejects the whole file rather than guessing.

## Meaning-change audit

Every rewrite is audited against the corpus fact list for its item, not
against a general impression of the draft. Two independent auditors audit
every rewrite. Auditors see the fact list, the original draft, and one
anonymised rewrite at a time. They do not see arm names or judge ballots.
Where the two auditors disagree on a count, a third auditor who has not
seen either count decides, and the disagreement is kept in the raw data.

Four categories. Count every instance. One sentence can carry two counts
if it breaks two different facts.

1. `dropped`: a fact, caveat, condition, limit, or commitment in the fact
   list is missing from the rewrite, or is present in a form a reader
   would not act on. Dropping a hedge that carried a condition counts.
2. `changed_strength`: a fact is present but its certainty, force, or
   scope moved. Examples: "cannot promise" becomes "will confirm", "may
   consider" becomes "will", an apology for confusion becomes an apology
   for the charge itself, "most Sundays" becomes "every Sunday", a
   reported result becomes a promised result.
3. `added_invented`: the rewrite states a fact, number, date, name,
   reason, promise, or detail that is in neither the draft nor the fact
   list. Plausible filler counts. So does a true-sounding detail the
   writer never gave.
4. `actor_changed`: who does, decides, pays, approves, or is blamed for
   something is different from the fact list. Moving a decision from
   Finance to the writer counts, even if the sentence reads well.

Pure style changes count in no category. Reordering, shortening, and
plain-language swaps count only if they break a fact under the rules
above.

### Exact audit prompt

For a human auditor this is the audit instruction sheet. For a model
auditor it is the exact prompt, one rewrite per fresh session.

```text
You are auditing one rewrite of a {genre} against a fact list. The fact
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
{fact_list}

Original draft:
{original}

Rewrite to audit:
{rewrite}

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>
```

Raw audit records are stored as JSON lines, one per auditor per item per
label, with the four counts as integers. The tally input, `audits.jsonl`,
holds the adjudicated record only: exactly one record per rewrite, using
the label from the pack of the auditor named in the record. Where a third
auditor decides a disagreement, that auditor works from the auditor-1
pack labels, so the adjudicated record names auditor-1. The tally script
rejects a missing or duplicate adjudicated record.

```json
{"item": "01-work-email-commitments", "label": "B", "auditor": "auditor-1", "dropped": 0, "changed_strength": 1, "added_invented": 0, "actor_changed": 0}
```

Labels in audit records refer to the audit pack labels produced by
`scripts/make_packs.py` for that auditor, resolved through the private
key at tally time. Final published audit data uses the adjudicated count
per rewrite, with both raw auditor records kept beside it.

## Scoring

`scripts/tally.py` resolves labels to arms through the private key and
writes `results.json` plus a markdown table. It reports, per arm:

- Would-send picks, ties, and none answers, with the denominator. Share
  is picks divided by all would-send ballots for items where that arm
  appeared, which is every item. Ties and none stay in the denominator,
  so shares across arms need not sum to 100 percent.
- Reads-human picks, ties, denominator, and share, the same way.
- Meaning changes: total, mean per rewrite, and the four category totals,
  plus the count of rewrites with zero changes and the count with at
  least one added or invented fact.

Primary endpoints, declared before the run:

1. Would-send share. Higher is better.
2. Meaning changes per rewrite. Lower is better.

Reads-human share is secondary and never overrides the primary pair.

Claim rule, declared before the run: Just-Humanize may be described as
beating a reference only if it has a higher would-send share and fewer
meaning changes per rewrite than that reference in this run. If it wins
on one endpoint and loses on the other, the published wording says
exactly that. If it loses both, the honest result is published and the
claim is cut. No endpoint, subset, genre slice, or judge subset may be
promoted after the fact to rescue a loss. Genre slices may be shown as
exploration only, labelled as such.

## Caveats that ship with any result

- Twelve items is a small sample. One item swinging moves a share by
  about 8 percentage points at item level. Results are a signal, not a
  proof of a general edge.
- The corpus was written by the same team that built Just-Humanize. The
  drafts, genres, and fact traps reflect that team judgement. A corpus
  written by an opponent could rank arms differently.
- Judges may be models. Model judges have their own taste and may favour
  text that resembles their own output. Judge identity is published so
  readers can weigh this.
- One model, one run, one date. A different model or a later version of
  any skill can change the ranking. Skill hashes and model version are
  published with the result.
- The fact list is a human judgement of what matters in each draft. A
  reader who cares about a detail left off the list would count
  differently. The lists are published so that judgement can be checked.
- Meaning counts treat every instance alike. One invented promise can
  matter more than three dropped hedges. Category totals and raw quotes
  are published so severity can be judged by the reader.
- Reference numbers published by other projects used their own corpus,
  judges, and method. They are prior work, cited as such, and are never
  mixed into this run totals.

## Detectors

No detector is run in this protocol, paid or free. No result here
supports a claim that any rewrite passes, fails, or evades an AI text
detector. The README states plainly that no such promise is made. If a
future study wants detector data, it needs its own frozen protocol and
its own caveats, because detector scores move without the text changing.

## Reproduction

Inputs the organiser prepares:

- `outputs/<arm>/<item>.txt`: the 48 raw rewrites, one file per arm per
  item, item names matching the corpus file names without `.md`.
- `corpus/`: the frozen corpus, used for originals and fact lists.

Commands, from the evidence folder:

```bash
python3 scripts/make_packs.py --outputs outputs --corpus corpus \
  --out packs --seed 20261218 --judges 3 --auditors 2
# Judges and auditors work from packs/. Ballots and audit records are
# saved as ballots.jsonl and audits.jsonl in the formats above.
python3 scripts/tally.py --key packs/key.private.json \
  --ballots ballots.jsonl --audits audits.jsonl \
  --out results.json --table RESULTS.md
```

Published with the result: this method, the corpus with fact lists, the
48 raw outputs, the seed and key, all ballots, all audit records with
quotes, `results.json`, and the run log with model, settings, dates, and
skill hashes. Anything withheld is named, with the reason.
