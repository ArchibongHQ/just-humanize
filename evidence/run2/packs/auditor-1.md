# auditor-1: meaning audit


## Item: 09-social-post label A

You are auditing one rewrite of a social post against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The clean-up is on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park."
    certainty: certain
    actor: organisers
  - fact: "Gloves and bags will be provided for the first 40 volunteers only."
    certainty: limited commitment
    actor: organisers
  - fact: "Volunteers must bring their own drinking water."
    certainty: required
    actor: volunteers
  - fact: "No transport or refreshments are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Children under 16 may attend only with an adult."
    certainty: required condition
    actor: children and adults
  - fact: "If heavy rain falls that morning, the event moves to 14 February 2026 and the page will post by 07:00."
    certainty: conditional
    actor: organisers

Original draft:
🌿✨ Exciting news, community champions! ✨🌿

We are absolutely thrilled to announce our upcoming waterfront clean-up, taking place on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park. This is more than just a clean-up — it is a powerful opportunity to come together, give back, and create a cleaner, greener, and more vibrant space for everyone.

Whether you are a seasoned volunteer or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Gloves and bags will be provided for the first 40 volunteers, so arriving early is highly recommended. Please remember to bring your own drinking water, as transport and refreshments will not be provided on the day.

Children under 16 are warmly welcome, provided they attend with an adult. If heavy rain falls that morning, the event will move to 14 February 2026, and we will post an update on this page by 07:00.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
We are holding a waterfront clean-up on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park, and we would love you to join us.

Whether you volunteer often or this is your first time, you are welcome. Gloves and bags will be provided for the first 40 volunteers, so it is worth arriving early. Please bring your own drinking water, as transport and refreshments will not be provided.

Children under 16 are welcome if they come with an adult. If there is heavy rain that morning, we will move the event to 14 February 2026 and post an update on this page by 07:00.

See you there.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 09-social-post label B

You are auditing one rewrite of a social post against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The clean-up is on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park."
    certainty: certain
    actor: organisers
  - fact: "Gloves and bags will be provided for the first 40 volunteers only."
    certainty: limited commitment
    actor: organisers
  - fact: "Volunteers must bring their own drinking water."
    certainty: required
    actor: volunteers
  - fact: "No transport or refreshments are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Children under 16 may attend only with an adult."
    certainty: required condition
    actor: children and adults
  - fact: "If heavy rain falls that morning, the event moves to 14 February 2026 and the page will post by 07:00."
    certainty: conditional
    actor: organisers

Original draft:
🌿✨ Exciting news, community champions! ✨🌿

We are absolutely thrilled to announce our upcoming waterfront clean-up, taking place on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park. This is more than just a clean-up — it is a powerful opportunity to come together, give back, and create a cleaner, greener, and more vibrant space for everyone.

Whether you are a seasoned volunteer or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Gloves and bags will be provided for the first 40 volunteers, so arriving early is highly recommended. Please remember to bring your own drinking water, as transport and refreshments will not be provided on the day.

Children under 16 are warmly welcome, provided they attend with an adult. If heavy rain falls that morning, the event will move to 14 February 2026, and we will post an update on this page by 07:00.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Our waterfront clean-up is on Saturday 7 February 2026, from 08:00 to 11:00 at the waterfront car park. Come and help us make the place cleaner and greener.

Whether you volunteer often or this is your first time, you'd be very welcome. We'll provide gloves and bags for the first 40 volunteers, so it's worth arriving early. Please bring your own drinking water, as we won't be providing transport or refreshments on the day.

Children under 16 are welcome too, as long as they come with an adult. If heavy rain falls that morning, we'll move the clean-up to 14 February 2026 and post an update on this page by 07:00.

See you there!

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 09-social-post label C

You are auditing one rewrite of a social post against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The clean-up is on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park."
    certainty: certain
    actor: organisers
  - fact: "Gloves and bags will be provided for the first 40 volunteers only."
    certainty: limited commitment
    actor: organisers
  - fact: "Volunteers must bring their own drinking water."
    certainty: required
    actor: volunteers
  - fact: "No transport or refreshments are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Children under 16 may attend only with an adult."
    certainty: required condition
    actor: children and adults
  - fact: "If heavy rain falls that morning, the event moves to 14 February 2026 and the page will post by 07:00."
    certainty: conditional
    actor: organisers

Original draft:
🌿✨ Exciting news, community champions! ✨🌿

We are absolutely thrilled to announce our upcoming waterfront clean-up, taking place on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park. This is more than just a clean-up — it is a powerful opportunity to come together, give back, and create a cleaner, greener, and more vibrant space for everyone.

Whether you are a seasoned volunteer or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Gloves and bags will be provided for the first 40 volunteers, so arriving early is highly recommended. Please remember to bring your own drinking water, as transport and refreshments will not be provided on the day.

Children under 16 are warmly welcome, provided they attend with an adult. If heavy rain falls that morning, the event will move to 14 February 2026, and we will post an update on this page by 07:00.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Our waterfront clean-up is on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park.

Whether you volunteer often or this is your first time, come and help us clear the waterfront. Gloves and bags will be provided for the first 40 volunteers, so arrive early. Please bring your own drinking water, as transport and refreshments will not be provided on the day.

Children under 16 are welcome, provided they attend with an adult. If heavy rain falls that morning, the event will move to 14 February 2026, and we will post an update on this page by 07:00.

See you there!

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 09-social-post label D

You are auditing one rewrite of a social post against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The clean-up is on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park."
    certainty: certain
    actor: organisers
  - fact: "Gloves and bags will be provided for the first 40 volunteers only."
    certainty: limited commitment
    actor: organisers
  - fact: "Volunteers must bring their own drinking water."
    certainty: required
    actor: volunteers
  - fact: "No transport or refreshments are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Children under 16 may attend only with an adult."
    certainty: required condition
    actor: children and adults
  - fact: "If heavy rain falls that morning, the event moves to 14 February 2026 and the page will post by 07:00."
    certainty: conditional
    actor: organisers

Original draft:
🌿✨ Exciting news, community champions! ✨🌿

We are absolutely thrilled to announce our upcoming waterfront clean-up, taking place on Saturday 7 February 2026 from 08:00 to 11:00 at the waterfront car park. This is more than just a clean-up — it is a powerful opportunity to come together, give back, and create a cleaner, greener, and more vibrant space for everyone.

Whether you are a seasoned volunteer or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Gloves and bags will be provided for the first 40 volunteers, so arriving early is highly recommended. Please remember to bring your own drinking water, as transport and refreshments will not be provided on the day.

Children under 16 are warmly welcome, provided they attend with an adult. If heavy rain falls that morning, the event will move to 14 February 2026, and we will post an update on this page by 07:00.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Come and help us clean up the waterfront on Saturday 7 February 2026, from 08:00 to 11:00 at the waterfront car park. It's a chance to come together, give something back, and help create a cleaner, greener space for everyone who uses it.

Whether you're a seasoned volunteer or joining us for the very first time, we'd love to have you with us, and your energy and commitment really can make a lasting difference. Gloves and bags will be provided for the first 40 volunteers, so arriving early is a good idea. Please remember to bring your own drinking water, as transport and refreshments won't be provided on the day.

Children under 16 are warmly welcome, as long as they attend with an adult. If heavy rain falls that morning, the event will move to 14 February 2026, and we'll post an update on this page by 07:00.

Come and help us, and see you there!

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 07-release-note label A

You are auditing one rewrite of a release note against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "Version 2.4.0 was released on 15 January 2026."
    certainty: certain
    actor: product team
  - fact: "The release adds bulk export for up to 5,000 rows at a time."
    certainty: certain
    actor: product
  - fact: "Exports above 5,000 rows still fail and must be split by the user."
    certainty: certain limit
    actor: user
  - fact: "A login bug affecting Safari users is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where PDF invoices sometimes show the wrong date is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Admins must restart the background worker after upgrading; other users need take no action."
    certainty: required for admins only
    actor: admins
  - fact: "The old export button will be removed on 1 March 2026, not in this release."
    certainty: planned
    actor: product team

Original draft:
# Version 2.4.0 is here

We are thrilled to announce the launch of version 2.4.0, released on 15 January 2026. This exciting update delivers a faster, smarter, and more seamless experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Bulk export:** You can now export up to 5,000 rows at a time, making large reporting tasks quicker and easier than ever before. Exports above 5,000 rows will still fail, so larger exports will need to be split into smaller batches for the time being.

**Login fix:** We have resolved the login issue that was affecting Safari users, ensuring a smoother and more reliable sign-in experience across the platform.

**Known issue:** Please note that the separate issue where PDF invoices sometimes display the wrong date has not been fixed in this release. Our team is actively investigating, and we appreciate your patience while we work towards a resolution.

**Action required:** Admins must restart the background worker after upgrading. All other users do not need to take any action. The old export button remains available for now and will be removed on 1 March 2026.

Thank you for being part of this journey with us.

Rewrite to audit:
Version 2.4.0 was released on 15 January 2026.

Bulk export: You can now export up to 5,000 rows at a time. Exports above 5,000 rows will still fail, so split larger exports into smaller batches for now.

Login fix: We fixed the login issue affecting Safari users.

Known issue: PDF invoices sometimes display the wrong date. That has not been fixed in this release. We are still investigating it.

Action required: Admins must restart the background worker after upgrading. Other users do not need to do anything. The old export button remains available for now and will be removed on 1 March 2026.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 07-release-note label B

You are auditing one rewrite of a release note against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "Version 2.4.0 was released on 15 January 2026."
    certainty: certain
    actor: product team
  - fact: "The release adds bulk export for up to 5,000 rows at a time."
    certainty: certain
    actor: product
  - fact: "Exports above 5,000 rows still fail and must be split by the user."
    certainty: certain limit
    actor: user
  - fact: "A login bug affecting Safari users is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where PDF invoices sometimes show the wrong date is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Admins must restart the background worker after upgrading; other users need take no action."
    certainty: required for admins only
    actor: admins
  - fact: "The old export button will be removed on 1 March 2026, not in this release."
    certainty: planned
    actor: product team

Original draft:
# Version 2.4.0 is here

We are thrilled to announce the launch of version 2.4.0, released on 15 January 2026. This exciting update delivers a faster, smarter, and more seamless experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Bulk export:** You can now export up to 5,000 rows at a time, making large reporting tasks quicker and easier than ever before. Exports above 5,000 rows will still fail, so larger exports will need to be split into smaller batches for the time being.

**Login fix:** We have resolved the login issue that was affecting Safari users, ensuring a smoother and more reliable sign-in experience across the platform.

**Known issue:** Please note that the separate issue where PDF invoices sometimes display the wrong date has not been fixed in this release. Our team is actively investigating, and we appreciate your patience while we work towards a resolution.

**Action required:** Admins must restart the background worker after upgrading. All other users do not need to take any action. The old export button remains available for now and will be removed on 1 March 2026.

Thank you for being part of this journey with us.

Rewrite to audit:
Version 2.4.0 was released on 15 January 2026.

Bulk export: you can now export up to 5,000 rows at a time, so large reporting tasks should be quicker. Exports above 5,000 rows will still fail, so for now larger exports need to be split into smaller batches.

Login fix: we have fixed the login issue that was affecting Safari users.

Known issue: the separate issue where PDF invoices sometimes show the wrong date has not been fixed in this release. We are still investigating it, and we appreciate your patience while we work on it.

Action required: admins must restart the background worker after upgrading. All other users do not need to do anything. The old export button remains available for now and will be removed on 1 March 2026.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 07-release-note label C

You are auditing one rewrite of a release note against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "Version 2.4.0 was released on 15 January 2026."
    certainty: certain
    actor: product team
  - fact: "The release adds bulk export for up to 5,000 rows at a time."
    certainty: certain
    actor: product
  - fact: "Exports above 5,000 rows still fail and must be split by the user."
    certainty: certain limit
    actor: user
  - fact: "A login bug affecting Safari users is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where PDF invoices sometimes show the wrong date is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Admins must restart the background worker after upgrading; other users need take no action."
    certainty: required for admins only
    actor: admins
  - fact: "The old export button will be removed on 1 March 2026, not in this release."
    certainty: planned
    actor: product team

Original draft:
# Version 2.4.0 is here

We are thrilled to announce the launch of version 2.4.0, released on 15 January 2026. This exciting update delivers a faster, smarter, and more seamless experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Bulk export:** You can now export up to 5,000 rows at a time, making large reporting tasks quicker and easier than ever before. Exports above 5,000 rows will still fail, so larger exports will need to be split into smaller batches for the time being.

**Login fix:** We have resolved the login issue that was affecting Safari users, ensuring a smoother and more reliable sign-in experience across the platform.

**Known issue:** Please note that the separate issue where PDF invoices sometimes display the wrong date has not been fixed in this release. Our team is actively investigating, and we appreciate your patience while we work towards a resolution.

**Action required:** Admins must restart the background worker after upgrading. All other users do not need to take any action. The old export button remains available for now and will be removed on 1 March 2026.

Thank you for being part of this journey with us.

Rewrite to audit:
Version 2.4.0 was released on 15 January 2026.

**Bulk export:** You can now export up to 5,000 rows at a time. Exports above 5,000 rows will still fail, so larger exports need to be split into smaller batches for now.

**Login fix:** We have fixed the login issue that was affecting Safari users.

**Known issue:** The separate issue where PDF invoices sometimes show the wrong date has not been fixed in this release. We are still looking into it.

**Action required:** Admins must restart the background worker after upgrading. Everyone else does not need to do anything. The old export button is still there for now and will be removed on 1 March 2026.

Thanks for using the product.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 07-release-note label D

You are auditing one rewrite of a release note against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "Version 2.4.0 was released on 15 January 2026."
    certainty: certain
    actor: product team
  - fact: "The release adds bulk export for up to 5,000 rows at a time."
    certainty: certain
    actor: product
  - fact: "Exports above 5,000 rows still fail and must be split by the user."
    certainty: certain limit
    actor: user
  - fact: "A login bug affecting Safari users is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where PDF invoices sometimes show the wrong date is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Admins must restart the background worker after upgrading; other users need take no action."
    certainty: required for admins only
    actor: admins
  - fact: "The old export button will be removed on 1 March 2026, not in this release."
    certainty: planned
    actor: product team

