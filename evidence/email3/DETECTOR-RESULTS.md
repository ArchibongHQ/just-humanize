# Email round 3 detector results

Run date: 18 December 2026, WAT (Africa/Lagos). Texts: the final
fixed Just-Humanize emails for items 31 to 35 in
`outputs/just-humanize-fixed/`, the unchanged Just-Humanize item 36,
and the comparator-a and comparator-b rewrites of items 31 to 36, as
listed in `DETECTOR-BRIEF.md`. Six email items, three arms, three
free detector platforms, 54 planned tests. No signup, no payment, no
verification codes, no text trimmed.

51 of 54 tests completed with a score. Copyleaks hit its free scan
limit at about 23:49 WAT: the comparator-b text for item 34 returned
no score, and the comparator-b texts for items 35 and 36 were not
submitted. Raw rows, including the capped and not submitted rows,
are in `detector-results.csv` in this folder.

Run windows, approximate, WAT on 18 December 2026: ZeroGPT about
23:21 to 23:25, Scribbr about 23:27 to 23:37, Copyleaks about 23:42
to 23:49.

Scores below are percent AI, exactly as each platform showed them.
Lower is more human. Scribbr also showed a human-written share,
recorded in the CSV as percent_human.

## Scribbr, percent likely AI

| Item | Just-Humanize | Comparator-a | Comparator-b | Verdict |
| --- | ---: | ---: | ---: | --- |
| 31 payment reminder | 48 | 44 | 100 | No win. Comparator-a scored lower |
| 32 meeting reschedule | 23 | 100 | 93 | Win |
| 33 price increase | 32 | 85 | 31 | No win. Comparator-b scored lower by 1 point |
| 34 refund confirmation | 100 | 97 | 97 | No win |
| 35 event invitation | 36 | 41 | 42 | Win |
| 36 onboarding welcome | 29 | 56 | 47 | Win |

Scribbr human-written shares for the Just-Humanize texts, as shown:
item 31, 52 percent; item 32, 77 percent; item 33, 68 percent; item
34, 0 percent; item 35, 64 percent; item 36, 71 percent.

## Copyleaks, percent AI

| Item | Just-Humanize | Comparator-a | Comparator-b | Verdict |
| --- | ---: | ---: | ---: | --- |
| 31 payment reminder | 100 | 100 | 100 | Tie, no win |
| 32 meeting reschedule | 100 | 100 | 100 | Tie, no win |
| 33 price increase | 100 | 100 | 100 | Tie, no win |
| 34 refund confirmation | 100 | 100 | No score, free scan limit | No win |
| 35 event invitation | 100 | 100 | Not submitted | No win |
| 36 onboarding welcome | 100 | 100 | Not submitted | No win |

## ZeroGPT, percent AI

| Item | Just-Humanize | Comparator-a | Comparator-b | Verdict |
| --- | ---: | ---: | ---: | --- |
| 31 payment reminder | 100 | 100 | 100 | Tie, no win |
| 32 meeting reschedule | 100 | 100 | 100 | Tie, no win |
| 33 price increase | 100 | 100 | 100 | Tie, no win |
| 34 refund confirmation | 100 | 100 | 100 | Tie, no win |
| 35 event invitation | 46.3 | 100 | 100 | Win |
| 36 onboarding welcome | 100 | 100 | 100 | Tie, no win |

## Win bar verdict

The bar was fixed before the run: per item, per platform, the
Just-Humanize rewrite scores more human than both comparator
rewrites of the same item. A tie is not a win.

- Scribbr: wins on 3 of 6 items. Item 32, 23 percent likely AI
  against 100 and 93. Item 35, 36 against 41 and 42. Item 36, 29
  against 56 and 47. No win on items 31, 33, or 34. Item 33 missed
  by 1 point.
- Copyleaks: 0 wins. Every completed score was 100 percent AI, and
  the free scan limit stopped the run before the last three
  comparator-b texts could be scored.
- ZeroGPT: win on 1 of 6 items. Item 35, 46.3 percent AI against
  100 and 100. Every other text on this platform scored 100.

Screenshots of the four winning Just-Humanize result pages are in
`assets/evidence/` at the repository root and shown in the README
evidence section. Each shows the platform, the score, and the email
text as submitted. No screenshot has been staged, edited, or
recreated. Cropping to the result area and resizing for the page are
the only changes.

## Limits

- Six short emails is a small sample, tested on one evening. These
  scores describe that run only.
- The three platforms disagree with each other on the same texts.
  Scribbr scored several texts mostly human-written while Copyleaks
  and ZeroGPT scored the same texts 100 percent AI. That spread is a
  limit of the detectors, not a property of the texts.
- Detector scores move without the text changing, as detectors are
  retrained and thresholds shift.
- No result here supports a promise that any rewrite will pass,
  fail, or evade an AI text detector in future. This project makes
  no detector promise. See the Detector truth section of the README.
- The blind judging and meaning audit results for this email round
  are in `RESULTS.md` in this folder. Detector scores do not measure
  whether a rewrite kept the facts. The meaning audit does.
