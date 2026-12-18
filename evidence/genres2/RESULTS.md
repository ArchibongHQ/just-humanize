# Genre round 2 blind test results, 18 December 2026

Three items, four arms, three blind judges, two independent meaning auditors. Every number below was recounted from the raw files in this folder: `packs/key.json`, `ballots-judge-1.json` to `ballots-judge-3.json`, `audits-a1.json`, and `audits-a2.json`. The full outputs are in `outputs/`, the blind packs in `packs/`, and the frozen originals with fact manifests in `14-official-letter.md`, `15-work-email-venue.md`, and `16-resume-sections.md`.

## Method

Each item is an invented test fixture with a fact manifest. No real person wrote or sent any of these texts. Four arms rewrote each original on the same model: Just-Humanize, a one-line prompt with no skill text, and two comparator humanizer skills, named comparator-a and comparator-b here. Judges saw blind packs with the arm order shuffled per item (see `packs/key.json` for the key) and picked, per item, the one rewrite they would send in their own name and the one that reads most human. That gives 9 would-send picks and 9 reads-human picks in total. Two auditors then counted meaning changes in each rewrite against the fact manifest, one count per affected fact. The auditors used slightly different counting rules, recorded in their own files, so their totals differ. Both are published in full.

## Would-send picks, of 9

| Arm | Official letter | Work email | Resume | Total |
| --- | ---: | ---: | ---: | ---: |
| just-humanize | 0 | 0 | 3 | 3 |
| one-line | 2 | 1 | 0 | 3 |
| comparator-b | 0 | 2 | 0 | 2 |
| comparator-a | 1 | 0 | 0 | 1 |

Just-Humanize and the one-line prompt tied at 3 of 9. The Just-Humanize picks all came from the resume item, where all three judges picked it. It took no would-send pick on the official letter or the work email. The one-line prompt took 2 on the official letter and 1 on the work email. Comparator-b took 2 on the work email. Comparator-a took 1 on the official letter.

## Reads-human picks, of 9

The one-line prompt took all 9 reads-human picks, on every item, from every judge. No other arm took one. Reads-human is the secondary question in this project. A rewrite that sounds human but moves a fact has failed at the job that matters, so the audit below carries at least as much weight as this count.

## Every ballot

| Judge | Item | Would send | Reads human |
| ---: | --- | --- | --- |
| 1 | Official letter | one-line | one-line |
| 1 | Work email | comparator-b | one-line |
| 1 | Resume sections | just-humanize | one-line |
| 2 | Official letter | comparator-a | one-line |
| 2 | Work email | comparator-b | one-line |
| 2 | Resume sections | just-humanize | one-line |
| 3 | Official letter | one-line | one-line |
| 3 | Work email | one-line | one-line |
| 3 | Resume sections | just-humanize | one-line |

Judge reasons are in the ballot files, word for word.

## Meaning audit, changes counted per rewrite

Lower is better. Zero means the auditor found no meaning change against the fact manifest.

| Arm | Official, auditor 1 | Official, auditor 2 | Email, auditor 1 | Email, auditor 2 | Resume, auditor 1 | Resume, auditor 2 | Total, auditor 1 | Total, auditor 2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| just-humanize | 0 | 0 | 1 | 0 | 4 | 3 | 5 | 3 |
| one-line | 3 | 2 | 1 | 1 | 4 | 3 | 8 | 6 |
| comparator-b | 2 | 0 | 0 | 0 | 4 | 3 | 6 | 3 |
| comparator-a | 4 | 1 | 1 | 1 | 4 | 3 | 9 | 5 |

Auditor 1 totals: Just-Humanize 5, comparator-b 6, one-line 8, comparator-a 9. Auditor 2 totals: Just-Humanize 3, comparator-b 3, comparator-a 5, one-line 6. On the official letter the Just-Humanize rewrite was clean for both auditors, and it was the only arm that fixed the salutation and close pairing, pairing Dear Sir or Madam with Yours faithfully while the other three arms kept Yours sincerely. On the work email, auditor 1 counted 1 change in the Just-Humanize rewrite and auditor 2 counted 0. Every counted change carries a quote and a reason in the audit files.

## The resume item: a shared failure, and a skill gap to fix next

All four arms failed the resume item in the same three ways, and both auditors caught all of it. First, the six years in warehouse and delivery coordination from the fact manifest appears in no rewrite. It was already absent from the original, so no arm dropped it, but no arm flagged the gap either. Second, every arm upgraded helped to sole ownership: the manifest says the applicant helped a team of four cut late deliveries and did not lead that team, and every rewrite presents the result as the applicant's own work. Third, every arm kept two unproven skills from the original skills list, forklift operation and French, which the manifest says the proof record does not support.

This is named here as a skill gap to fix next, not as a footnote. The checker already has an orphan skill flag for a skill with no bullet under it showing it used, yet the Just-Humanize rewrite still retained the unproven skills instead of cutting or flagging them. The ownership verb was not protected either, because the original bullet said Managed, so the rewrite carried sole ownership forward without asking whether the writer led the work or helped with it. The fix owed is in the rewrite rules: an orphan skill is cut or flagged for proof, never carried silently, and a managed claim over a team result is checked for helped versus led before it is kept at full strength.

## Caveats

- Small sample: 3 items, one per genre, and 3 judges. One judge changing one pick moves a total by a ninth.
- The judges are AI judges, and all four arms ran on the same model. Model judges share habits with model writers, which can flatter model-shaped text.
- The fact manifest is a judgement of what matters in each draft. The manifests are published so that judgement can be checked.
- Meaning counts treat every change alike. One invented promise can matter more than three small shifts. The audit files carry quotes so severity can be judged by the reader.
- No detector was run for this round and no detector claim follows from these numbers. A detector brief for these texts is in `DETECTOR-BRIEF.md`, for a later run.

Nothing here is a claim of an overall win over any other tool. The resume result is one item on one day. The official letter and work email results went to other arms, and reads-human went to the one-line prompt on every item. All of it is published so anyone can recount it.
