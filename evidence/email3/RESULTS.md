# Email round 3 results

Fresh items 31 to 36. Blind judges 1, replacement 2, and 3 (first judge 2 ballot compromised by seeing judge 1, excluded and kept in folder).

Would-send of 18: just-humanize 11, comparator-b 5, comparator-a 2, one-line 0.
Reads-human of 18: just-humanize 18.
Meaning: auditor 1 just-humanize 1, comparator-a 0, comparator-b 6, one-line 23. Auditor 2 just-humanize 5, comparator-a 0, comparator-b 3, one-line 27. Auditor 2 counted thanks added where manifests negated thanks.

Verdict: would-send and reads-human bar met, meaning lowest bar not met. Cap reached, no further round in this loop. Detector run completed 18 December 2026 WAT: Scribbr wins on 3 of 6 items, ZeroGPT win on item 35, Copyleaks 0 wins with the free scan limit reached. Full table in DETECTOR-RESULTS.md in this folder.

## Negated-warmth fix, 18 December 2026

Auditor 2 counted added thanks where manifests negated thanks on
items 31, 32, 34, and 35, plus an invented confirm request against
the silence default on item 33. Fix at cause: the lock card now
records negated thanks, apology, greeting, and well-wish moves with
a warmth budget of zero for that kind, entailed warmth cannot
override the lock, and the checker errors on a hit when the negated
kinds are passed with --forbid-warm. A silence default is also a
lock: no invented confirm-either-way request.

Fixed Just-Humanize texts for items 31 to 35 are in
outputs/just-humanize-fixed/. The earlier texts are superseded for
detector testing. Item 36 is unchanged. The detector brief carries
the fixed texts.

Regression after the fix: independent audit of fixed items 31 to 35
found no negated thanks or apology added. Two remaining invented
lines, a motive on item 33 and a well-wish on item 35, were cut, and
omitted years on items 33 and 35 were restored. Blind mini check on
items 31 to 35 before those final trims: fixed Just-Humanize
would-send 4 of 5, reads-human 5 of 5, no sendability collapse.
Recheck of items 33 and 35 after trims: reads-human 2 of 2,
would-send 1 of 2, the loss on omitted years since restored.
