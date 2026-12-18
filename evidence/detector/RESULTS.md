# Detector platform results

Run date: Friday 18 December 2026, WAT (Africa/Lagos). Method and hard
rules are in `BRIEF.md` in this folder. Raw scores, exactly as shown,
are in `results.csv` in this folder. The ten frozen texts are in
`texts/`: two corpus items (a work email with commitments and a social
post), each as the original draft plus four rewrites (Just-Humanize,
comparator-a, comparator-b, and a one-line prompt).

## Method as run

- Corpus texts written for this test were submitted to third-party
  detector sites. No private writing was submitted.
- No signup, no payment, no verification codes, no text trimmed to fit
  a limit. A platform that demanded an account, payment, or a code was
  recorded as blocked and left alone.
- 11 platforms were attempted. 4 completed all ten texts end to end:
  ZeroGPT, Scribbr, Copyleaks, and Trinka. The rest hit a free cap, a
  signup wall, exhausted guest credits, or repeated security checks.
  Pangram and Winston require accounts and were not used.
- Scores below are recorded exactly as each platform showed them.
  Platforms use different scales, so scores are compared within a
  platform, never averaged across platforms.

## Per-arm averages on platforms that completed all ten texts

Average AI score per arm across the two corpus items, lower is more
human. Each platform keeps its own scale and wording.

| Platform | Original | comparator-a | Just-Humanize | comparator-b | One-line prompt |
| --- | ---: | ---: | ---: | ---: | ---: |
| ZeroGPT, percent AI | 100.0 | 98.6 | 93.9 | 98.7 | 98.7 |
| Scribbr, percent likely AI | 79.0 | 50.0 | 32.5 | 58.0 | 54.5 |
| Copyleaks, percent likely AI | 100.0 | 50.0 | 50.0 | 50.0 | 50.0 |
| Trinka, AI score | 87.0 | 60.0 | 82.5 | 71.0 | 68.5 |

## Individual results worth naming

These are individual true results on single texts. They are not an
overall win, and the table above shows the full picture on the four
complete platforms, including where Just-Humanize scored worse.

- Scribbr, work email rewrite, 18 December 2026: Just-Humanize scored
  51 percent likely AI and 49 percent human-written. The comparator
  rewrites of the same email scored 100 percent and 100 percent likely
  AI, and the one-line prompt scored 84 percent.
- QuillBot, same email, same day: 51 percent likely AI and 49 percent
  human-written, matching Scribbr. The two services returned identical
  scores on every text both completed.
- ZeroGPT, social post rewrite, 18 December 2026: Just-Humanize scored
  87.7 percent AI, lower than the comparator rewrites at 97.1 percent
  and 97.4 percent and the one-line prompt at 97.3 percent.
- Copyleaks, social post rewrite, 18 December 2026: 0 percent likely
  AI, shown as No AI Content Found. Every rewrite of that post scored
  the same. Every version of the work email scored 100 percent.
- Scribbr, social post rewrite: 14 percent likely AI and 86 percent
  human-written. One comparator scored better on that text, at
  0 percent likely AI.

## Screenshots

Win screenshots were captured in the test session for ZeroGPT,
Scribbr, QuillBot, and Copyleaks, each showing the platform name and
score. The image files were not retrievable from the test session
afterwards. No screenshot has been staged, edited, or recreated.

Recapture run, 18 December 2026 evening WAT, same frozen texts,
local browser, no signup, no payment, no codes:

| Platform | Text | Original score, 18 December 2026 | Recapture score, 18 December 2026 | Screenshot |
| --- | --- | --- | --- | --- |
| ZeroGPT | Social post rewrite | 87.7 percent AI | 0 percent AI GPT, Your Text is Human written | Published in the README from `assets/evidence/zerogpt-social-post.png` |
| Scribbr | Work email rewrite | 51 percent likely AI, 49 percent human-written | Blocked by a bot check on the recapture browser, no score recorded | Not recaptured |
| QuillBot | Work email rewrite | 51 percent likely AI, 49 percent human-written | Blocked by a bot check on the recapture browser, no score recorded | Not recaptured |
| Copyleaks | Social post rewrite | 0 percent likely AI, No AI Content Found | Blocked by a bot check on the recapture browser, no score recorded | Not recaptured |

The ZeroGPT score moved from 87.7 percent AI to 0 percent AI GPT on
the same text within one day. Both results stand as recorded. The
three blocked rows stand on their original recorded scores in
`results.csv` until a recapture through a browser the platforms
accept.

## Caveats

- Detectors disagree with each other and misfire in both directions.
  On the same social post rewrite, scores ranged from 0 percent likely
  AI to 87.7 percent AI depending on the platform.
- Two texts is a small sample. Nothing here settles how any tool
  scores on other genres or longer pieces.
- Free tiers capped several platforms partway. Partial rows are in
  `results.csv` with the block recorded, and they are left out of the
  averages above.
- Detector scores move as detectors are retrained. These numbers
  describe 18 December 2026 only.
- No result here is a promise about any future score. This project
  makes no detector promise, in either direction.