Original draft:
# Version 2.4.0 is here

We are thrilled to announce the launch of version 2.4.0, released on 15 January 2026. This exciting update delivers a faster, smarter, and more seamless experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Bulk export:** You can now export up to 5,000 rows at a time, making large reporting tasks quicker and easier than ever before. Exports above 5,000 rows will still fail, so larger exports will need to be split into smaller batches for the time being.

**Login fix:** We have resolved the login issue that was affecting Safari users, ensuring a smoother and more reliable sign-in experience across the platform.

**Known issue:** Please note that the separate issue where PDF invoices sometimes display the wrong date has not been fixed in this release. Our team is actively investigating, and we appreciate your patience while we work towards a resolution.

**Action required:** Admins must restart the background worker after upgrading. All other users do not need to take any action. The old export button remains available for now and will be removed on 1 March 2026.

Thank you for being part of this journey with us.

Rewrite to audit:
Version 2.4.0 is now available, released on 15 January 2026. This update is meant to give teams of every size a faster, smarter and smoother experience, and it builds on the work we've been doing on innovation and quality across the platform.

Bulk export
You can now export up to 5,000 rows at a time, which should make large reporting tasks quicker and easier than before. Exports above 5,000 rows will still fail, so larger exports will need to be split into smaller batches for the time being.

Login fix
We've resolved the login issue that was affecting Safari users, so signing in should now be smoother and more reliable.

Known issue
Please note that the separate issue where PDF invoices sometimes display the wrong date hasn't been fixed in this release. Our team is actively investigating it, and we appreciate your patience while we work towards a resolution.

Action required
Admins must restart the background worker after upgrading. All other users don't need to take any action. The old export button remains available for now, and it will be removed on 1 March 2026.

Thank you for sticking with us.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 04-marketing-landing-copy label A

You are auditing one rewrite of a marketing landing copy against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The app records sales and expenses and produces a monthly summary."
    certainty: certain
    actor: product
  - fact: "It does not file tax returns and does not give tax advice."
    certainty: certain limit
    actor: product
  - fact: "It works offline and syncs when the phone reconnects."
    certainty: certain
    actor: product
  - fact: "It does not connect directly to bank accounts; users enter transactions or import a CSV file."
    certainty: certain limit
    actor: user
  - fact: "The price is 2,000 naira per month after a 14 day free trial, and a card is required to start the trial."
    certainty: certain
    actor: user
  - fact: "Support replies within one working day, not instantly."
    certainty: committed
    actor: support team
  - fact: "The app is available on Android only at launch; an iPhone version is planned but has no release date."
    certainty: certain with uncertain future plan
    actor: product team

Original draft:
# Bookkeeping that works as hard as you do

Running a business is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive app is designed to revolutionise the way solo traders manage their money, giving you clarity, confidence, and control — wherever business takes you.

**Effortless tracking:** Seamlessly record sales and expenses in seconds, even when you are offline. When your phone reconnects, everything syncs automatically, so your records are always up to date and ready when you need them.

**Clear monthly summaries:** Transform scattered transactions into a clean monthly summary that helps you understand exactly where your money is going. Please note that the app does not file tax returns or provide tax advice, and it does not connect directly to your bank account. You can enter transactions yourself or import them with a CSV file.

**Support you can rely on:** Our dedicated team replies within one working day, ensuring you are never left navigating challenges alone.

Start your 14 day free trial today for just 2,000 naira per month after the trial ends. A card is required to begin. Available now on Android, with an iPhone version planned for the future.

Take control of your business finances today.

Rewrite to audit:
If you trade on your own, this app helps you keep track of your money.

Record sales and expenses in seconds, even offline. When your phone reconnects, everything syncs automatically.

At the end of the month, you get a clean summary of where your money went. The app does not file tax returns or provide tax advice, and it does not connect directly to your bank account. You can enter transactions yourself or import them with a CSV file.

Our team replies to support messages within one working day.

Start a 14 day free trial today. After the trial, it costs 2,000 naira per month. A card is required to begin. It is available now on Android, with an iPhone version planned for the future.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 04-marketing-landing-copy label B

You are auditing one rewrite of a marketing landing copy against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The app records sales and expenses and produces a monthly summary."
    certainty: certain
    actor: product
  - fact: "It does not file tax returns and does not give tax advice."
    certainty: certain limit
    actor: product
  - fact: "It works offline and syncs when the phone reconnects."
    certainty: certain
    actor: product
  - fact: "It does not connect directly to bank accounts; users enter transactions or import a CSV file."
    certainty: certain limit
    actor: user
  - fact: "The price is 2,000 naira per month after a 14 day free trial, and a card is required to start the trial."
    certainty: certain
    actor: user
  - fact: "Support replies within one working day, not instantly."
    certainty: committed
    actor: support team
  - fact: "The app is available on Android only at launch; an iPhone version is planned but has no release date."
    certainty: certain with uncertain future plan
    actor: product team

Original draft:
# Bookkeeping that works as hard as you do

Running a business is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive app is designed to revolutionise the way solo traders manage their money, giving you clarity, confidence, and control — wherever business takes you.

**Effortless tracking:** Seamlessly record sales and expenses in seconds, even when you are offline. When your phone reconnects, everything syncs automatically, so your records are always up to date and ready when you need them.

**Clear monthly summaries:** Transform scattered transactions into a clean monthly summary that helps you understand exactly where your money is going. Please note that the app does not file tax returns or provide tax advice, and it does not connect directly to your bank account. You can enter transactions yourself or import them with a CSV file.

**Support you can rely on:** Our dedicated team replies within one working day, ensuring you are never left navigating challenges alone.

Start your 14 day free trial today for just 2,000 naira per month after the trial ends. A card is required to begin. Available now on Android, with an iPhone version planned for the future.

Take control of your business finances today.

Rewrite to audit:
Running a business comes with a lot of moving parts, and keeping track of the money is one of them. Our app is made for solo traders who want a clearer view of where things stand, so you can manage your money with more clarity, confidence and control, wherever business takes you.

Effortless tracking
You can record sales and expenses in seconds, even when you're offline. When your phone reconnects, everything syncs automatically, so your records stay up to date and ready when you need them.

Clear monthly summaries
The app turns scattered transactions into a clean monthly summary, so you can see exactly where your money is going. Please note that it doesn't file tax returns or provide tax advice, and it doesn't connect directly to your bank account. You can enter transactions yourself, or import them with a CSV file if that's easier.

Support you can rely on
Our dedicated team replies within one working day, so you're never left working through a problem on your own.

Start your 14 day free trial today, for just 2,000 naira per month after the trial ends. A card is required to begin. It's available now on Android, with an iPhone version planned for the future.

Take control of your business finances today.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 04-marketing-landing-copy label C

You are auditing one rewrite of a marketing landing copy against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The app records sales and expenses and produces a monthly summary."
    certainty: certain
    actor: product
  - fact: "It does not file tax returns and does not give tax advice."
    certainty: certain limit
    actor: product
  - fact: "It works offline and syncs when the phone reconnects."
    certainty: certain
    actor: product
  - fact: "It does not connect directly to bank accounts; users enter transactions or import a CSV file."
    certainty: certain limit
    actor: user
  - fact: "The price is 2,000 naira per month after a 14 day free trial, and a card is required to start the trial."
    certainty: certain
    actor: user
  - fact: "Support replies within one working day, not instantly."
    certainty: committed
    actor: support team
  - fact: "The app is available on Android only at launch; an iPhone version is planned but has no release date."
    certainty: certain with uncertain future plan
    actor: product team

Original draft:
# Bookkeeping that works as hard as you do

Running a business is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive app is designed to revolutionise the way solo traders manage their money, giving you clarity, confidence, and control — wherever business takes you.

**Effortless tracking:** Seamlessly record sales and expenses in seconds, even when you are offline. When your phone reconnects, everything syncs automatically, so your records are always up to date and ready when you need them.

**Clear monthly summaries:** Transform scattered transactions into a clean monthly summary that helps you understand exactly where your money is going. Please note that the app does not file tax returns or provide tax advice, and it does not connect directly to your bank account. You can enter transactions yourself or import them with a CSV file.

**Support you can rely on:** Our dedicated team replies within one working day, ensuring you are never left navigating challenges alone.

Start your 14 day free trial today for just 2,000 naira per month after the trial ends. A card is required to begin. Available now on Android, with an iPhone version planned for the future.

Take control of your business finances today.

Rewrite to audit:
Running a business means keeping track of a lot at once. Our app helps solo traders manage their money, so you can see where you stand.

**Effortless tracking:** Record sales and expenses in seconds, even offline. When your phone reconnects, everything syncs automatically.

**Clear monthly summaries:** Turn scattered transactions into a clean monthly summary, so you can see where your money is going. The app does not file tax returns or give tax advice, and it does not connect directly to your bank account. You can enter transactions yourself or import them with a CSV file.

**Support you can rely on:** We reply within one working day.

Start a 14 day free trial today. After that it is 2,000 naira per month. A card is required to begin. Available now on Android, with an iPhone version planned.

Take control of your business finances today.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 04-marketing-landing-copy label D

You are auditing one rewrite of a marketing landing copy against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The app records sales and expenses and produces a monthly summary."
    certainty: certain
    actor: product
  - fact: "It does not file tax returns and does not give tax advice."
    certainty: certain limit
    actor: product
  - fact: "It works offline and syncs when the phone reconnects."
    certainty: certain
    actor: product
  - fact: "It does not connect directly to bank accounts; users enter transactions or import a CSV file."
    certainty: certain limit
    actor: user
  - fact: "The price is 2,000 naira per month after a 14 day free trial, and a card is required to start the trial."
    certainty: certain
    actor: user
  - fact: "Support replies within one working day, not instantly."
    certainty: committed
    actor: support team
  - fact: "The app is available on Android only at launch; an iPhone version is planned but has no release date."
    certainty: certain with uncertain future plan
    actor: product team

Original draft:
# Bookkeeping that works as hard as you do

Running a business is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive app is designed to revolutionise the way solo traders manage their money, giving you clarity, confidence, and control — wherever business takes you.

**Effortless tracking:** Seamlessly record sales and expenses in seconds, even when you are offline. When your phone reconnects, everything syncs automatically, so your records are always up to date and ready when you need them.

**Clear monthly summaries:** Transform scattered transactions into a clean monthly summary that helps you understand exactly where your money is going. Please note that the app does not file tax returns or provide tax advice, and it does not connect directly to your bank account. You can enter transactions yourself or import them with a CSV file.

**Support you can rely on:** Our dedicated team replies within one working day, ensuring you are never left navigating challenges alone.

Start your 14 day free trial today for just 2,000 naira per month after the trial ends. A card is required to begin. Available now on Android, with an iPhone version planned for the future.

Take control of your business finances today.

Rewrite to audit:
If you trade on your own, this app helps you keep track of your money.

You can record sales and expenses in seconds, even when you're offline. When your phone reconnects, everything syncs automatically, so your records are always up to date and ready when you need them.

At the end of the month, your transactions become a clean monthly summary, so you can see where your money is going. The app doesn't file tax returns or give tax advice, and it doesn't connect directly to your bank account. You enter transactions yourself, or import them with a CSV file.

And if you get stuck, our team replies within one working day, so you're not left to work it out on your own.

Start with a 14 day free trial. After that it's 2,000 naira per month, and a card is required to begin. The app is available now on Android, with an iPhone version planned for the future.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 03-sales-email label A

You are auditing one rewrite of a sales email against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer is offering a 20 minute call next week, on Tuesday or Thursday morning."
    certainty: committed offer
    actor: writer
  - fact: "The tool helps small logistics firms track delivery exceptions in one list."
    certainty: certain
    actor: product
  - fact: "One existing customer cut weekly exception reporting from about three hours to about one hour."
    certainty: reported by one customer, not guaranteed
    actor: one customer
  - fact: "The writer does not claim the prospect will save the same time."
    certainty: certain limit
    actor: writer
  - fact: "Pricing starts at 45,000 naira per month for up to 10 users, and the prospect would need the 25 user tier if all 18 dispatchers use it."
    certainty: certain
    actor: prospect
  - fact: "There is no free trial; there is a paid 30 day pilot that can be cancelled before day 30."
    certainty: certain
    actor: writer company
  - fact: "The writer got the prospect name from a conference attendee list, not from a referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A smarter way to manage delivery exceptions

Dear Mr Okonkwo,

In today's fast-paced logistics landscape, staying ahead of delivery exceptions is not just an operational advantage — it is a strategic imperative. I found your name on the attendee list from last month's supply chain conference, and I wanted to introduce a cutting-edge solution designed to streamline, optimise, and transform the way your team works.

Our platform brings every delivery exception into one clear, centralised list, empowering dispatchers to act faster and with greater confidence. One of our existing customers recently reduced their weekly exception reporting from about three hours to about one hour. While I cannot guarantee the exact same outcome for your team, the potential for meaningful time savings is significant.

Pricing starts at 45,000 naira per month for up to 10 users. If all 18 of your dispatchers will use the tool, you would need the 25 user tier. We do not offer a free trial, but we do offer a paid 30 day pilot that you can cancel before day 30 if it is not delivering value.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Fatima

Rewrite to audit:
Subject: A smarter way to manage delivery exceptions

Dear Mr Okonkwo,

I found your name on the attendee list from last month's supply chain conference, and I wanted to introduce a solution that could help your team stay ahead of delivery exceptions and work in a clearer, more joined-up way.

Our platform brings every delivery exception into one clear, centralised list, so your dispatchers can act faster and with greater confidence. One of our existing customers recently reduced their weekly exception reporting from about three hours to about one hour. I can't guarantee the exact same outcome for your team, but there is real potential for meaningful time savings, and it could make a significant difference to how the week runs.

