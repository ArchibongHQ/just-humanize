# Changelog

## Unreleased

Guide model layer. The skill now states the distilled guide it
writes to, in one line, with five public teachers credited: Orwell,
Paul Graham, The Marginalian, the Harvard Writing Center, and
ASD-STE100, plus the federal plain language guidelines. Registers
are named for chat, report and brief, long document, email and
official writing, and technical writing, with answer first, claim,
evidence, counterargument, and what, so what, now what where they
belong, a concrete open for long pieces, cut and read aloud, and
gaps owned in plain words. Personal or house rules stay in the
opt-in strict profile.

ASD-STE100 style applies to technical writing only, defined as
writing a reader follows to do or verify a task, where a wrong
reading breaks something: manuals, setup steps, runbooks, API and
code docs, error text, specs, test steps, and safety instructions.
It does not apply to official writing, email, cover letters,
resumes, reports to people, or public copy. An email about a
server outage is official writing. The runbook for the outage is
technical writing. Official warmth stays bounded inside the form.
The limits are borrowed style, not official ASD-STE100 compliance
and not its approved dictionary.

Checker: technical flags now warn only and fire in the technical
profile only. An instruction over 20 words, a description over 25,
a passive, and a paragraph over six sentences warn. None of them
fires on work, voice, or strict text. Synonym rotation is not
checked, because a script cannot tell two words for one thing from
two defined terms without guessing.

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
