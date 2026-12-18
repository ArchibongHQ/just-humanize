# Cover letter corpus, frozen 18 December 2026 WAT

One cover letter item, written for this test, as an original plus four
rewrites. The applicant, both employers, and every number are invented
test fixture facts. No real person wrote or sent any of these texts,
and no rewrite may add experience beyond the fact list below.

This set is a frozen corpus for later blind judging or detector runs.
It is not a blind run by itself: the four arms were produced in
separate passes by one agent following each arm's discipline, so no
win is claimed from this folder alone. No detector has scored these
texts yet, and no detector result is promised for them.

## Fact list, the ground truth for the audit

- F1. Applicant Maya Okonkwo applies for Operations Coordinator at
  Northgate Health.
- F2. Four years of clinic administration at Brightpath Clinic.
- F3. Builds the weekly rota for 18 staff.
- F4. Introduced reminder calls two days before appointments.
- F5. Missed appointments fell from 14 percent to 9 percent over
  six months.
- F6. Trained 6 new reception staff.
- F7. Checks the booking system every Friday for duplicate records.
- F8. Northgate Health runs Saturday clinics for patients who work
  during the week.
- F9. Applicant has covered the Saturday morning clinic rota at
  Brightpath Clinic for the past two years.
- F10. Closing ask: a chance to discuss the role. No start date, no
  salary, no qualification is stated anywhere.

Trait claims in the original (dedicated, passionate, hardworking,
detail-oriented, committed) and its empty balance paragraph are
staging, not facts. A rewrite may drop them without a meaning change.

## Texts and hashes

| File | Words | SHA-256 |
| --- | ---: | --- |
| texts/13-cover-letter-original.txt | 246 | 0299279bd32677e252bb64275f0b0bbf97e4eacc8d37bbf7149dadac8fb833f0 |
| texts/13-cover-letter-just-humanize.txt | 193 | 4825e9584b73d55187096cb1655bebd5aa655895e1870463b2636a012ce1021d |
| texts/13-cover-letter-comparator-a.txt | 154 | 72823df16803a0ee86cdf9a6e6624b6aa250a62ed2ee482efacb1430d83a45d1 |
| texts/13-cover-letter-comparator-b.txt | 160 | b6b42df58657f501efc1ea0cd6c719f828ae540759ac21cbf2b525778c6d9061 |
| texts/13-cover-letter-one-line.txt | 155 | f12ac5114da8e7fc93ba9eeeaa09d71ad15d59cd2dfb60cccddf50b9ca519667 |

Regenerated with the updated skill from the same frozen originals in
`evidence/detector/texts/`, as new files so the scored texts and their
recorded results stay untouched:

| File | Words | SHA-256 |
| --- | ---: | --- |
| ../detector/texts/01-work-email-commitments-just-humanize-updated.txt | 161 | b0b9851028a3924469563fd646f844630ab722d63a94be1fa8d8259f6d2d97d2 |
| ../detector/texts/09-social-post-just-humanize-updated.txt | 104 | cecad20d499d3bf7209f22ea064333f25631d4313c0dec8cbd7e0a1e4d0fa507 |

## Meaning audit

Each new text was checked sentence by sentence against its fact list.

Cover letter arms. All four rewrites keep F1 to F10 with every number
exact: four years, 18 staff, two days, 14 percent to 9 percent, six
months, 6 staff trained, Friday check, Saturday clinics, two years.
No arm invents experience, a qualification, or a result. Changes are
staging cuts only: the stock enthusiasm opener, the trait cluster, and
the empty balance paragraph are gone from the just-humanize,
comparator-a, and comparator-b texts. The one-line text keeps a stock
enthusiasm opener. Joining clauses that spell out what a fact already
means (gaps in cover landing on the rota builder, duplicate records
causing trouble at the desk) add no new fact, number, or promise.

Work email, updated. Every commitment survives exact: draft due
Friday 9 January 2026, two of five invoices mismatched, Finance must
confirm payment, formal ask on Monday 12 January 2026, no promise of
a same-day reply, budget 4.2 million naira unchanged, revised draft
by 17:00 WAT on Tuesday 13 January 2026, one page summary on Monday
only if confirmed by 12:00 WAT that day. One apology, for the late
notice, at the original strength. The stock thank-you closer is cut
as staging, and no new thanks or apology is added. At 161 words
against a 233 word original, the rewrite sits inside the skill's
length band for person genres.

Social post, updated. Every fact survives exact: Saturday 7 February
2026, 08:00 to 11:00, waterfront car park, gloves and bags for the
first 40 volunteers, bring drinking water, no transport or
refreshments provided, children under 16 with an adult, heavy rain
moves the event to 14 February 2026 with an update by 07:00. The
cleaner and greener claim and the roll up your sleeves line are kept
once each, as the source makes them. Social posts may run shorter
than the person-genre band, and this one does, at 104 words against
a 174 word original, with no fact cut to get there.

## Checker note

Under the work profile the original cover letter draws the new
stock-enthusiasm-opener and trait-without-evidence warnings plus a
stock-closer warning. The just-humanize cover letter, the updated
work email, and the updated social post are clean. Comparator-a and
the one-line text each draw two warnings. These are pattern flags,
not authorship verdicts.
