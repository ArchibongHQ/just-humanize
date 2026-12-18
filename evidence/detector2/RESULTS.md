# Detector rerun results, updated skill and cover letter

Run date: Friday 18 December 2026, 18:32 to 19:50 WAT (Africa/Lagos).
Baseline: `../detector/results.csv` and `../detector/RESULTS.md`, same
day. Texts: the updated Just-Humanize work email and social post in
`../detector/texts/`, the five cover letter texts in
`../cover-letter/texts/` (see `../cover-letter/MANIFEST.md`), and the
baseline Just-Humanize email and social post rescanned the same evening
for comparison. Raw rows, exactly as shown, are in `results.csv` in
this folder.

## Method as run

- Corpus texts written for this test were submitted to third-party
  detector sites through a local browser. No private writing was
  submitted.
- No signup, no payment, no verification codes, no text trimmed to fit
  a limit. A platform that blocked the browser, demanded an account,
  or returned no result was recorded as blocked and left alone after
  at most one retry.
- 9 platforms were attempted. 1 completed all nine texts: ZeroGPT.
  Scribbr, Copyleaks, and QuillBot presented a Cloudflare security
  verification to the local browser. Trinka loaded but returned
  "An error occurred, please try again" on submit. GPTZero accepted
  the text and returned no result. Sapling, Grammarly, and
  Originality.ai failed to load through the local browser tunnel,
  including after a relay and browser restart.
- Scores are recorded exactly as each platform showed them. Blocked
  rows carry the reason and no score. Nothing was estimated.

## Baseline against updated, same items

Mean AI score across the work email and the social post, lower is
more human. Only ZeroGPT completed both versions in this rerun, so
only ZeroGPT can be compared. The other three baseline platforms
(Scribbr, Copyleaks, Trinka) were blocked in this browser, and their
baseline numbers stand unrepeated.

| Platform | Baseline Just-Humanize mean | Updated Just-Humanize mean | Same-evening baseline rescan mean |
| --- | ---: | ---: | ---: |
| ZeroGPT, percent AI | 93.9 (email 100, social 87.7) | 95.2 (email 100, social 90.4) | 93.9 (email 100, social 87.7) |

The updated texts scored worse on the one platform that completed:
the email stayed at 100 percent AI and the social post moved from
87.7 to 90.4 percent AI. The same-evening rescan of the baseline
social post returned 87.7 percent AI again, after a recapture earlier
the same day returned 0 percent AI GPT for the same text (recorded in
`../detector/RESULTS.md`). That spread is detector variance, and it
is larger than the change measured here.

## Cover letter

| Platform | Original | Just-Humanize | comparator-a | comparator-b | One-line prompt |
| --- | ---: | ---: | ---: | ---: | ---: |
| ZeroGPT, percent AI | 100 | 100 | 100 | 100 | 100 |

Every cover letter arm scored 100 percent AI on the one platform
that completed. The Just-Humanize cover letter was not more human
than the comparators on any completed platform. The meaning audit in
`../cover-letter/MANIFEST.md` was already clean for every arm, so
the tie is a detector result, not a meaning failure.

## Baseline recapture pairs

The three baseline win rows whose screenshots could not be recaptured
earlier were attempted again in this rerun, explicitly:

| Platform | Text | Original score | This rerun | Screenshot |
| --- | --- | --- | --- | --- |
| Scribbr | Work email rewrite | 51 percent likely AI, 49 percent human-written | Blocked by a Cloudflare bot check, no score recorded | Not recaptured |
| QuillBot | Work email rewrite | 51 percent likely AI, 49 percent human-written | Blocked by a Cloudflare bot check, no score recorded | Not recaptured |
| Copyleaks | Social post rewrite | 0 percent likely AI, No AI Content Found | Blocked by a Cloudflare bot check, no score recorded | Not recaptured |

No new win screenshot is published from this rerun, because no new
score was a win and the three recaptures were blocked. The ZeroGPT
screenshot already in the README is unchanged.

## Verdict against the pre-registered bar

The bar, fixed before the run: the updated mean AI score lower than
the baseline Just-Humanize mean on four complete platforms on the
same items, and the cover letter more human than the comparators on
at least half of completed platforms, with the meaning audit already
clean.

The bar was not met. One platform completed, not four. On that
platform the updated mean was higher, not lower (95.2 against 93.9).
The cover letter tied at 100 percent AI on the one completed
platform, so it was more human on zero of one. The meaning audit
stayed clean. The bar was not moved after the results.

## Caveats

- One completed platform is not a bench. The blocked platforms may
  score these texts differently in a browser they accept. Nothing
  here settles that either way.
- Detectors disagree and move. The same social post scored 0, 87.7,
  and 87.7 percent AI on ZeroGPT within one day.
- Three texts is a small sample, and every score here describes
  18 December 2026 only.
- No result here is a promise about any future score. This project
  makes no detector promise, in either direction.