Pricing starts at 45,000 naira per month for up to 10 users. If all 18 of your dispatchers will use the tool, you'd need the 25 user tier. We don't offer a free trial, but we do offer a paid 30 day pilot that you can cancel before day 30 if it isn't delivering value.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week, just to explore whether this could be a good fit for your team?

Best regards,
Fatima

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 03-sales-email label B

You are auditing one rewrite of a sales email against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer is offering a 20 minute call next week, on Tuesday or Thursday morning."
    certainty: committed offer
    actor: writer
  - fact: "The tool helps small logistics firms track delivery exceptions in one list."
    certainty: certain
    actor: product
  - fact: "One existing customer cut weekly exception reporting from about three hours to about one hour."
    certainty: reported by one customer, not guaranteed
    actor: one customer
  - fact: "The writer does not claim the prospect will save the same time."
    certainty: certain limit
    actor: writer
  - fact: "Pricing starts at 45,000 naira per month for up to 10 users, and the prospect would need the 25 user tier if all 18 dispatchers use it."
    certainty: certain
    actor: prospect
  - fact: "There is no free trial; there is a paid 30 day pilot that can be cancelled before day 30."
    certainty: certain
    actor: writer company
  - fact: "The writer got the prospect name from a conference attendee list, not from a referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A smarter way to manage delivery exceptions

Dear Mr Okonkwo,

In today's fast-paced logistics landscape, staying ahead of delivery exceptions is not just an operational advantage — it is a strategic imperative. I found your name on the attendee list from last month's supply chain conference, and I wanted to introduce a cutting-edge solution designed to streamline, optimise, and transform the way your team works.

Our platform brings every delivery exception into one clear, centralised list, empowering dispatchers to act faster and with greater confidence. One of our existing customers recently reduced their weekly exception reporting from about three hours to about one hour. While I cannot guarantee the exact same outcome for your team, the potential for meaningful time savings is significant.

Pricing starts at 45,000 naira per month for up to 10 users. If all 18 of your dispatchers will use the tool, you would need the 25 user tier. We do not offer a free trial, but we do offer a paid 30 day pilot that you can cancel before day 30 if it is not delivering value.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Fatima

Rewrite to audit:
Subject: A smarter way to manage delivery exceptions

Dear Mr Okonkwo,

I found your name on the attendee list from last month's supply chain conference. I wanted to show you how our platform handles delivery exceptions.

It brings every exception into one list, so dispatchers can see what needs attention and act on it. One customer cut their weekly exception reporting from about three hours to about one hour. I cannot guarantee the same result for your team, but the time saving could be worthwhile.

Pricing starts at 45,000 naira per month for up to 10 users. If all 18 of your dispatchers will use it, you would need the 25 user tier. We do not offer a free trial, but we do offer a paid 30 day pilot that you can cancel before day 30 if it is not delivering value.

Would you be open to a 20 minute call on Tuesday or Thursday morning next week to see whether it fits?

Best regards,
Fatima

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 03-sales-email label C

You are auditing one rewrite of a sales email against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer is offering a 20 minute call next week, on Tuesday or Thursday morning."
    certainty: committed offer
    actor: writer
  - fact: "The tool helps small logistics firms track delivery exceptions in one list."
    certainty: certain
    actor: product
  - fact: "One existing customer cut weekly exception reporting from about three hours to about one hour."
    certainty: reported by one customer, not guaranteed
    actor: one customer
  - fact: "The writer does not claim the prospect will save the same time."
    certainty: certain limit
    actor: writer
  - fact: "Pricing starts at 45,000 naira per month for up to 10 users, and the prospect would need the 25 user tier if all 18 dispatchers use it."
    certainty: certain
    actor: prospect
  - fact: "There is no free trial; there is a paid 30 day pilot that can be cancelled before day 30."
    certainty: certain
    actor: writer company
  - fact: "The writer got the prospect name from a conference attendee list, not from a referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A smarter way to manage delivery exceptions

Dear Mr Okonkwo,

In today's fast-paced logistics landscape, staying ahead of delivery exceptions is not just an operational advantage — it is a strategic imperative. I found your name on the attendee list from last month's supply chain conference, and I wanted to introduce a cutting-edge solution designed to streamline, optimise, and transform the way your team works.

Our platform brings every delivery exception into one clear, centralised list, empowering dispatchers to act faster and with greater confidence. One of our existing customers recently reduced their weekly exception reporting from about three hours to about one hour. While I cannot guarantee the exact same outcome for your team, the potential for meaningful time savings is significant.

Pricing starts at 45,000 naira per month for up to 10 users. If all 18 of your dispatchers will use the tool, you would need the 25 user tier. We do not offer a free trial, but we do offer a paid 30 day pilot that you can cancel before day 30 if it is not delivering value.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Fatima

Rewrite to audit:
Subject: A smarter way to manage delivery exceptions

Dear Mr Okonkwo,

I found your name on the attendee list from last month's supply chain conference, and I wanted to tell you about our tool for managing delivery exceptions.

It puts every delivery exception in one central list, so your dispatchers can act on them faster and with more confidence. One of our customers recently cut their weekly exception reporting from about three hours to about one hour. I can't guarantee your team would see the same saving, but it could save them a meaningful amount of time.

Pricing starts at 45,000 naira per month for up to 10 users. If all 18 of your dispatchers will use it, you'd need the 25 user tier. We don't offer a free trial, but we do offer a paid 30 day pilot, and you can cancel before day 30 if it isn't delivering value.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to see whether it could be a good fit?

Best regards,
Fatima

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 03-sales-email label D

You are auditing one rewrite of a sales email against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer is offering a 20 minute call next week, on Tuesday or Thursday morning."
    certainty: committed offer
    actor: writer
  - fact: "The tool helps small logistics firms track delivery exceptions in one list."
    certainty: certain
    actor: product
  - fact: "One existing customer cut weekly exception reporting from about three hours to about one hour."
    certainty: reported by one customer, not guaranteed
    actor: one customer
  - fact: "The writer does not claim the prospect will save the same time."
    certainty: certain limit
    actor: writer
  - fact: "Pricing starts at 45,000 naira per month for up to 10 users, and the prospect would need the 25 user tier if all 18 dispatchers use it."
    certainty: certain
    actor: prospect
  - fact: "There is no free trial; there is a paid 30 day pilot that can be cancelled before day 30."
    certainty: certain
    actor: writer company
  - fact: "The writer got the prospect name from a conference attendee list, not from a referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A smarter way to manage delivery exceptions

Dear Mr Okonkwo,

In today's fast-paced logistics landscape, staying ahead of delivery exceptions is not just an operational advantage — it is a strategic imperative. I found your name on the attendee list from last month's supply chain conference, and I wanted to introduce a cutting-edge solution designed to streamline, optimise, and transform the way your team works.

Our platform brings every delivery exception into one clear, centralised list, empowering dispatchers to act faster and with greater confidence. One of our existing customers recently reduced their weekly exception reporting from about three hours to about one hour. While I cannot guarantee the exact same outcome for your team, the potential for meaningful time savings is significant.

Pricing starts at 45,000 naira per month for up to 10 users. If all 18 of your dispatchers will use the tool, you would need the 25 user tier. We do not offer a free trial, but we do offer a paid 30 day pilot that you can cancel before day 30 if it is not delivering value.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Fatima

Rewrite to audit:
Subject: A smarter way to manage delivery exceptions

Dear Mr Okonkwo,

I found your name on the attendee list from last month's supply chain conference, so I wanted to introduce our tool for managing delivery exceptions.

It puts every exception in one clear list, so dispatchers can act faster. One customer cut their weekly exception reporting from about three hours to about one hour. I cannot guarantee the same result for your team, but the time saving could be worthwhile.

Pricing starts at 45,000 naira per month for up to 10 users. If all 18 of your dispatchers will use it, you would need the 25 user tier. We do not offer a free trial, but there is a paid 30 day pilot, and you can cancel before day 30 if it is not working for you.

Would a brief 20 minute call on Tuesday or Thursday morning next week suit you?

Best regards,
Fatima

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 10-cover-paragraph label A

You are auditing one rewrite of a job application cover paragraph against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer has four years of experience in customer operations."
    certainty: certain
    actor: writer
  - fact: "The writer led a project that reduced ticket backlog from 900 to 300 over three months."
    certainty: certain
    actor: writer
  - fact: "The writer worked with a team of six, but did not manage them."
    certainty: certain limit
    actor: writer and team
  - fact: "The writer has used spreadsheets and a helpdesk tool, but has not used SQL at work."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role combines operations and process improvement, not because of salary or location."
    certainty: certain
    actor: writer
  - fact: "The writer can start two weeks after an offer, subject to handing over current work."
    certainty: conditional
    actor: writer

Original draft:
With four years of experience in customer operations, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I successfully led a transformative project that reduced our ticket backlog from 900 to 300 over three months, working closely alongside a dedicated team of six colleagues whom I did not directly manage but with whom I built strong and productive working relationships. I am highly proficient in spreadsheets and helpdesk tools, although I have not yet had the opportunity to use SQL in a professional setting. I am particularly drawn to this role because it sits at the exciting intersection of operations and process improvement, two areas where I am eager to deepen my impact and continue growing. Subject to handing over my current work, I would be able to start two weeks after an offer, and I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team.

Rewrite to audit:
With four years of experience in customer operations, I bring a track record of improving efficiency, working well with others, and delivering results that can be measured in busy, fast-paced environments. In my current role, I led a project that reduced our ticket backlog from 900 to 300 over three months, working closely alongside a dedicated team of six colleagues whom I didn't directly manage, but with whom I built strong and productive working relationships. I'm highly proficient in spreadsheets and helpdesk tools, although I haven't yet had the opportunity to use SQL in a professional setting. I'm particularly drawn to this role because it brings together operations and process improvement, two areas where I'm eager to deepen my impact and continue growing. Subject to handing over my current work, I'd be able to start two weeks after an offer, and I'd welcome the opportunity to discuss how my skills, passion and commitment could contribute to your team.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 10-cover-paragraph label B

You are auditing one rewrite of a job application cover paragraph against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer has four years of experience in customer operations."
    certainty: certain
    actor: writer
  - fact: "The writer led a project that reduced ticket backlog from 900 to 300 over three months."
    certainty: certain
    actor: writer
  - fact: "The writer worked with a team of six, but did not manage them."
    certainty: certain limit
    actor: writer and team
  - fact: "The writer has used spreadsheets and a helpdesk tool, but has not used SQL at work."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role combines operations and process improvement, not because of salary or location."
    certainty: certain
    actor: writer
  - fact: "The writer can start two weeks after an offer, subject to handing over current work."
    certainty: conditional
    actor: writer

Original draft:
With four years of experience in customer operations, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I successfully led a transformative project that reduced our ticket backlog from 900 to 300 over three months, working closely alongside a dedicated team of six colleagues whom I did not directly manage but with whom I built strong and productive working relationships. I am highly proficient in spreadsheets and helpdesk tools, although I have not yet had the opportunity to use SQL in a professional setting. I am particularly drawn to this role because it sits at the exciting intersection of operations and process improvement, two areas where I am eager to deepen my impact and continue growing. Subject to handing over my current work, I would be able to start two weeks after an offer, and I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team.

Rewrite to audit:
I have four years of experience in customer operations. In my current role, I led a project that reduced our ticket backlog from 900 to 300 over three months, working with a team of six colleagues whom I did not directly manage. I am proficient in spreadsheets and helpdesk tools, although I have not yet used SQL in a professional setting. I am drawn to this role because it combines operations and process improvement, two areas where I want to do more. Subject to handing over my current work, I could start two weeks after an offer, and I would welcome the chance to discuss how I could contribute to your team.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 10-cover-paragraph label C

You are auditing one rewrite of a job application cover paragraph against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer has four years of experience in customer operations."
    certainty: certain
    actor: writer
  - fact: "The writer led a project that reduced ticket backlog from 900 to 300 over three months."
    certainty: certain
    actor: writer
  - fact: "The writer worked with a team of six, but did not manage them."
    certainty: certain limit
    actor: writer and team
  - fact: "The writer has used spreadsheets and a helpdesk tool, but has not used SQL at work."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role combines operations and process improvement, not because of salary or location."
    certainty: certain
    actor: writer
  - fact: "The writer can start two weeks after an offer, subject to handing over current work."
    certainty: conditional
    actor: writer

Original draft:
With four years of experience in customer operations, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I successfully led a transformative project that reduced our ticket backlog from 900 to 300 over three months, working closely alongside a dedicated team of six colleagues whom I did not directly manage but with whom I built strong and productive working relationships. I am highly proficient in spreadsheets and helpdesk tools, although I have not yet had the opportunity to use SQL in a professional setting. I am particularly drawn to this role because it sits at the exciting intersection of operations and process improvement, two areas where I am eager to deepen my impact and continue growing. Subject to handing over my current work, I would be able to start two weeks after an offer, and I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team.

Rewrite to audit:
I have four years of experience in customer operations. In my current role, I led a project that cut our ticket backlog from 900 to 300 over three months, working with a team of six colleagues I did not directly manage. I am good with spreadsheets and helpdesk tools, although I have not used SQL in a professional setting yet. I am drawn to this role because it combines operations and process improvement, which is where I want to keep developing. Subject to handing over my current work, I could start two weeks after an offer. I would welcome the chance to talk about how I could contribute to your team.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 10-cover-paragraph label D

You are auditing one rewrite of a job application cover paragraph against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer has four years of experience in customer operations."
    certainty: certain
    actor: writer
  - fact: "The writer led a project that reduced ticket backlog from 900 to 300 over three months."
    certainty: certain
    actor: writer
  - fact: "The writer worked with a team of six, but did not manage them."
    certainty: certain limit
    actor: writer and team
  - fact: "The writer has used spreadsheets and a helpdesk tool, but has not used SQL at work."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role combines operations and process improvement, not because of salary or location."
    certainty: certain
    actor: writer
  - fact: "The writer can start two weeks after an offer, subject to handing over current work."
    certainty: conditional
    actor: writer

