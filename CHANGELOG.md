# Changelog

## 0.2.0 - 2026-12-19

Email ethos with bounded warmth. Official communication and email
normally carry warmth, and stripping it makes text read machine-made.
The skill now keeps or restores the warmth the relationship and
situation already imply, a greeting, thanks, an apology, an
acknowledgement, or a well-wish, and never invents warmth the writer
never gave.

Negated warmth lock. Where the source rules a warm move out, the lock
card records the negated kind with a warmth budget of zero, entailed
warmth cannot override the lock, and the checker errors on a hit when
the negated kinds are passed with --forbid-warm. A silence default is
also a lock: no invented confirm-either-way request.

Genre packs for official writing and resumes, with warn-only genre
flags in the checker. User-agnostic sweep: work is the default
profile everywhere, in the skill, the checker, and the genre packs.
The dash ban lives only in the opt-in strict profile, named by the
writer. Examples, voice anchors, and fixtures now vary names, places,
currencies, and date styles, and the checker treats every currency
and date format alike.

Evidence published since 0.1.0: blind judging rounds for genres and
for six fresh emails (11 of 18 would-send picks, 18 of 18 reads-human
picks on 18 December 2026, small sample, model judges), and the full
email detector record for 54 planned tests across three free
platforms, with individual win screenshots in the README. Honest
limits: the samples are small, the platforms disagree with each
other on the same texts, one platform stopped at its free scan
limit, and no result supports a promise about any future detector
score. This project makes no detector promise.

## 0.1.0 - 2026-12-18

First release. Skill with rewrite, review, interview, notes, brief, file and
embedded modes; fact ledger and fact audit; merged pattern library; genre
packs; strict, work, voice and technical profiles; mechanical checker script
with tests; published blind evidence run.
