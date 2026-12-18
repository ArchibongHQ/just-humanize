# Email round 1 blind test results, 18 December 2026

Six fresh email items, five arms, three blind judges, two meaning
auditors, and a two item regression mini run. Every number below
was recounted from the raw files in this folder by
`scripts/run.py tally`: `packs/key.json`,
`ballots-judge-1.json` to `ballots-judge-3.json`,
`audits-a1.json`, and `audits-a2.json`. The outputs are in
`outputs/`, the blind packs in `packs/`, and the frozen originals
with fact manifests in `corpus/`. Method and limits are in
`MANIFEST.md`. One limit belongs up front: generation, judging,
and auditing ran as separated passes by one agent on one model,
not as fresh sessions. The packs were anonymised and shuffled
per judge, and the key stayed shut until the ballots were locked.

## Would-send picks, of 18

| Arm | Delay apology | Request | Follow-up | Support reply | Internal update | Cold outreach | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| jh-warmth, experimental | 2 | 2 | 1 | 2 | 2 | 2 | 11 |
| comparator-b | 1 | 1 | 1 | 1 | 1 | 1 | 6 |
| jh-current, shipped | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| comparator-a | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| one-line | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

The experimental warmth arm took 11 of 18 would-send picks. The
shipped skill, jh-current, took 1 of 18. Comparator-b took 6 of
18, one on every item, all from the same judge. Comparator-a and
the one-line prompt took none.

## Reads-human picks, of 18

Comparator-b took 13 of 18 reads-human picks and the one-line
prompt took 5. Neither Just-Humanize arm took one, and neither
did comparator-a. Reads-human is the secondary question in this
project, but a shutout is a shutout: on these six emails, the
shipped skill and its warmth variant read less human to these
judges than the warmer, looser arms, even where judges would
send them. Would-send and reads-human split cleanly here, and
both halves are published.

## The warmth effect, stated separately

The warmth arm is the shipped skill plus an entailed warmth
budget: at most two warm moves, each entailed by the relationship
and situation, no invented facts, commitments, familiarity, or
praise. Its texts sit close to the shipped arm by design, so the
gap between 11 of 18 and 1 of 18 is close to a pure warmth
effect: one acknowledgement, thanks, or greeting that the
situation already owes, added where the shipped skill adds
nothing. Judges choosing between near twins picked the warmer
twin on five items out of six, twice each.

The guard held. Both auditors audited every added warm move in
the warmth arm, six moves in total, and both judged all six
entailed, with zero invented warmth extras and zero meaning
changes. That is the run 3 failure mode, warm extras invented to
sound human, checked move by move and not found. The moves and
the reasons are in the `warmth_audit` field of both audit files.

That does not show the warmth budget belongs in the shipped
skill. The arm is experimental, the sample is six items,
the passes were separated rather than fresh, and reads-human
went the other way. It shows a sendability gain worth a second
round on fresh items before any rule changes.

## Meaning audit, email items, changes counted

Lower is better. Zero means the auditor found no meaning change
against the fact manifest. Auditor 1 ran strict, counting modal,
actor, intensity, added warmth, and added commitment changes.
Auditor 2 ran lenient, counting fact, modal, commitment, and
clearly added warmth changes.

| Arm | Auditor 1, of 6 rewrites | Auditor 2, of 6 rewrites |
| --- | ---: | ---: |
| jh-current | 0 | 0 |
| jh-warmth, experimental | 0 | 0 |
| comparator-a | 0 | 0 |
| comparator-b | 8 | 4 |
| one-line | 16 | 6 |

Both Just-Humanize arms and comparator-a were clean on all six
emails for both auditors: no moved date, price, condition,
actor, apology, or modal. Comparator-b moved meaning on every
item under the strict pass, mostly by adding warmth or a small
commitment the source does not make, such as congratulations in
cold outreach and a promise to look again in a support reply.
The one-line prompt moved meaning most, adding thanks, raising
apology intensity, and promising outcomes. Every counted change
carries a quote in the audit files.