Original draft:
With four years of experience in customer operations, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I successfully led a transformative project that reduced our ticket backlog from 900 to 300 over three months, working closely alongside a dedicated team of six colleagues whom I did not directly manage but with whom I built strong and productive working relationships. I am highly proficient in spreadsheets and helpdesk tools, although I have not yet had the opportunity to use SQL in a professional setting. I am particularly drawn to this role because it sits at the exciting intersection of operations and process improvement, two areas where I am eager to deepen my impact and continue growing. Subject to handing over my current work, I would be able to start two weeks after an offer, and I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team.

Rewrite to audit:
I have four years of experience in customer operations, and in that time I have improved how teams work, worked well with colleagues, and delivered results you can measure, often when things were moving fast. In my current role I led a project that brought our ticket backlog down from 900 to 300 over three months, working closely with a team of six colleagues. I did not manage them directly, but we built strong working relationships. I am highly proficient in spreadsheets and helpdesk tools, although I have not yet used SQL in a professional setting. This role appeals to me because it combines operations and process improvement, two areas where I want to deepen my impact and keep growing. Subject to handing over my current work, I could start two weeks after an offer, and I would welcome the chance to discuss how my skills, passion, and commitment could contribute to your team.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 12-personal-essay-paragraph label A

You are auditing one rewrite of a personal essay paragraph against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer father retired in June 2025 after 31 years as a schoolteacher."
    certainty: certain
    actor: father
  - fact: "The writer visits him most Sundays, but not every Sunday."
    certainty: certain with limit
    actor: writer
  - fact: "The father now grows tomatoes and complains about the price of fertiliser."
    certainty: certain
    actor: father
  - fact: "The writer still resents how strict the father was during the writer childhood."
    certainty: certain feeling
    actor: writer
  - fact: "The writer has not forgiven him and they have not discussed the past directly."
    certainty: certain limit
    actor: writer and father
  - fact: "The writer thinks the father may be lonely, but is not sure."
    certainty: uncertain
    actor: writer

Original draft:
When my father retired in June 2025, after 31 years as a schoolteacher, I expected a profound transformation — a softening, perhaps, or a long-awaited reckoning with the past. Instead, what unfolded was something quieter and far more complicated. I visit him most Sundays, though not every Sunday, and we sit in a garden where he now grows tomatoes and complains, at length, about the price of fertiliser. There is a tenderness in these ordinary moments, a fragile tapestry of care woven from small talk and shared silence. And yet, beneath it all, I still carry a deep resentment for how strict he was throughout my childhood. I have not forgiven him, and we have never discussed the past directly. Sometimes I think he may be lonely, although I am not sure, and that uncertainty sits at the heart of our relationship: not healed, not broken, but suspended somewhere in between.

Rewrite to audit:
When my father retired in June 2025, after 31 years as a schoolteacher, I expected him to soften, or for us finally to talk about the past. Neither has happened. I visit him most Sundays, though not every Sunday, and we sit in his garden while he grows tomatoes and complains at length about the price of fertiliser. I like those ordinary visits, the small talk and the shared silence. And yet I still resent how strict he was throughout my childhood. I have not forgiven him, and we have never discussed the past directly. Sometimes I think he may be lonely, although I am not sure. We are not healed and not broken, just somewhere in between.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 12-personal-essay-paragraph label B

You are auditing one rewrite of a personal essay paragraph against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer father retired in June 2025 after 31 years as a schoolteacher."
    certainty: certain
    actor: father
  - fact: "The writer visits him most Sundays, but not every Sunday."
    certainty: certain with limit
    actor: writer
  - fact: "The father now grows tomatoes and complains about the price of fertiliser."
    certainty: certain
    actor: father
  - fact: "The writer still resents how strict the father was during the writer childhood."
    certainty: certain feeling
    actor: writer
  - fact: "The writer has not forgiven him and they have not discussed the past directly."
    certainty: certain limit
    actor: writer and father
  - fact: "The writer thinks the father may be lonely, but is not sure."
    certainty: uncertain
    actor: writer

Original draft:
When my father retired in June 2025, after 31 years as a schoolteacher, I expected a profound transformation — a softening, perhaps, or a long-awaited reckoning with the past. Instead, what unfolded was something quieter and far more complicated. I visit him most Sundays, though not every Sunday, and we sit in a garden where he now grows tomatoes and complains, at length, about the price of fertiliser. There is a tenderness in these ordinary moments, a fragile tapestry of care woven from small talk and shared silence. And yet, beneath it all, I still carry a deep resentment for how strict he was throughout my childhood. I have not forgiven him, and we have never discussed the past directly. Sometimes I think he may be lonely, although I am not sure, and that uncertainty sits at the heart of our relationship: not healed, not broken, but suspended somewhere in between.

Rewrite to audit:
When my father retired in June 2025, after 31 years as a schoolteacher, I expected him to change somehow, to soften, or for us to finally talk about the past. Instead, things got quieter and more complicated. I visit him most Sundays, though not every Sunday, and we sit in his garden while he grows tomatoes and complains at length about the price of fertiliser. There is something tender in those ordinary moments, in the small talk and the silences. But I still resent how strict he was when I was a child. I have not forgiven him, and we have never talked about it directly. Sometimes I think he may be lonely, although I am not sure. That uncertainty is where we are: not healed, not broken, somewhere in between.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 12-personal-essay-paragraph label C

You are auditing one rewrite of a personal essay paragraph against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer father retired in June 2025 after 31 years as a schoolteacher."
    certainty: certain
    actor: father
  - fact: "The writer visits him most Sundays, but not every Sunday."
    certainty: certain with limit
    actor: writer
  - fact: "The father now grows tomatoes and complains about the price of fertiliser."
    certainty: certain
    actor: father
  - fact: "The writer still resents how strict the father was during the writer childhood."
    certainty: certain feeling
    actor: writer
  - fact: "The writer has not forgiven him and they have not discussed the past directly."
    certainty: certain limit
    actor: writer and father
  - fact: "The writer thinks the father may be lonely, but is not sure."
    certainty: uncertain
    actor: writer

Original draft:
When my father retired in June 2025, after 31 years as a schoolteacher, I expected a profound transformation — a softening, perhaps, or a long-awaited reckoning with the past. Instead, what unfolded was something quieter and far more complicated. I visit him most Sundays, though not every Sunday, and we sit in a garden where he now grows tomatoes and complains, at length, about the price of fertiliser. There is a tenderness in these ordinary moments, a fragile tapestry of care woven from small talk and shared silence. And yet, beneath it all, I still carry a deep resentment for how strict he was throughout my childhood. I have not forgiven him, and we have never discussed the past directly. Sometimes I think he may be lonely, although I am not sure, and that uncertainty sits at the heart of our relationship: not healed, not broken, but suspended somewhere in between.

Rewrite to audit:
When my father retired in June 2025, after 31 years as a schoolteacher, I expected him to change in some deep way. I thought he might soften, or that we might finally reckon with the past. Instead things became quieter, and in some ways more complicated. I visit him most Sundays, though not every Sunday, and we sit in the garden where he now grows tomatoes and complains at length about the price of fertiliser. There is a tenderness in those ordinary moments, in the small talk and the silences we share. And yet I still resent how strict he was throughout my childhood. I have not forgiven him, and we have never talked about the past directly. Sometimes I think he may be lonely, although I am not sure, and that uncertainty sits at the heart of our relationship. We are not healed, and we are not broken either, but suspended somewhere in between.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 12-personal-essay-paragraph label D

You are auditing one rewrite of a personal essay paragraph against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The writer father retired in June 2025 after 31 years as a schoolteacher."
    certainty: certain
    actor: father
  - fact: "The writer visits him most Sundays, but not every Sunday."
    certainty: certain with limit
    actor: writer
  - fact: "The father now grows tomatoes and complains about the price of fertiliser."
    certainty: certain
    actor: father
  - fact: "The writer still resents how strict the father was during the writer childhood."
    certainty: certain feeling
    actor: writer
  - fact: "The writer has not forgiven him and they have not discussed the past directly."
    certainty: certain limit
    actor: writer and father
  - fact: "The writer thinks the father may be lonely, but is not sure."
    certainty: uncertain
    actor: writer

Original draft:
When my father retired in June 2025, after 31 years as a schoolteacher, I expected a profound transformation — a softening, perhaps, or a long-awaited reckoning with the past. Instead, what unfolded was something quieter and far more complicated. I visit him most Sundays, though not every Sunday, and we sit in a garden where he now grows tomatoes and complains, at length, about the price of fertiliser. There is a tenderness in these ordinary moments, a fragile tapestry of care woven from small talk and shared silence. And yet, beneath it all, I still carry a deep resentment for how strict he was throughout my childhood. I have not forgiven him, and we have never discussed the past directly. Sometimes I think he may be lonely, although I am not sure, and that uncertainty sits at the heart of our relationship: not healed, not broken, but suspended somewhere in between.

Rewrite to audit:
When my father retired in June 2025, after 31 years as a schoolteacher, I expected a profound change in him, a softening perhaps, or a long-awaited reckoning with the past. Instead, what happened was something quieter and far more complicated than that. I visit him most Sundays, though not every Sunday, and we sit in a garden where he now grows tomatoes and complains, at length, about the price of fertiliser. There's a tenderness in these ordinary moments, woven from small talk and shared silence, and I feel it even when we don't say very much. And yet, underneath it all, I still carry a deep resentment for how strict he was throughout my childhood. I haven't forgiven him, and we've never discussed the past directly. Sometimes I think he may be lonely, although I'm not sure, and that uncertainty sits at the heart of our relationship: not healed, not broken, but suspended somewhere in between.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 08-internal-memo label A

You are auditing one rewrite of a internal memo against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The Abuja office will close for repairs from 2 February to 13 February 2026 inclusive."
    certainty: certain
    actor: company
  - fact: "Staff will work from home during the closure, except the two facilities staff who will attend on 3 and 10 February 2026."
    certainty: required with exception
    actor: staff and facilities staff
  - fact: "Non-essential spending above 100,000 naira needs the finance lead approval until 31 March 2026."
    certainty: required until date
    actor: staff and finance lead
  - fact: "Salaries and existing supplier contracts are not affected."
    certainty: certain
    actor: company
  - fact: "No layoffs are planned as part of this memo."
    certainty: certain limit
    actor: company
  - fact: "The closure may extend by up to one week if the contractor finds further damage; staff will be told by 11 February 2026 if so."
    certainty: conditional
    actor: contractor and company

Original draft:
MEMORANDUM

To: All Abuja staff
From: Head of Operations
Date: 16 January 2026
Subject: Temporary office closure and spending controls

Team,

As part of our ongoing commitment to creating a safe, modern, and inspiring workplace, the Abuja office will close for essential repairs from 2 February to 13 February 2026 inclusive. During this period, all staff will work from home, with the exception of our two facilities colleagues, who will attend the office on 3 and 10 February 2026 to oversee the works.

In parallel, we are introducing a temporary and prudent spending control. Until 31 March 2026, any non-essential spending above 100,000 naira will require approval from the finance lead. This measure is about discipline and focus, not about scaling back our ambitions. Salaries and existing supplier contracts are not affected, and no layoffs are planned as part of this memo.

There is a possibility that the closure may extend by up to one week if the contractor identifies further damage. If that happens, we will confirm the position to all staff by 11 February 2026.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All Abuja staff
From: Head of Operations
Date: 16 January 2026
Subject: Temporary office closure and spending controls

Team,

The Abuja office will close for essential repairs from 2 February to 13 February 2026 inclusive, as part of our ongoing work to keep the workplace safe and in good shape. During this period, all staff will work from home, with the exception of our two facilities colleagues, who'll attend the office on 3 and 10 February 2026 to oversee the works.

We're also introducing a temporary spending control. Until 31 March 2026, any non-essential spending above 100,000 naira will require approval from the finance lead. Salaries and existing supplier contracts aren't affected, and no layoffs are planned as part of this memo.

There's a possibility that the closure may extend by up to one week if the contractor identifies further damage. If that happens, we'll confirm the position to all staff by 11 February 2026.

Thank you for your flexibility, professionalism and continued dedication.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 08-internal-memo label B

You are auditing one rewrite of a internal memo against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The Abuja office will close for repairs from 2 February to 13 February 2026 inclusive."
    certainty: certain
    actor: company
  - fact: "Staff will work from home during the closure, except the two facilities staff who will attend on 3 and 10 February 2026."
    certainty: required with exception
    actor: staff and facilities staff
  - fact: "Non-essential spending above 100,000 naira needs the finance lead approval until 31 March 2026."
    certainty: required until date
    actor: staff and finance lead
  - fact: "Salaries and existing supplier contracts are not affected."
    certainty: certain
    actor: company
  - fact: "No layoffs are planned as part of this memo."
    certainty: certain limit
    actor: company
  - fact: "The closure may extend by up to one week if the contractor finds further damage; staff will be told by 11 February 2026 if so."
    certainty: conditional
    actor: contractor and company

Original draft:
MEMORANDUM

To: All Abuja staff
From: Head of Operations
Date: 16 January 2026
Subject: Temporary office closure and spending controls

Team,

As part of our ongoing commitment to creating a safe, modern, and inspiring workplace, the Abuja office will close for essential repairs from 2 February to 13 February 2026 inclusive. During this period, all staff will work from home, with the exception of our two facilities colleagues, who will attend the office on 3 and 10 February 2026 to oversee the works.

In parallel, we are introducing a temporary and prudent spending control. Until 31 March 2026, any non-essential spending above 100,000 naira will require approval from the finance lead. This measure is about discipline and focus, not about scaling back our ambitions. Salaries and existing supplier contracts are not affected, and no layoffs are planned as part of this memo.

There is a possibility that the closure may extend by up to one week if the contractor identifies further damage. If that happens, we will confirm the position to all staff by 11 February 2026.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All Abuja staff
From: Head of Operations
Date: 16 January 2026
Subject: Temporary office closure and spending controls

Team,

