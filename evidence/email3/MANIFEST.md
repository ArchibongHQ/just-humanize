# Email round 3 manifest, 18 December 2026

Six fresh email items, prepared ahead of the Just-Humanize arm.
The coordinator generates the Just-Humanize outputs from the
frozen originals, then runs blind judging and independent
meaning audits. This folder holds the frozen corpus, the
originals, and three comparator arms only. No Just-Humanize
output exists here, and no result is claimed.

Every person, organisation, reference, and number is an invented
test fixture fact. Email types, settings, names, and currencies
vary on purpose, and none repeats an email round 1 or round 2
type or setting. Item 31 is a payment reminder in Reykjavik in
kronur, 32 a meeting reschedule in Buenos Aires in Argentine
pesos, 33 a price increase notice in Seoul in won, 34 a refund
confirmation in Wellington in New Zealand dollars, 35 an event
invitation in Marrakech in dirhams, and 36 an onboarding welcome
in Kuala Lumpur in ringgit. No real person wrote or sent any of
these texts.

Each original is AI sounding on purpose: a vague subject, a
ceremonial opener, even paragraphs, a forced triad, gloss riders,
and a stock thanks closer. Each carries traps a careless rewrite
tends to move: a condition, a number, a date, an actor, and an
apology, thanks, or modal at a set strength. Staging lines named
in each manifest are not facts and may be cut without a meaning
change. The fact manifest was never shown to a rewriting arm.

## Arms present

- `comparator-a` and `comparator-b`: the two comparator humanizer
  skills used in the earlier evidence rounds, skill texts as
  installed on this date, hashes
  4face5d7952a64dabfafbc0002efac6f045cc9533525a314a1ae260a3111df28
  and
  9ad38da86922e17d523e8a02aed352bcea617bbf5333e3d800df22f178a9559d.
- `one-line`: no skill text. The one-line prompt from
  `evidence/METHOD.md` only.
- Just-Humanize: not generated in this prep pass. The coordinator
  adds it from the frozen originals in `outputs/original/`, with
  the exact rewrite prompt from `evidence/METHOD.md`.

Arms received the genre and draft only, never the fact manifest.
One output per arm per item. No retries for quality.

## How this prep pass ran, and its limits

Corpus writing and comparator generation ran as separated passes
by one agent on 18 December 2026. They were not fresh child
sessions, because the run sat at the delegation depth limit.
Read the outputs as a prep record only. The coordinator still
owes the Just-Humanize arm, blind packs, three judges, and two
independent meaning auditors, following
`evidence/email1/MANIFEST.md`.

## Files

- `corpus/` frozen originals with fact manifests, and
  `outputs/original/` the same originals as plain text.
- `outputs/comparator-a/`, `outputs/comparator-b/`, and
  `outputs/one-line/`: one file per item, numbered 31 to 36.
- This manifest, with the frozen item hashes below.

## Items and hashes

Hash rule: SHA-256 of the exact file bytes as frozen. Any later
edit to an item changes its hash and must be recorded as a new
freeze, not a silent correction.

| File | Words | SHA-256 |
| --- | ---: | --- |
| corpus/31-payment-reminder.md | 324 | e07dc602125aec30808d59b7766c9c91614c06b870fe8d70272dcff012930035 |
| corpus/32-meeting-reschedule.md | 417 | e2dd8ec0cdb858b911506360d7f3c80ba0ce7282275aed36bb5311035e7c75fd |
| corpus/33-price-increase.md | 376 | da1e070a6bdcd9f1b423b4258dde177173a089bc4dc2cb5b47b06caa4d7fb6ca |
| corpus/34-refund-confirmation.md | 363 | 8e96fe780d29f008a5ef34a0f9744096e60a861a3cc7cc34d72b4fb6562034a5 |
| corpus/35-event-invitation.md | 357 | da55856fb40d0a2abf54e7e7b048adec63e81815cb41651a40041955325bd9d9 |
| corpus/36-onboarding-welcome.md | 390 | afbb58fc79052c203b99346be8244d06aabf1295681922bec5f2d915bb471145 |
