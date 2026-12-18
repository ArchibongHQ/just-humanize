# Genre detector results

Run date: 18 December 2026, WAT (Africa/Lagos). Texts: the 15 frozen
genre texts in `DETECTOR-BRIEF.md`, three items (14 official letter,
15 work email, 16 resume sections), each as the original plus four
rewrites. Corpus texts written for this test were submitted to free
detector platforms. No signup, no payment, no verification codes, no
text trimmed.

45 of 75 tests completed. Scribbr, ZeroGPT, and Copyleaks each scored
all 15 texts. Trinka was capped at 0 of 10 sessions remaining today
and QuillBot reported no free scans left today, so those 30 tests are
recorded as blocked with the reason, in the order they would have run.
Raw rows are in `detector-results.csv` in this folder.

Scores below are percent AI, exactly as each platform showed them.
Lower is more human.

## Scribbr, percent likely AI

| Item | Original | Just-Humanize | One-line | Comparator-a | Comparator-b |
| --- | ---: | ---: | ---: | ---: | ---: |
| 14 official letter | 92 | 40 | 58 | 53 | 34 |
| 15 work email | 100 | 100 | 100 | 80 | 78 |
| 16 resume sections | 85 | 17 | 15 | 34 | 75 |

## ZeroGPT, percent AI

| Item | Original | Just-Humanize | One-line | Comparator-a | Comparator-b |
| --- | ---: | ---: | ---: | ---: | ---: |
| 14 official letter | 100 | 100 | 100 | 100 | 100 |
| 15 work email | 77.9 | 100 | 100 | 100 | 0 |
| 16 resume sections | 100 | 100 | 100 | 100 | 100 |

## Copyleaks, percent AI

| Item | Original | Just-Humanize | One-line | Comparator-a | Comparator-b |
| --- | ---: | ---: | ---: | ---: | ---: |
| 14 official letter | 100 | 0 | 0 | 0 | 0 |
| 15 work email | 100 | 100 | 100 | 100 | 100 |
| 16 resume sections | 0 | 0 | 100 | 100 | 100 |

## Blocked platforms

- Trinka: capped, 0 of 10 sessions remaining today. All 15 texts
  untested.
- QuillBot: capped, no free scans left today. All 15 texts untested,
  resume texts first in the recorded order.

## Win bar verdict

The bar was fixed before the run: per genre, per platform, the
Just-Humanize rewrite scores more human than both comparator rewrites
of the same item. A tie is not a win.

- Resume sections, Scribbr: win. Just-Humanize 17 percent likely AI,
  83 percent human-written, against comparator-a at 34 and
  comparator-b at 75.
- Resume sections, Copyleaks: win. Just-Humanize 0 percent AI, shown
  as No AI Content Found, against both comparators at 100.
- Resume sections, ZeroGPT: no win. Every arm scored 100.
- Official letter: no win on any completed platform. On Scribbr,
  comparator-b at 34 beat Just-Humanize at 40. On Copyleaks all
  rewrites tied at 0. On ZeroGPT all arms scored 100.
- Work email: no win on any completed platform. Just-Humanize scored
  100 on all three, behind both comparators on Scribbr and behind
  comparator-b on ZeroGPT.
- Trinka and QuillBot: untested, capped. No verdict.

Two wins from nine genre and platform pairs tested. That is the whole
result, and it supports no overall claim. Detectors disagree with
each other and misfire in both directions: the resume original scored
0 percent AI on Copyleaks and 85 percent likely AI on Scribbr in the
same run. No score here supports a promise about any future score.

Win screenshots, captured in the run session and converted from the
session PDF captures without editing the score or platform name, are
published in the README: `assets/evidence/scribbr-resume.png` and
`assets/evidence/copyleaks-resume.png`. Platform name and score are
readable in both.