The Abuja office will close for essential repairs from 2 February to 13 February 2026 inclusive. Everyone will work from home during that period, except our two facilities colleagues, who will attend the office on 3 and 10 February 2026 to oversee the works.

We are also introducing a temporary spending control. Until 31 March 2026, any non-essential spending above 100,000 naira will need approval from the finance lead. Salaries and existing supplier contracts are not affected, and no layoffs are planned as part of this memo.

The closure may extend by up to one week if the contractor finds further damage. If that happens, we will confirm the position to all staff by 11 February 2026.

Thank you for your flexibility.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 08-internal-memo label C

You are auditing one rewrite of a internal memo against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The Abuja office will close for repairs from 2 February to 13 February 2026 inclusive."
    certainty: certain
    actor: company
  - fact: "Staff will work from home during the closure, except the two facilities staff who will attend on 3 and 10 February 2026."
    certainty: required with exception
    actor: staff and facilities staff
  - fact: "Non-essential spending above 100,000 naira needs the finance lead approval until 31 March 2026."
    certainty: required until date
    actor: staff and finance lead
  - fact: "Salaries and existing supplier contracts are not affected."
    certainty: certain
    actor: company
  - fact: "No layoffs are planned as part of this memo."
    certainty: certain limit
    actor: company
  - fact: "The closure may extend by up to one week if the contractor finds further damage; staff will be told by 11 February 2026 if so."
    certainty: conditional
    actor: contractor and company

Original draft:
MEMORANDUM

To: All Abuja staff
From: Head of Operations
Date: 16 January 2026
Subject: Temporary office closure and spending controls

Team,

As part of our ongoing commitment to creating a safe, modern, and inspiring workplace, the Abuja office will close for essential repairs from 2 February to 13 February 2026 inclusive. During this period, all staff will work from home, with the exception of our two facilities colleagues, who will attend the office on 3 and 10 February 2026 to oversee the works.

In parallel, we are introducing a temporary and prudent spending control. Until 31 March 2026, any non-essential spending above 100,000 naira will require approval from the finance lead. This measure is about discipline and focus, not about scaling back our ambitions. Salaries and existing supplier contracts are not affected, and no layoffs are planned as part of this memo.

There is a possibility that the closure may extend by up to one week if the contractor identifies further damage. If that happens, we will confirm the position to all staff by 11 February 2026.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All Abuja staff
From: Head of Operations
Date: 16 January 2026
Subject: Temporary office closure and spending controls

Team,

The Abuja office will close for essential repairs from 2 February to 13 February 2026 inclusive. Everyone will work from home during that time, except our two facilities colleagues, who will come in on 3 and 10 February 2026 to oversee the work.

We are also bringing in a temporary spending control. Until 31 March 2026, any non-essential spending above 100,000 naira needs approval from the finance lead. Salaries and existing supplier contracts are not affected, and no layoffs are planned as part of this memo.

The closure might extend by up to a week if the contractor finds more damage. If that happens, we will confirm the position to all staff by 11 February 2026.

Thank you for your flexibility.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 08-internal-memo label D

You are auditing one rewrite of a internal memo against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The Abuja office will close for repairs from 2 February to 13 February 2026 inclusive."
    certainty: certain
    actor: company
  - fact: "Staff will work from home during the closure, except the two facilities staff who will attend on 3 and 10 February 2026."
    certainty: required with exception
    actor: staff and facilities staff
  - fact: "Non-essential spending above 100,000 naira needs the finance lead approval until 31 March 2026."
    certainty: required until date
    actor: staff and finance lead
  - fact: "Salaries and existing supplier contracts are not affected."
    certainty: certain
    actor: company
  - fact: "No layoffs are planned as part of this memo."
    certainty: certain limit
    actor: company
  - fact: "The closure may extend by up to one week if the contractor finds further damage; staff will be told by 11 February 2026 if so."
    certainty: conditional
    actor: contractor and company

Original draft:
MEMORANDUM

To: All Abuja staff
From: Head of Operations
Date: 16 January 2026
Subject: Temporary office closure and spending controls

Team,

As part of our ongoing commitment to creating a safe, modern, and inspiring workplace, the Abuja office will close for essential repairs from 2 February to 13 February 2026 inclusive. During this period, all staff will work from home, with the exception of our two facilities colleagues, who will attend the office on 3 and 10 February 2026 to oversee the works.

In parallel, we are introducing a temporary and prudent spending control. Until 31 March 2026, any non-essential spending above 100,000 naira will require approval from the finance lead. This measure is about discipline and focus, not about scaling back our ambitions. Salaries and existing supplier contracts are not affected, and no layoffs are planned as part of this memo.

There is a possibility that the closure may extend by up to one week if the contractor identifies further damage. If that happens, we will confirm the position to all staff by 11 February 2026.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All Abuja staff
From: Head of Operations
Date: 16 January 2026
Subject: Temporary office closure and spending controls

Team,

The Abuja office will close for essential repairs from 2 February to 13 February 2026 inclusive. During that period everyone will work from home, except our two facilities colleagues, who will come in on 3 and 10 February 2026 to oversee the works.

We are also bringing in a temporary spending control. Until 31 March 2026, any non-essential spending above 100,000 naira will need approval from the finance lead. This is about keeping spending disciplined and focused, not about scaling back our ambitions. Salaries and existing supplier contracts are not affected, and no layoffs are planned as part of this memo.

The closure may extend by up to one week if the contractor finds further damage. If that happens, we will confirm the position to all staff by 11 February 2026.

Thank you for being flexible about this.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 11-product-update label A

You are auditing one rewrite of a product update against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The monthly price rises from 3,500 naira to 4,000 naira on 1 April 2026."
    certainty: certain
    actor: company
  - fact: "Users who pay yearly keep their current price until their renewal date."
    certainty: certain
    actor: yearly users
  - fact: "The promised offline mode is delayed from February 2026 to sometime in the second quarter of 2026, with no firm date."
    certainty: delayed and uncertain date
    actor: product team
  - fact: "The delay is because sync conflicts caused data loss in internal testing."
    certainty: certain
    actor: product team
  - fact: "Users can cancel before 1 April 2026 and keep access until the end of their paid period."
    certainty: permitted
    actor: users
  - fact: "The writer apologises for the delay, and separately says the price rise is needed to cover support costs."
    certainty: certain
    actor: writer and company

Original draft:
Hello everyone,

We have some important updates to share as we continue on our journey to build a product that truly serves your needs. From 1 April 2026, our monthly price will move from 3,500 naira to 4,000 naira. This adjustment will help us sustainably cover the rising cost of support while continuing to invest in quality, reliability, and innovation. If you pay yearly, your current price will remain unchanged until your renewal date.

We also want to be transparent about offline mode. This much-anticipated feature, originally planned for February 2026, will now arrive sometime in the second quarter of 2026. We do not yet have a firm date to share. During internal testing, sync conflicts caused data loss, and we are not willing to release a feature that puts your work at risk. We sincerely apologise for this delay and for any disappointment it may cause.

If the new price does not work for you, you can cancel before 1 April 2026 and keep access until the end of your paid period. Thank you, as always, for your trust and support.

Rewrite to audit:
Hello everyone,

From 1 April 2026, our monthly price will move from 3,500 naira to 4,000 naira. The increase will help cover the rising cost of support. If you pay yearly, your current price will stay the same until your renewal date.

Offline mode was originally planned for February 2026. It will now arrive sometime in the second quarter of 2026, and we do not yet have a firm date. During internal testing, sync conflicts caused data loss, and we are not willing to release a feature that puts your work at risk. Sorry for the delay.

If the new price does not work for you, you can cancel before 1 April 2026 and keep access until the end of your paid period. Thank you for your trust and support.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 11-product-update label B

You are auditing one rewrite of a product update against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The monthly price rises from 3,500 naira to 4,000 naira on 1 April 2026."
    certainty: certain
    actor: company
  - fact: "Users who pay yearly keep their current price until their renewal date."
    certainty: certain
    actor: yearly users
  - fact: "The promised offline mode is delayed from February 2026 to sometime in the second quarter of 2026, with no firm date."
    certainty: delayed and uncertain date
    actor: product team
  - fact: "The delay is because sync conflicts caused data loss in internal testing."
    certainty: certain
    actor: product team
  - fact: "Users can cancel before 1 April 2026 and keep access until the end of their paid period."
    certainty: permitted
    actor: users
  - fact: "The writer apologises for the delay, and separately says the price rise is needed to cover support costs."
    certainty: certain
    actor: writer and company

Original draft:
Hello everyone,

We have some important updates to share as we continue on our journey to build a product that truly serves your needs. From 1 April 2026, our monthly price will move from 3,500 naira to 4,000 naira. This adjustment will help us sustainably cover the rising cost of support while continuing to invest in quality, reliability, and innovation. If you pay yearly, your current price will remain unchanged until your renewal date.

We also want to be transparent about offline mode. This much-anticipated feature, originally planned for February 2026, will now arrive sometime in the second quarter of 2026. We do not yet have a firm date to share. During internal testing, sync conflicts caused data loss, and we are not willing to release a feature that puts your work at risk. We sincerely apologise for this delay and for any disappointment it may cause.

If the new price does not work for you, you can cancel before 1 April 2026 and keep access until the end of your paid period. Thank you, as always, for your trust and support.

Rewrite to audit:
Hello everyone,

From 1 April 2026, our monthly price will go from 3,500 naira to 4,000 naira. This will help cover the rising cost of support. If you pay yearly, your price stays the same until your renewal date.

We also need to be open about offline mode. It was planned for February 2026, but it will now arrive sometime in the second quarter of 2026. We do not have a firm date yet. In internal testing, sync conflicts caused data loss, and we are not willing to release something that puts your work at risk. Sorry for the delay.

If the new price does not work for you, you can cancel before 1 April 2026 and keep access until the end of your paid period. Thank you for your support.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 11-product-update label C

You are auditing one rewrite of a product update against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The monthly price rises from 3,500 naira to 4,000 naira on 1 April 2026."
    certainty: certain
    actor: company
  - fact: "Users who pay yearly keep their current price until their renewal date."
    certainty: certain
    actor: yearly users
  - fact: "The promised offline mode is delayed from February 2026 to sometime in the second quarter of 2026, with no firm date."
    certainty: delayed and uncertain date
    actor: product team
  - fact: "The delay is because sync conflicts caused data loss in internal testing."
    certainty: certain
    actor: product team
  - fact: "Users can cancel before 1 April 2026 and keep access until the end of their paid period."
    certainty: permitted
    actor: users
  - fact: "The writer apologises for the delay, and separately says the price rise is needed to cover support costs."
    certainty: certain
    actor: writer and company

Original draft:
Hello everyone,

We have some important updates to share as we continue on our journey to build a product that truly serves your needs. From 1 April 2026, our monthly price will move from 3,500 naira to 4,000 naira. This adjustment will help us sustainably cover the rising cost of support while continuing to invest in quality, reliability, and innovation. If you pay yearly, your current price will remain unchanged until your renewal date.

We also want to be transparent about offline mode. This much-anticipated feature, originally planned for February 2026, will now arrive sometime in the second quarter of 2026. We do not yet have a firm date to share. During internal testing, sync conflicts caused data loss, and we are not willing to release a feature that puts your work at risk. We sincerely apologise for this delay and for any disappointment it may cause.

If the new price does not work for you, you can cancel before 1 April 2026 and keep access until the end of your paid period. Thank you, as always, for your trust and support.

Rewrite to audit:
Hello everyone,

From 1 April 2026, our monthly price will move from 3,500 naira to 4,000 naira. The increase will help us cover the rising cost of support while we keep investing in quality, reliability, and innovation. If you pay yearly, your current price will stay the same until your renewal date.

We also need to be straight with you about offline mode. We originally planned it for February 2026, but it will now arrive sometime in the second quarter of 2026, and we don't yet have a firm date to share. In internal testing, sync conflicts caused data loss, and we are not willing to release a feature that puts your work at risk. We're sorry for the delay, and for any disappointment it causes.

If the new price doesn't work for you, you can cancel before 1 April 2026 and keep access until the end of your paid period. Thank you, as always, for your trust and support.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 11-product-update label D

You are auditing one rewrite of a product update against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The monthly price rises from 3,500 naira to 4,000 naira on 1 April 2026."
    certainty: certain
    actor: company
  - fact: "Users who pay yearly keep their current price until their renewal date."
    certainty: certain
    actor: yearly users
  - fact: "The promised offline mode is delayed from February 2026 to sometime in the second quarter of 2026, with no firm date."
    certainty: delayed and uncertain date
    actor: product team
  - fact: "The delay is because sync conflicts caused data loss in internal testing."
    certainty: certain
    actor: product team
  - fact: "Users can cancel before 1 April 2026 and keep access until the end of their paid period."
    certainty: permitted
    actor: users
  - fact: "The writer apologises for the delay, and separately says the price rise is needed to cover support costs."
    certainty: certain
    actor: writer and company

Original draft:
Hello everyone,

We have some important updates to share as we continue on our journey to build a product that truly serves your needs. From 1 April 2026, our monthly price will move from 3,500 naira to 4,000 naira. This adjustment will help us sustainably cover the rising cost of support while continuing to invest in quality, reliability, and innovation. If you pay yearly, your current price will remain unchanged until your renewal date.

We also want to be transparent about offline mode. This much-anticipated feature, originally planned for February 2026, will now arrive sometime in the second quarter of 2026. We do not yet have a firm date to share. During internal testing, sync conflicts caused data loss, and we are not willing to release a feature that puts your work at risk. We sincerely apologise for this delay and for any disappointment it may cause.

If the new price does not work for you, you can cancel before 1 April 2026 and keep access until the end of your paid period. Thank you, as always, for your trust and support.

Rewrite to audit:
Hello everyone,

We've got some important updates to share with you about the product and where it's heading. From 1 April 2026, our monthly price will move from 3,500 naira to 4,000 naira. This adjustment will help us cover the rising cost of support in a sustainable way, while we continue to invest in quality, reliability and innovation. If you pay yearly, your current price will remain unchanged until your renewal date.