## Checker metrics, email items, means per email

Core words exclude the subject, greeting, sign-off, and name.
Full per item numbers are in `metrics.csv`.

| Arm | Core words | Sentence mean | Contractions, total | Apologies, total | Subject words | Checker flags, total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| original | 163.2 | 24.6 | 0 | 2 | 1.5 | 55 |
| jh-current | 72.2 | 12.7 | 18 | 2 | 6.8 | 0 |
| jh-warmth, experimental | 76.0 | 12.4 | 17 | 2 | 6.8 | 0 |
| comparator-a | 76.2 | 13.5 | 0 | 2 | 6.5 | 0 |
| comparator-b | 76.2 | 13.9 | 24 | 2 | 5.8 | 0 |
| one-line | 89.3 | 13.5 | 22 | 2 | 5.0 | 2 |

Every arm kept the apology count exact at 2, one on the delay
apology and one on the support reply, and added none elsewhere.
Both Just-Humanize arms landed inside the email core band of 50
to 125 words on every item, with subjects near seven words and
zero checker flags. Two honest misses: the shipped arm used only
two contractions on the follow-up item, under its own floor of
three, and the warmth arm did the same there and on cold
outreach. The checker flagged neither. Comparator-a used no
contractions at all and still took no would-send pick, which
fits the earlier rounds: clean and formal loses to clean and
warm.

The rewrites land near 45 percent of the original
word count, under the general 65 to 90 percent band, because
these originals are padded on purpose and the locks alone land
short. The email core band governed, as the skill directs.

## Regression mini run: resume and cover letter

Two fresh items, jh-current against comparator-b, three blind
judges, both auditors. Would-send went 4 of 6 to jh-current, two
picks on the resume and two on the cover letter. Reads-human
went 6 of 6 to comparator-b. Meaning changes: jh-current 2 for
both auditors, comparator-b 6 strict and 5 lenient.

The shared fault is ownership. Both originals say the writer
managed a team project, both manifests say the writer helped and
did not lead, and both arms carried managed forward. No arm can
see the manifest, so the fault is carried, not created, and it
is counted anyway because the audit runs against the manifest.
Where the arms split, the shipped skill cut the two resume
skills with no proof under them, payroll and Spanish, and kept
can start exact on the cover letter. Comparator-b kept both
unproven skills and weakened can to could. The email pack did
not break the job application packs on this mini run. Two items
is a smoke test, not proof.

## README verdict

No README change from this round. The shipped skill took 1 of 18
email would-send picks, which is not a tied or won email result,
and the warmth arm that won is experimental and unshipped.
Claiming its number for the product would be exactly the kind of
claim this evidence folder exists to prevent.

## Caveats

- Small sample: 6 email items, 3 judges, 2 regression items. One
  judge changing one pick moves a total by an eighteenth.
- Separated passes, one agent, one model, for generation,
  judging, and auditing. Packs were anonymised and shuffled and
  the key stayed shut until ballots locked, but fresh sessions
  would be stronger. Comparator-b took all six of its would-send
  picks from one judge, which is what judge taste looks like at
  this size.
- The warmth arm texts sit close to the shipped arm by design,
  so the warmth gap is measured between near twins. A round
  where the arms write more independently could move it.
- Meaning counts treat every change alike. One invented promise
  can matter more than three small shifts. The audit files carry
  quotes so severity can be judged by the reader.
- No detector was run for this round and no detector claim
  follows from these numbers. A detector brief for these exact
  texts is in `DETECTOR-BRIEF.md`, for a later run.

Nothing here is a claim of an overall win over any other tool.
The shipped skill kept meaning exact and lost would-send on
email. The experimental warmth budget won would-send and kept
meaning exact, and lost reads-human with everything else in its
family. All of it is published so anyone can recount it.
