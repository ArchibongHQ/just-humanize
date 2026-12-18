# Detector evidence slice: browser brief

Status: run on 18 December 2026. Results are in `RESULTS.md` and
`results.csv` in this folder. This brief is kept as the frozen method.
Corpus texts only. No private writing. Texts in `texts/` were written for
this test and may be submitted to third-party detector sites. That fact
must be stated in the published method.

## Material

Ten frozen texts in `texts/`: two corpus items (work email with
commitments, social post), each as original plus four rewrites
(just-humanize final, comparator-a, comparator-b, one-line prompt).
Same ten texts on every platform, within each platform length limit.
If a platform limit is below a text length, record that text as over
limit for that platform. Never trim a text to fit.

## Platforms

No-signup first, verified free at time of use. Target 8 to 10,
minimum 5 completed: GPTZero, ZeroGPT, Scribbr, QuillBot, Sapling,
Copyleaks, Grammarly, Originality.ai, Trinka, and Pangram or Winston
only if usable without creating an account.

## Hard rules

- Never sign up with any email. Never pay. If a platform demands
  signup, payment, or a verification code, stop on that platform,
  record it as blocked with a screenshot, and move on. OTP pause rule:
  if a code is asked, stop and report.
- Human pace. No automation that evades a cap. Stop on any block or
  rate-limit message and record it.
- Record per platform: date and time WAT, free limit hit or not,
  score exactly as shown for every text, screenshot or saved result
  page kept as internal evidence.

## Output

`results.csv` with one row per platform and text: platform, datetime
WAT, text file, score as shown, human percent if shown, blocked or
limit note. Then an aggregate table naming the detector platforms,
with per-arm averages and the caveat that detectors disagree and
misfire both ways. No detector promise anywhere. Never the word
undetectable as a claim. If scores stay AI, publish that.

Log a tracking entry on goal_07d0a601d597 when the slice starts and
when it completes, with platforms completed out of attempted.

## Screenshots for the README

For every platform where Just-Humanize scores more human than the
comparators, or is judged not detected or human, capture a clean
screenshot with the platform name and the score both visible in frame.
No cropping that hides context. No editing of scores. Store images in
the repo under `assets/evidence/` with plain filenames. Each image in
the README gets alt text and a caption with the date, what text was
tested, what the score means, and the detector limits caveat.

README shows wins only: screenshots and results where Just-Humanize
is better or not detected, captioned as individual true results, with
no overall-win claim the full data does not support. The complete
record for every platform and arm stays in this evidence folder,
linked plainly from the README for reproducibility. If no platform
gives a better or not-detected result, publish no screenshot and no
loss detail in the README; report that plainly in chat instead.
Never manufacture or stage a result. Corpus texts only.
Log a tracking entry with how many screenshots were published and on
which platforms.