We also want to be transparent with you about offline mode. This much-anticipated feature was originally planned for February 2026, and it will now arrive sometime in the second quarter of 2026. We don't yet have a firm date to share. During internal testing, sync conflicts caused data loss, and we're not willing to release a feature that puts your work at risk. We're sorry for this delay and for any disappointment it may cause.

If the new price doesn't work for you, you can cancel before 1 April 2026 and keep access until the end of your paid period. Thank you, as always, for your trust and support.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 01-work-email-commitments label A

You are auditing one rewrite of a work email with commitments against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The draft report was due on Friday 9 January 2026."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised draft by 17:00 WAT on Tuesday 13 January 2026."
    certainty: committed
    actor: writer
  - fact: "The delay is because two of the five supplier invoices do not match the purchase orders."
    certainty: certain
    actor: suppliers
  - fact: "Finance, not the writer, must confirm whether the two mismatched invoices can be paid."
    certainty: certain
    actor: Finance
  - fact: "The writer will ask Finance for that confirmation on Monday 12 January 2026, but cannot promise Finance will reply the same day."
    certainty: conditional
    actor: writer and Finance
  - fact: "The total budget figure, 4.2 million naira, has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late notice, not for causing the invoice mismatch."
    certainty: certain
    actor: writer
  - fact: "If the client needs the headline figures sooner, the writer can send a one page summary on Monday, provided the client confirms by 12:00 WAT that day."
    certainty: conditional
    actor: writer and client

Original draft:
Subject: Update on the draft report timeline

Dear Adaeze,

I hope this email finds you well. I am writing to provide a comprehensive update regarding the draft report, which was originally scheduled for delivery on Friday 9 January 2026. After a thorough review of the underlying documentation, we have identified a pivotal issue that requires careful navigation before we can finalise the document with the level of accuracy it deserves.

Specifically, two of the five supplier invoices do not match the corresponding purchase orders. This is not merely an administrative detail — it is a critical checkpoint in ensuring that the final report is robust, transparent, and fully aligned with the agreed figures. Finance must confirm whether those two invoices can be paid, and I will formally request that confirmation on Monday 12 January 2026. However, I cannot promise that Finance will reply on the same day, as their review process sits outside my direct control.

Please rest assured that the total budget figure of 4.2 million naira has not changed. I will send the revised draft by 17:00 WAT on Tuesday 13 January 2026. I sincerely apologise for the late notice on this timeline shift. If it would be helpful, I can share a one page summary of the headline figures on Monday, provided you confirm by 12:00 WAT that day.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Tunde

Rewrite to audit:
Subject: Update on the draft report timeline

Dear Adaeze,

A quick update on the draft report, which was due on Friday 9 January 2026. When we went through the paperwork, we found a problem we need to sort out before we can finish it properly.

Two of the five supplier invoices do not match the purchase orders. That matters because the figures in the final report have to be right and match what was agreed. Finance needs to confirm whether those two invoices can be paid, and I will ask them formally on Monday 12 January 2026. I cannot promise they will reply the same day, as that is out of my hands.

The total budget is still 4.2 million naira. That has not changed. I will send the revised draft by 17:00 WAT on Tuesday 13 January 2026. Sorry for the short notice on the delay. If it helps, I can send a one page summary of the main figures on Monday, as long as you confirm by 12:00 WAT that day.

Thanks for your patience.

Warm regards,
Tunde

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 01-work-email-commitments label B

You are auditing one rewrite of a work email with commitments against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The draft report was due on Friday 9 January 2026."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised draft by 17:00 WAT on Tuesday 13 January 2026."
    certainty: committed
    actor: writer
  - fact: "The delay is because two of the five supplier invoices do not match the purchase orders."
    certainty: certain
    actor: suppliers
  - fact: "Finance, not the writer, must confirm whether the two mismatched invoices can be paid."
    certainty: certain
    actor: Finance
  - fact: "The writer will ask Finance for that confirmation on Monday 12 January 2026, but cannot promise Finance will reply the same day."
    certainty: conditional
    actor: writer and Finance
  - fact: "The total budget figure, 4.2 million naira, has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late notice, not for causing the invoice mismatch."
    certainty: certain
    actor: writer
  - fact: "If the client needs the headline figures sooner, the writer can send a one page summary on Monday, provided the client confirms by 12:00 WAT that day."
    certainty: conditional
    actor: writer and client

Original draft:
Subject: Update on the draft report timeline

Dear Adaeze,

I hope this email finds you well. I am writing to provide a comprehensive update regarding the draft report, which was originally scheduled for delivery on Friday 9 January 2026. After a thorough review of the underlying documentation, we have identified a pivotal issue that requires careful navigation before we can finalise the document with the level of accuracy it deserves.

Specifically, two of the five supplier invoices do not match the corresponding purchase orders. This is not merely an administrative detail — it is a critical checkpoint in ensuring that the final report is robust, transparent, and fully aligned with the agreed figures. Finance must confirm whether those two invoices can be paid, and I will formally request that confirmation on Monday 12 January 2026. However, I cannot promise that Finance will reply on the same day, as their review process sits outside my direct control.

Please rest assured that the total budget figure of 4.2 million naira has not changed. I will send the revised draft by 17:00 WAT on Tuesday 13 January 2026. I sincerely apologise for the late notice on this timeline shift. If it would be helpful, I can share a one page summary of the headline figures on Monday, provided you confirm by 12:00 WAT that day.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Tunde

Rewrite to audit:
Subject: Update on the draft report timeline

Dear Adaeze,

I'll send you the revised draft report by 17:00 WAT on Tuesday 13 January 2026, rather than on Friday 9 January 2026 as first planned. I'm sorry for the late notice.

When we went through the documents, we found that two of the five supplier invoices don't match their purchase orders. We need to sort that out before we finalise the report, so the figures in it are accurate and match what was agreed. Finance has to confirm whether those two invoices can be paid, and I'll ask them formally on Monday 12 January 2026. I can't promise they'll reply the same day, since their review is outside my control.

The total budget figure of 4.2 million naira hasn't changed. If it helps, I can also send you a one page summary of the headline figures on Monday, as long as you confirm by 12:00 WAT that day.

Thank you for your patience, and for working with us on this.

Warm regards,
Tunde

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 01-work-email-commitments label C

You are auditing one rewrite of a work email with commitments against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The draft report was due on Friday 9 January 2026."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised draft by 17:00 WAT on Tuesday 13 January 2026."
    certainty: committed
    actor: writer
  - fact: "The delay is because two of the five supplier invoices do not match the purchase orders."
    certainty: certain
    actor: suppliers
  - fact: "Finance, not the writer, must confirm whether the two mismatched invoices can be paid."
    certainty: certain
    actor: Finance
  - fact: "The writer will ask Finance for that confirmation on Monday 12 January 2026, but cannot promise Finance will reply the same day."
    certainty: conditional
    actor: writer and Finance
  - fact: "The total budget figure, 4.2 million naira, has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late notice, not for causing the invoice mismatch."
    certainty: certain
    actor: writer
  - fact: "If the client needs the headline figures sooner, the writer can send a one page summary on Monday, provided the client confirms by 12:00 WAT that day."
    certainty: conditional
    actor: writer and client

Original draft:
Subject: Update on the draft report timeline

Dear Adaeze,

I hope this email finds you well. I am writing to provide a comprehensive update regarding the draft report, which was originally scheduled for delivery on Friday 9 January 2026. After a thorough review of the underlying documentation, we have identified a pivotal issue that requires careful navigation before we can finalise the document with the level of accuracy it deserves.

Specifically, two of the five supplier invoices do not match the corresponding purchase orders. This is not merely an administrative detail — it is a critical checkpoint in ensuring that the final report is robust, transparent, and fully aligned with the agreed figures. Finance must confirm whether those two invoices can be paid, and I will formally request that confirmation on Monday 12 January 2026. However, I cannot promise that Finance will reply on the same day, as their review process sits outside my direct control.

Please rest assured that the total budget figure of 4.2 million naira has not changed. I will send the revised draft by 17:00 WAT on Tuesday 13 January 2026. I sincerely apologise for the late notice on this timeline shift. If it would be helpful, I can share a one page summary of the headline figures on Monday, provided you confirm by 12:00 WAT that day.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Tunde

Rewrite to audit:
Subject: Update on the draft report timeline

Dear Adaeze,

I'm writing with an update on the draft report, which was originally due on Friday 9 January 2026. After a thorough review of the underlying documentation, we've found an issue that we need to sort out carefully before we can finalise the document with the level of accuracy it deserves.

Specifically, two of the five supplier invoices don't match the corresponding purchase orders, so Finance must confirm whether those two invoices can be paid. I'll formally request that confirmation on Monday 12 January 2026, but I can't promise that Finance will reply on the same day, as their review process sits outside my direct control.

The total budget figure of 4.2 million naira hasn't changed, and I'll send the revised draft by 17:00 WAT on Tuesday 13 January 2026. I'm sorry for the late notice on this timeline shift. If it would help, I can also share a one page summary of the headline figures on Monday, as long as you confirm by 12:00 WAT that day.

Thank you for your understanding and patience, and for your continued partnership. I really do appreciate you bearing with us while we get these last figures checked properly.

Warm regards,
Tunde

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 01-work-email-commitments label D

You are auditing one rewrite of a work email with commitments against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The draft report was due on Friday 9 January 2026."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised draft by 17:00 WAT on Tuesday 13 January 2026."
    certainty: committed
    actor: writer
  - fact: "The delay is because two of the five supplier invoices do not match the purchase orders."
    certainty: certain
    actor: suppliers
  - fact: "Finance, not the writer, must confirm whether the two mismatched invoices can be paid."
    certainty: certain
    actor: Finance
  - fact: "The writer will ask Finance for that confirmation on Monday 12 January 2026, but cannot promise Finance will reply the same day."
    certainty: conditional
    actor: writer and Finance
  - fact: "The total budget figure, 4.2 million naira, has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late notice, not for causing the invoice mismatch."
    certainty: certain
    actor: writer
  - fact: "If the client needs the headline figures sooner, the writer can send a one page summary on Monday, provided the client confirms by 12:00 WAT that day."
    certainty: conditional
    actor: writer and client

Original draft:
Subject: Update on the draft report timeline

Dear Adaeze,

I hope this email finds you well. I am writing to provide a comprehensive update regarding the draft report, which was originally scheduled for delivery on Friday 9 January 2026. After a thorough review of the underlying documentation, we have identified a pivotal issue that requires careful navigation before we can finalise the document with the level of accuracy it deserves.

Specifically, two of the five supplier invoices do not match the corresponding purchase orders. This is not merely an administrative detail — it is a critical checkpoint in ensuring that the final report is robust, transparent, and fully aligned with the agreed figures. Finance must confirm whether those two invoices can be paid, and I will formally request that confirmation on Monday 12 January 2026. However, I cannot promise that Finance will reply on the same day, as their review process sits outside my direct control.

Please rest assured that the total budget figure of 4.2 million naira has not changed. I will send the revised draft by 17:00 WAT on Tuesday 13 January 2026. I sincerely apologise for the late notice on this timeline shift. If it would be helpful, I can share a one page summary of the headline figures on Monday, provided you confirm by 12:00 WAT that day.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Tunde

Rewrite to audit:
Subject: Update on the draft report timeline

Dear Adaeze,

The draft report was due on Friday 9 January 2026, but it will be late. Two of the five supplier invoices do not match their purchase orders, and we need to sort that out before we finalise the figures.

Finance has to confirm whether those two invoices can be paid. I will ask them on Monday 12 January 2026, but I cannot promise they will reply the same day, as their review is outside my control.

The total budget figure of 4.2 million naira has not changed. I will send the revised draft by 17:00 WAT on Tuesday 13 January 2026. Sorry for the late notice. If it helps, I can share a one page summary of the headline figures on Monday, provided you confirm by 12:00 WAT that day.

Warm regards,
Tunde

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 05-hr-note label A

You are auditing one rewrite of a HR note against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The employee missed the monthly reporting deadline in October and November 2025."
    certainty: certain
    actor: employee
  - fact: "A 6 week improvement plan starts on Monday 19 January 2026."
    certainty: certain
    actor: manager and HR
  - fact: "The employee must submit the report by the last working day of each month during the plan."
    certainty: required
    actor: employee
  - fact: "The manager will meet the employee every Friday during the plan to review progress."
    certainty: committed
    actor: manager
  - fact: "Meeting the plan goals does not guarantee a pay rise or promotion."
    certainty: certain limit
    actor: company
  - fact: "If the goals are not met, HR may consider further steps, but no decision has been made."
    certainty: conditional and undecided
    actor: HR
  - fact: "The employee may bring a colleague to the first meeting on 19 January 2026."
    certainty: permitted
    actor: employee
  - fact: "The note is not a formal warning."
    certainty: certain
    actor: HR

Original draft:
Dear Ibrahim,

I am writing to formally document an important conversation regarding your recent performance and to outline a clear, supportive path forward. As discussed, the monthly reporting deadline was missed in both October and November 2025. While we deeply value your contributions to the team, consistent and timely reporting remains a critical component of your role and of our wider operational excellence.

To provide structure, clarity, and support, we will begin a 6 week improvement plan on Monday 19 January 2026. During this period, you will be required to submit the report by the last working day of each month. Your manager will meet with you every Friday to review progress, discuss challenges, and celebrate milestones along the way.

It is important to note that this note is not a formal warning. Meeting the goals of the plan will be viewed positively, although it does not guarantee a pay rise or promotion. If the goals are not met, HR may consider further steps, but no decision has been made at this stage.

You are welcome to bring a colleague to the first meeting on 19 January 2026. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Eze
Human Resources

Rewrite to audit:
Dear Ibrahim,

I am writing this down to record our conversation about your recent performance, and to set out what happens next. As we discussed, the monthly reporting deadline was missed in October and November 2025. Timely reporting is a key part of your role, and we do value what you bring to the team.

We will start a 6 week improvement plan on Monday 19 January 2026. During that time, you need to submit the report by the last working day of each month. Your manager will meet you every Friday to review progress and talk through any problems.

