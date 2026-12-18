# Detector rerun results, managed browser session

Run date: Friday 18 December 2026, 20:06 to 20:10 WAT (Africa/Lagos).
Texts: the same nine frozen texts as `../detector2/`, namely the
baseline and updated work email, the baseline and updated social
post, and the five cover letter arms. Recorded scores and corpus
texts are unchanged by later example or profile work. Raw rows are
in `results.csv` in this folder.

## Method as run

- Corpus texts written for this test were submitted to third-party
  detector sites in a managed browser session. No private writing
  was submitted.
- No signup and no payment. A platform that blocked the browser or
  had no free scans left was recorded as blocked, with its reason.
- Scribbr completed all nine texts. Copyleaks, Trinka, and QuillBot
  were blocked, each for the reason in the table below.
- Scores are percent likely AI, recorded exactly as shown. Blocked
  rows carry the reason and no score. Nothing was estimated.

## Scribbr, percent likely AI

| ID | Text | Score |
| --- | --- | ---: |
| T1 | Baseline work email | 51 |
| T2 | Updated work email | 100 |
| T3 | Baseline social post | 14 |
| T4 | Updated social post | 0 |
| T5 | Cover letter, original | 63 |
| T6 | Cover letter, Just-Humanize | 0 |
| T7 | Cover letter, comparator-a | 9 |
| T8 | Cover letter, comparator-b | 0 |
| T9 | Cover letter, one-line prompt | 50 |

## Blocked platforms

| Platform | Outcome |
| --- | --- |
| Copyleaks | Blocked by a Cloudflare verify-human check on T1. The remaining texts were not attempted. |
| Trinka | Blocked. No free sessions remaining, shown as 0 of 10. |
| QuillBot | Blocked. No free scans left. |

## Verdict

Mean across the email and social post on Scribbr: baseline 32.5
percent likely AI, updated 50 percent. The updated pair scored
worse, driven by the updated email at 100 against the baseline at
51. The updated social post improved, from 14 to 0.

On the cover letter, Just-Humanize scored 0, tied with comparator-b
at 0, ahead of comparator-a at 9, the one-line prompt at 50, and the
original at 63. That is a tie for best, not an outright win.

The pre-registered improvement bar was not met. No qualifying
outright win came from this rerun, and no screenshot is published as
an outright win. Individual dated results may be shown as exactly
that: one text, one platform, one day. They support no overall
claim and no detector promise.