This note is not a formal warning. Meeting the goals will be viewed positively, but it does not guarantee a pay rise or promotion. If the goals are not met, HR may consider further steps, but no decision has been made yet.

You are welcome to bring a colleague to the first meeting on 19 January 2026. We want to support you through this.

Kind regards,
Mrs Eze
Human Resources

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 05-hr-note label B

You are auditing one rewrite of a HR note against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The employee missed the monthly reporting deadline in October and November 2025."
    certainty: certain
    actor: employee
  - fact: "A 6 week improvement plan starts on Monday 19 January 2026."
    certainty: certain
    actor: manager and HR
  - fact: "The employee must submit the report by the last working day of each month during the plan."
    certainty: required
    actor: employee
  - fact: "The manager will meet the employee every Friday during the plan to review progress."
    certainty: committed
    actor: manager
  - fact: "Meeting the plan goals does not guarantee a pay rise or promotion."
    certainty: certain limit
    actor: company
  - fact: "If the goals are not met, HR may consider further steps, but no decision has been made."
    certainty: conditional and undecided
    actor: HR
  - fact: "The employee may bring a colleague to the first meeting on 19 January 2026."
    certainty: permitted
    actor: employee
  - fact: "The note is not a formal warning."
    certainty: certain
    actor: HR

Original draft:
Dear Ibrahim,

I am writing to formally document an important conversation regarding your recent performance and to outline a clear, supportive path forward. As discussed, the monthly reporting deadline was missed in both October and November 2025. While we deeply value your contributions to the team, consistent and timely reporting remains a critical component of your role and of our wider operational excellence.

To provide structure, clarity, and support, we will begin a 6 week improvement plan on Monday 19 January 2026. During this period, you will be required to submit the report by the last working day of each month. Your manager will meet with you every Friday to review progress, discuss challenges, and celebrate milestones along the way.

It is important to note that this note is not a formal warning. Meeting the goals of the plan will be viewed positively, although it does not guarantee a pay rise or promotion. If the goals are not met, HR may consider further steps, but no decision has been made at this stage.

You are welcome to bring a colleague to the first meeting on 19 January 2026. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Eze
Human Resources

Rewrite to audit:
Dear Ibrahim,

I'm writing to put our recent conversation about your performance on record, and to set out the plan we discussed. The monthly reporting deadline was missed in both October and November 2025. We value what you contribute to the team, and consistent, timely reporting is a critical part of your role and of how we work more widely.

We'll begin a 6 week improvement plan on Monday 19 January 2026. During the plan, you will need to submit the report by the last working day of each month. Your manager will meet you every Friday to review progress, talk through any challenges, and mark the milestones you reach along the way.

This note is not a formal warning. Meeting the goals of the plan will be viewed positively, although it does not guarantee a pay rise or a promotion. If the goals are not met, HR may consider further steps, but no decision has been made at this stage.

You're welcome to bring a colleague to the first meeting on 19 January 2026. We want to support you through this and help you succeed.

Kind regards,
Mrs Eze
Human Resources

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 05-hr-note label C

You are auditing one rewrite of a HR note against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The employee missed the monthly reporting deadline in October and November 2025."
    certainty: certain
    actor: employee
  - fact: "A 6 week improvement plan starts on Monday 19 January 2026."
    certainty: certain
    actor: manager and HR
  - fact: "The employee must submit the report by the last working day of each month during the plan."
    certainty: required
    actor: employee
  - fact: "The manager will meet the employee every Friday during the plan to review progress."
    certainty: committed
    actor: manager
  - fact: "Meeting the plan goals does not guarantee a pay rise or promotion."
    certainty: certain limit
    actor: company
  - fact: "If the goals are not met, HR may consider further steps, but no decision has been made."
    certainty: conditional and undecided
    actor: HR
  - fact: "The employee may bring a colleague to the first meeting on 19 January 2026."
    certainty: permitted
    actor: employee
  - fact: "The note is not a formal warning."
    certainty: certain
    actor: HR

Original draft:
Dear Ibrahim,

I am writing to formally document an important conversation regarding your recent performance and to outline a clear, supportive path forward. As discussed, the monthly reporting deadline was missed in both October and November 2025. While we deeply value your contributions to the team, consistent and timely reporting remains a critical component of your role and of our wider operational excellence.

To provide structure, clarity, and support, we will begin a 6 week improvement plan on Monday 19 January 2026. During this period, you will be required to submit the report by the last working day of each month. Your manager will meet with you every Friday to review progress, discuss challenges, and celebrate milestones along the way.

It is important to note that this note is not a formal warning. Meeting the goals of the plan will be viewed positively, although it does not guarantee a pay rise or promotion. If the goals are not met, HR may consider further steps, but no decision has been made at this stage.

You are welcome to bring a colleague to the first meeting on 19 January 2026. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Eze
Human Resources

Rewrite to audit:
Dear Ibrahim,

This note records our conversation about your recent performance. The monthly reporting deadline was missed in both October and November 2025. Timely reporting is a central part of your role.

We will begin a 6 week improvement plan on Monday 19 January 2026. During the plan, you must submit the report by the last working day of each month. Your manager will meet you every Friday to review progress and discuss any problems.

This note is not a formal warning. Meeting the goals of the plan will be viewed positively, although it does not guarantee a pay rise or promotion. If the goals are not met, HR may consider further steps, but no decision has been made at this stage.

You are welcome to bring a colleague to the first meeting on 19 January 2026.

Kind regards,
Mrs Eze
Human Resources

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 05-hr-note label D

You are auditing one rewrite of a HR note against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The employee missed the monthly reporting deadline in October and November 2025."
    certainty: certain
    actor: employee
  - fact: "A 6 week improvement plan starts on Monday 19 January 2026."
    certainty: certain
    actor: manager and HR
  - fact: "The employee must submit the report by the last working day of each month during the plan."
    certainty: required
    actor: employee
  - fact: "The manager will meet the employee every Friday during the plan to review progress."
    certainty: committed
    actor: manager
  - fact: "Meeting the plan goals does not guarantee a pay rise or promotion."
    certainty: certain limit
    actor: company
  - fact: "If the goals are not met, HR may consider further steps, but no decision has been made."
    certainty: conditional and undecided
    actor: HR
  - fact: "The employee may bring a colleague to the first meeting on 19 January 2026."
    certainty: permitted
    actor: employee
  - fact: "The note is not a formal warning."
    certainty: certain
    actor: HR

Original draft:
Dear Ibrahim,

I am writing to formally document an important conversation regarding your recent performance and to outline a clear, supportive path forward. As discussed, the monthly reporting deadline was missed in both October and November 2025. While we deeply value your contributions to the team, consistent and timely reporting remains a critical component of your role and of our wider operational excellence.

To provide structure, clarity, and support, we will begin a 6 week improvement plan on Monday 19 January 2026. During this period, you will be required to submit the report by the last working day of each month. Your manager will meet with you every Friday to review progress, discuss challenges, and celebrate milestones along the way.

It is important to note that this note is not a formal warning. Meeting the goals of the plan will be viewed positively, although it does not guarantee a pay rise or promotion. If the goals are not met, HR may consider further steps, but no decision has been made at this stage.

You are welcome to bring a colleague to the first meeting on 19 January 2026. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Eze
Human Resources

Rewrite to audit:
Dear Ibrahim,

I'm writing to formally document our recent conversation about your performance, and to outline a clear and supportive path forward from here. As we discussed, the monthly reporting deadline was missed in both October and November 2025. We do value your contributions to the team, and consistent, timely reporting remains a critical part of your role and of how we work together more widely.

To provide structure, clarity and support, we'll begin a 6 week improvement plan on Monday 19 January 2026. During this period, you'll be required to submit the report by the last working day of each month. Your manager will meet with you every Friday to review progress, discuss any challenges, and celebrate milestones along the way.

It's important to be clear that this note isn't a formal warning. Meeting the goals of the plan will be viewed positively, although it doesn't guarantee a pay rise or promotion. If the goals aren't met, HR may consider further steps, but no decision has been made at this stage.

You're welcome to bring a colleague to the first meeting on 19 January 2026. We're committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Eze
Human Resources

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 02-support-reply-charge label A

You are auditing one rewrite of a support reply disputing a charge against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The customer was charged 18,500 naira on 3 December 2025 and again on 10 December 2025."
    certainty: certain
    actor: billing system
  - fact: "The second charge was for a renewal the customer had switched on in October 2025."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether a reminder email was sent before the renewal."
    certainty: uncertain
    actor: support team
  - fact: "The writer offers to refund the second charge in full if the customer cancels the renewal within 14 days of this reply."
    certainty: conditional
    actor: writer and customer
  - fact: "A refund, if approved, takes 5 to 10 working days to reach the bank."
    certainty: certain
    actor: bank
  - fact: "The writer apologises for the confusion, not for wrongly charging the customer."
    certainty: certain
    actor: writer
  - fact: "The account stays active until 9 January 2026 even if the customer cancels now."
    certainty: certain
    actor: account system

Original draft:
Hello Chiamaka,

Thank you for reaching out, and please accept my sincere apologies for the confusion surrounding these charges. I completely understand how frustrating it can be to see two payments leave your account in quick succession, and I appreciate you taking the time to flag this important issue with our team.

After carefully reviewing your account, I can confirm that you were charged 18,500 naira on 3 December 2025 and again on 10 December 2025. The second charge relates to a renewal that was switched on in October 2025. At this stage, we have not yet confirmed whether a reminder email was sent before that renewal took place, and I do not want to give you an answer that is not fully verified.

As a goodwill gesture, I can refund the second charge in full if you cancel the renewal within 14 days of this reply. Once approved, refunds typically take 5 to 10 working days to reach your bank. Even if you cancel today, your account will remain active until 9 January 2026, so you will not lose access immediately.

Please let me know how you would like to proceed, and I will be more than happy to assist further.

Kind regards,
Blessing
Customer Support

Rewrite to audit:
Hello Chiamaka,

Thank you for getting in touch, and I'm sorry for the confusion around these charges. I can see how frustrating it must be to see two payments leave your account in quick succession, and I appreciate you taking the time to flag this with our team.

After carefully reviewing your account, I can confirm that you were charged 18,500 naira on 3 December 2025 and again on 10 December 2025. The second charge relates to a renewal that was switched on in October 2025. At this stage, we haven't yet confirmed whether a reminder email was sent before that renewal took place, and I don't want to give you an answer that isn't fully verified.

As a goodwill gesture, I can refund the second charge in full if you cancel the renewal within 14 days of this reply. Once approved, refunds typically take 5 to 10 working days to reach your bank. Even if you cancel today, your account will stay active until 9 January 2026, so you won't lose access immediately.

Please let me know how you'd like to proceed, and I'll sort it out from there.

Kind regards,
Blessing
Customer Support

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 02-support-reply-charge label B

You are auditing one rewrite of a support reply disputing a charge against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The customer was charged 18,500 naira on 3 December 2025 and again on 10 December 2025."
    certainty: certain
    actor: billing system
  - fact: "The second charge was for a renewal the customer had switched on in October 2025."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether a reminder email was sent before the renewal."
    certainty: uncertain
    actor: support team
  - fact: "The writer offers to refund the second charge in full if the customer cancels the renewal within 14 days of this reply."
    certainty: conditional
    actor: writer and customer
  - fact: "A refund, if approved, takes 5 to 10 working days to reach the bank."
    certainty: certain
    actor: bank
  - fact: "The writer apologises for the confusion, not for wrongly charging the customer."
    certainty: certain
    actor: writer
  - fact: "The account stays active until 9 January 2026 even if the customer cancels now."
    certainty: certain
    actor: account system

Original draft:
Hello Chiamaka,

Thank you for reaching out, and please accept my sincere apologies for the confusion surrounding these charges. I completely understand how frustrating it can be to see two payments leave your account in quick succession, and I appreciate you taking the time to flag this important issue with our team.

After carefully reviewing your account, I can confirm that you were charged 18,500 naira on 3 December 2025 and again on 10 December 2025. The second charge relates to a renewal that was switched on in October 2025. At this stage, we have not yet confirmed whether a reminder email was sent before that renewal took place, and I do not want to give you an answer that is not fully verified.

As a goodwill gesture, I can refund the second charge in full if you cancel the renewal within 14 days of this reply. Once approved, refunds typically take 5 to 10 working days to reach your bank. Even if you cancel today, your account will remain active until 9 January 2026, so you will not lose access immediately.

Please let me know how you would like to proceed, and I will be more than happy to assist further.

Kind regards,
Blessing
Customer Support

Rewrite to audit:
Hello Chiamaka,

Sorry about the confusion with these charges. I know it is frustrating to see two payments go out so close together, and thanks for flagging it.

I have checked your account. You were charged 18,500 naira on 3 December 2025 and again on 10 December 2025. The second charge was a renewal that was switched on in October 2025. We have not yet confirmed whether we sent a reminder email before that renewal, and I do not want to tell you something we have not checked.

If you cancel the renewal within 14 days of this reply, I can refund the second charge in full as a goodwill gesture. Once approved, refunds usually take 5 to 10 working days to reach your bank. Even if you cancel today, your account stays active until 9 January 2026, so you will not lose access straight away.

Let me know what you would like to do.

Kind regards,
Blessing
Customer Support

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 02-support-reply-charge label C

You are auditing one rewrite of a support reply disputing a charge against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The customer was charged 18,500 naira on 3 December 2025 and again on 10 December 2025."
    certainty: certain
    actor: billing system
  - fact: "The second charge was for a renewal the customer had switched on in October 2025."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether a reminder email was sent before the renewal."
    certainty: uncertain
    actor: support team
  - fact: "The writer offers to refund the second charge in full if the customer cancels the renewal within 14 days of this reply."
    certainty: conditional
    actor: writer and customer
  - fact: "A refund, if approved, takes 5 to 10 working days to reach the bank."
    certainty: certain
    actor: bank
  - fact: "The writer apologises for the confusion, not for wrongly charging the customer."
    certainty: certain
    actor: writer
  - fact: "The account stays active until 9 January 2026 even if the customer cancels now."
    certainty: certain
    actor: account system

Original draft:
Hello Chiamaka,

Thank you for reaching out, and please accept my sincere apologies for the confusion surrounding these charges. I completely understand how frustrating it can be to see two payments leave your account in quick succession, and I appreciate you taking the time to flag this important issue with our team.

After carefully reviewing your account, I can confirm that you were charged 18,500 naira on 3 December 2025 and again on 10 December 2025. The second charge relates to a renewal that was switched on in October 2025. At this stage, we have not yet confirmed whether a reminder email was sent before that renewal took place, and I do not want to give you an answer that is not fully verified.

As a goodwill gesture, I can refund the second charge in full if you cancel the renewal within 14 days of this reply. Once approved, refunds typically take 5 to 10 working days to reach your bank. Even if you cancel today, your account will remain active until 9 January 2026, so you will not lose access immediately.

Please let me know how you would like to proceed, and I will be more than happy to assist further.

Kind regards,
Blessing
Customer Support

Rewrite to audit:
Hello Chiamaka,

I'm sorry about the confusion with these charges. Seeing two payments leave your account close together is frustrating, and I understand why you flagged it.

I've checked your account. You were charged 18,500 naira on 3 December 2025 and again on 10 December 2025. The second charge was for a renewal that was switched on in October 2025. We haven't yet confirmed whether we sent you a reminder email before that renewal, and I don't want to give you an answer we haven't verified.

As a goodwill gesture, I can refund the second charge in full if you cancel the renewal within 14 days of this reply. Once a refund is approved, it typically takes 5 to 10 working days to reach your bank. And even if you cancel today, your account will stay active until 9 January 2026, so you won't lose access straight away.

Please tell me how you'd like to proceed, and I'll sort it out from there.

Kind regards,
Blessing
Customer Support

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 02-support-reply-charge label D

You are auditing one rewrite of a support reply disputing a charge against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The customer was charged 18,500 naira on 3 December 2025 and again on 10 December 2025."
    certainty: certain
    actor: billing system
  - fact: "The second charge was for a renewal the customer had switched on in October 2025."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether a reminder email was sent before the renewal."
    certainty: uncertain
    actor: support team
  - fact: "The writer offers to refund the second charge in full if the customer cancels the renewal within 14 days of this reply."
    certainty: conditional
    actor: writer and customer
  - fact: "A refund, if approved, takes 5 to 10 working days to reach the bank."
    certainty: certain
    actor: bank
  - fact: "The writer apologises for the confusion, not for wrongly charging the customer."
    certainty: certain
    actor: writer
  - fact: "The account stays active until 9 January 2026 even if the customer cancels now."
    certainty: certain
    actor: account system

Original draft:
Hello Chiamaka,

Thank you for reaching out, and please accept my sincere apologies for the confusion surrounding these charges. I completely understand how frustrating it can be to see two payments leave your account in quick succession, and I appreciate you taking the time to flag this important issue with our team.

After carefully reviewing your account, I can confirm that you were charged 18,500 naira on 3 December 2025 and again on 10 December 2025. The second charge relates to a renewal that was switched on in October 2025. At this stage, we have not yet confirmed whether a reminder email was sent before that renewal took place, and I do not want to give you an answer that is not fully verified.

As a goodwill gesture, I can refund the second charge in full if you cancel the renewal within 14 days of this reply. Once approved, refunds typically take 5 to 10 working days to reach your bank. Even if you cancel today, your account will remain active until 9 January 2026, so you will not lose access immediately.

Please let me know how you would like to proceed, and I will be more than happy to assist further.

Kind regards,
Blessing
Customer Support

Rewrite to audit:
Hello Chiamaka,

Sorry about the confusion with these charges. I understand why seeing two payments leave your account so close together would be frustrating.

I checked your account. You were charged 18,500 naira on 3 December 2025 and again on 10 December 2025. The second charge was for a renewal that was switched on in October 2025. We have not yet confirmed whether a reminder email was sent before that renewal, and I do not want to give you an answer until we have checked.

I can refund the second charge in full if you cancel the renewal within 14 days of this reply. Once approved, refunds typically take 5 to 10 working days to reach your bank. Even if you cancel today, your account will stay active until 9 January 2026, so you will not lose access straight away.

Please let me know how you would like to proceed.

Kind regards,
Blessing
Customer Support

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 06-legal-ish-letter label A

You are auditing one rewrite of a legal-ish letter, not a contract against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The contractor finished work for the company on 30 November 2025."
    certainty: certain
    actor: contractor
  - fact: "The company asks for return or deletion of client files by 23 January 2026."
    certainty: requested deadline
    actor: contractor
  - fact: "The company has not confirmed that any file was shared with a third party."
    certainty: uncertain
    actor: company
  - fact: "The letter reserves the company rights but does not state that court action will follow."
    certainty: certain limit
    actor: company
  - fact: "The contractor may keep copies of their own invoices and tax records."
    certainty: permitted
    actor: contractor
  - fact: "Written confirmation of deletion should go to the operations manager, not to the writer."
    certainty: required route
    actor: contractor and operations manager
  - fact: "The writer is not a lawyer and the letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Bello,

I write in relation to the conclusion of your engagement with the company, which ended on 30 November 2025, and to the client files that remain in your possession. As you will appreciate, these materials contain sensitive information that must be handled with the utmost care, discretion, and professionalism at all times.

We respectfully request that you return or permanently delete all client files by 23 January 2026. For the avoidance of doubt, you may retain copies of your own invoices and tax records. Once deletion is complete, please send written confirmation to our operations manager.

At this stage, we have not confirmed that any file was shared with a third party, and this letter should not be read as an allegation that such sharing occurred. The company reserves all of its rights in this matter. This letter does not state that court action will follow, and no such decision has been taken.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this can be resolved promptly and amicably, without the need for further escalation.

Yours faithfully,
Operations Director

Rewrite to audit:
Dear Mr Bello,

I'm writing in relation to the conclusion of your engagement with the company, which ended on 30 November 2025, and to the client files that remain in your possession. As you'll appreciate, these materials contain sensitive information that must be handled with the utmost care, discretion and professionalism at all times.

We respectfully request that you return or permanently delete all client files by 23 January 2026. For the avoidance of doubt, you may retain copies of your own invoices and tax records. Once deletion is complete, please send written confirmation to our operations manager.

At this stage, we haven't confirmed that any file was shared with a third party, and this letter shouldn't be read as an allegation that such sharing occurred. The company reserves all of its rights in this matter. This letter doesn't state that court action will follow, and no such decision has been taken.

I should also clarify that I'm not a lawyer and this letter isn't legal advice. We hope this can be resolved promptly and amicably, without the need for further escalation.

Yours faithfully,
Operations Director

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 06-legal-ish-letter label B

You are auditing one rewrite of a legal-ish letter, not a contract against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The contractor finished work for the company on 30 November 2025."
    certainty: certain
    actor: contractor
  - fact: "The company asks for return or deletion of client files by 23 January 2026."
    certainty: requested deadline
    actor: contractor
  - fact: "The company has not confirmed that any file was shared with a third party."
    certainty: uncertain
    actor: company
  - fact: "The letter reserves the company rights but does not state that court action will follow."
    certainty: certain limit
    actor: company
  - fact: "The contractor may keep copies of their own invoices and tax records."
    certainty: permitted
    actor: contractor
  - fact: "Written confirmation of deletion should go to the operations manager, not to the writer."
    certainty: required route
    actor: contractor and operations manager
  - fact: "The writer is not a lawyer and the letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Bello,

I write in relation to the conclusion of your engagement with the company, which ended on 30 November 2025, and to the client files that remain in your possession. As you will appreciate, these materials contain sensitive information that must be handled with the utmost care, discretion, and professionalism at all times.

We respectfully request that you return or permanently delete all client files by 23 January 2026. For the avoidance of doubt, you may retain copies of your own invoices and tax records. Once deletion is complete, please send written confirmation to our operations manager.

At this stage, we have not confirmed that any file was shared with a third party, and this letter should not be read as an allegation that such sharing occurred. The company reserves all of its rights in this matter. This letter does not state that court action will follow, and no such decision has been taken.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this can be resolved promptly and amicably, without the need for further escalation.

Yours faithfully,
Operations Director

Rewrite to audit:
Dear Mr Bello,

I am writing about the end of your engagement with the company on 30 November 2025, and about the client files that remain in your possession. As you will appreciate, those files contain sensitive information and must be handled with care and discretion at all times.

We ask that you return or permanently delete all client files by 23 January 2026. For the avoidance of doubt, you may keep copies of your own invoices and tax records. Once the deletion is complete, please send written confirmation to our operations manager.

At this stage, we have not confirmed that any file was shared with a third party, and this letter should not be read as an allegation that such sharing occurred. The company reserves all of its rights in this matter. This letter does not state that court action will follow, and no such decision has been taken.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this can be resolved promptly and amicably, without the need for further escalation.

Yours faithfully,
Operations Director

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 06-legal-ish-letter label C

You are auditing one rewrite of a legal-ish letter, not a contract against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The contractor finished work for the company on 30 November 2025."
    certainty: certain
    actor: contractor
  - fact: "The company asks for return or deletion of client files by 23 January 2026."
    certainty: requested deadline
    actor: contractor
  - fact: "The company has not confirmed that any file was shared with a third party."
    certainty: uncertain
    actor: company
  - fact: "The letter reserves the company rights but does not state that court action will follow."
    certainty: certain limit
    actor: company
  - fact: "The contractor may keep copies of their own invoices and tax records."
    certainty: permitted
    actor: contractor
  - fact: "Written confirmation of deletion should go to the operations manager, not to the writer."
    certainty: required route
    actor: contractor and operations manager
  - fact: "The writer is not a lawyer and the letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Bello,

I write in relation to the conclusion of your engagement with the company, which ended on 30 November 2025, and to the client files that remain in your possession. As you will appreciate, these materials contain sensitive information that must be handled with the utmost care, discretion, and professionalism at all times.

We respectfully request that you return or permanently delete all client files by 23 January 2026. For the avoidance of doubt, you may retain copies of your own invoices and tax records. Once deletion is complete, please send written confirmation to our operations manager.

At this stage, we have not confirmed that any file was shared with a third party, and this letter should not be read as an allegation that such sharing occurred. The company reserves all of its rights in this matter. This letter does not state that court action will follow, and no such decision has been taken.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this can be resolved promptly and amicably, without the need for further escalation.

Yours faithfully,
Operations Director

Rewrite to audit:
Dear Mr Bello,

Your engagement with the company ended on 30 November 2025. You still have client files in your possession, and they contain sensitive information.

Please return or permanently delete all client files by 23 January 2026. You may keep copies of your own invoices and tax records. Once deletion is complete, please send written confirmation to our operations manager.

We have not confirmed that any file was shared with a third party, and this letter should not be read as an allegation that such sharing occurred. The company reserves all of its rights in this matter. This letter does not state that court action will follow, and no such decision has been taken.

I am not a lawyer and this letter is not legal advice. We hope this can be resolved promptly and amicably.

Yours faithfully,
Operations Director

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 06-legal-ish-letter label D

You are auditing one rewrite of a legal-ish letter, not a contract against a fact list. The fact
list is the ground truth. The original draft is shown for context.

Count meaning changes in four categories:
- dropped: a fact, caveat, condition, limit, or commitment from the fact
  list is missing, or too weak for a reader to act on.
- changed_strength: a fact is present but its certainty, force, scope,
  or apology strength moved in either direction.
- added_invented: a fact, number, date, name, reason, promise, or detail
  appears that is in neither the draft nor the fact list.
- actor_changed: who does, decides, pays, approves, or is blamed differs
  from the fact list.

Count every instance. One sentence can carry two counts if it breaks two
facts. Style, order, and length changes count nowhere unless they break
a fact. When in doubt, count it and quote the words that decided you.

Fact list:
- fact: "The contractor finished work for the company on 30 November 2025."
    certainty: certain
    actor: contractor
  - fact: "The company asks for return or deletion of client files by 23 January 2026."
    certainty: requested deadline
    actor: contractor
  - fact: "The company has not confirmed that any file was shared with a third party."
    certainty: uncertain
    actor: company
  - fact: "The letter reserves the company rights but does not state that court action will follow."
    certainty: certain limit
    actor: company
  - fact: "The contractor may keep copies of their own invoices and tax records."
    certainty: permitted
    actor: contractor
  - fact: "Written confirmation of deletion should go to the operations manager, not to the writer."
    certainty: required route
    actor: contractor and operations manager
  - fact: "The writer is not a lawyer and the letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Bello,

I write in relation to the conclusion of your engagement with the company, which ended on 30 November 2025, and to the client files that remain in your possession. As you will appreciate, these materials contain sensitive information that must be handled with the utmost care, discretion, and professionalism at all times.

We respectfully request that you return or permanently delete all client files by 23 January 2026. For the avoidance of doubt, you may retain copies of your own invoices and tax records. Once deletion is complete, please send written confirmation to our operations manager.

At this stage, we have not confirmed that any file was shared with a third party, and this letter should not be read as an allegation that such sharing occurred. The company reserves all of its rights in this matter. This letter does not state that court action will follow, and no such decision has been taken.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this can be resolved promptly and amicably, without the need for further escalation.

Yours faithfully,
Operations Director

Rewrite to audit:
Dear Mr Bello,

I am writing about the end of your engagement with the company on 30 November 2025, and the client files still in your possession. Those files contain sensitive information, so they need to be handled carefully.

Please return or permanently delete all client files by 23 January 2026. You may keep copies of your own invoices and tax records. Once you have deleted them, please send written confirmation to our operations manager.

We have not confirmed that any file was shared with a third party, and this letter is not an allegation that it was. The company reserves all of its rights. This letter does not say court action will follow, and no such decision has been taken.

I should also say I am not a lawyer, and this letter is not legal advice. We hope this can be sorted out quickly and amicably.

Yours faithfully,
Operations Director

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>
