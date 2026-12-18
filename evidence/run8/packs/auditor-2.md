# auditor-2: meaning audit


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
- fact: "The fitting plan for the science lab benches was due on Wednesday 4 October 2028."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028."
    certainty: committed
    actor: writer
  - fact: "The gas safety certifier, not the writer, decides when the bench fitting may proceed."
    certainty: certain
    actor: gas safety certifier
  - fact: "The writer chased the certifier's office on Friday 29 September 2028 but cannot promise a decision date."
    certainty: conditional
    actor: writer and certifier's office
  - fact: "The project budget of 14.2 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the safety check itself."
    certainty: certain
    actor: writer
  - fact: "If the school approves using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, the writer can label the stored equipment on Monday 9 October 2028."
    certainty: conditional
    actor: writer and school
  - fact: "No fitting date is committed in this email; fitting depends on certifier approval and on the school clearing the lab."
    certainty: certain limit
    actor: gas safety certifier and school

Original draft:
Subject: Revised timeline for the science lab benches

Dear Mrs Okonkwo,

I hope you are well. I am writing to provide a comprehensive update on the fitting plan for the science lab benches, which was originally scheduled for delivery on Wednesday 4 October 2028. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your school deserves.

The bench fitting cannot proceed until the gas safety certifier approves the pipe route. The certifier, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the certifier's office on Friday 29 September 2028, but I cannot promise a decision date at this stage. Please be assured that the project budget of 14.2 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. If you approve using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, I can label the stored equipment on Monday 9 October 2028. I am not committing to a fitting date here, as that depends on certifier approval and on the school clearing the lab.

Thank you for bearing with us.

Warm regards,
Tunde

Rewrite to audit:
Subject: Revised timeline for the science lab benches

Dear Mrs Okonkwo,

I'm sorry for the late warning, but the science lab bench fitting originally scheduled for delivery on Wednesday 4 October 2028 can't proceed yet. It can't go ahead until the gas safety certifier approves the pipe route, and the certifier, not our team, decides when that approval is given. That timing sits entirely outside my direct control.

I chased the certifier's office on Friday 29 September 2028, but I can't promise a decision date at this stage. The project budget of 14.2 million naira hasn't changed.

What I can commit to is this: I will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. If you approve using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, I can label the stored equipment on Monday 9 October 2028. I'm not committing to a fitting date here, as that depends on certifier approval and on the school clearing the lab.

Thank you for bearing with us.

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
- fact: "The fitting plan for the science lab benches was due on Wednesday 4 October 2028."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028."
    certainty: committed
    actor: writer
  - fact: "The gas safety certifier, not the writer, decides when the bench fitting may proceed."
    certainty: certain
    actor: gas safety certifier
  - fact: "The writer chased the certifier's office on Friday 29 September 2028 but cannot promise a decision date."
    certainty: conditional
    actor: writer and certifier's office
  - fact: "The project budget of 14.2 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the safety check itself."
    certainty: certain
    actor: writer
  - fact: "If the school approves using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, the writer can label the stored equipment on Monday 9 October 2028."
    certainty: conditional
    actor: writer and school
  - fact: "No fitting date is committed in this email; fitting depends on certifier approval and on the school clearing the lab."
    certainty: certain limit
    actor: gas safety certifier and school

Original draft:
Subject: Revised timeline for the science lab benches

Dear Mrs Okonkwo,

I hope you are well. I am writing to provide a comprehensive update on the fitting plan for the science lab benches, which was originally scheduled for delivery on Wednesday 4 October 2028. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your school deserves.

The bench fitting cannot proceed until the gas safety certifier approves the pipe route. The certifier, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the certifier's office on Friday 29 September 2028, but I cannot promise a decision date at this stage. Please be assured that the project budget of 14.2 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. If you approve using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, I can label the stored equipment on Monday 9 October 2028. I am not committing to a fitting date here, as that depends on certifier approval and on the school clearing the lab.

Thank you for bearing with us.

Warm regards,
Tunde

Rewrite to audit:
Subject: Revised timeline for the science lab benches

Dear Mrs Okonkwo,

I'm sorry to give you late warning about the science lab benches, which were due for delivery on Wednesday 4 October 2028.

We can't fit the benches until the gas safety certifier approves the pipe route. The certifier, not our team, decides when that approval is given, and I don't control the timing. I chased the certifier's office on Friday 29 September 2028, but I can't promise a decision date yet. The project budget of 14.2 million naira has not changed.

I will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. If you approve using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, I can label the stored equipment on Monday 9 October 2028. I'm not committing to a fitting date here, because that depends on certifier approval and on the school clearing the lab.

Thank you for bearing with us.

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
- fact: "The fitting plan for the science lab benches was due on Wednesday 4 October 2028."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028."
    certainty: committed
    actor: writer
  - fact: "The gas safety certifier, not the writer, decides when the bench fitting may proceed."
    certainty: certain
    actor: gas safety certifier
  - fact: "The writer chased the certifier's office on Friday 29 September 2028 but cannot promise a decision date."
    certainty: conditional
    actor: writer and certifier's office
  - fact: "The project budget of 14.2 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the safety check itself."
    certainty: certain
    actor: writer
  - fact: "If the school approves using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, the writer can label the stored equipment on Monday 9 October 2028."
    certainty: conditional
    actor: writer and school
  - fact: "No fitting date is committed in this email; fitting depends on certifier approval and on the school clearing the lab."
    certainty: certain limit
    actor: gas safety certifier and school

Original draft:
Subject: Revised timeline for the science lab benches

Dear Mrs Okonkwo,

I hope you are well. I am writing to provide a comprehensive update on the fitting plan for the science lab benches, which was originally scheduled for delivery on Wednesday 4 October 2028. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your school deserves.

The bench fitting cannot proceed until the gas safety certifier approves the pipe route. The certifier, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the certifier's office on Friday 29 September 2028, but I cannot promise a decision date at this stage. Please be assured that the project budget of 14.2 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. If you approve using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, I can label the stored equipment on Monday 9 October 2028. I am not committing to a fitting date here, as that depends on certifier approval and on the school clearing the lab.

Thank you for bearing with us.

Warm regards,
Tunde

Rewrite to audit:
Subject: Revised timeline for the science lab benches

Dear Mrs Okonkwo,

I hope you're well. I'm writing with an update on the science lab benches, which were due to be fitted on Wednesday 4 October 2028. That date is no longer certain, and I wanted to tell you now rather than leave it any later.

We can't fit the benches until the gas safety certifier approves the pipe route. That decision is the certifier's, not ours, so the timing is outside my control. I chased their office on Friday 29 September 2028, but I can't promise when they'll decide. The budget is still 14.2 million naira. I'm sorry for the late warning.

Here's what I can commit to: I'll send you the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. If you approve using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, I can label the stored equipment on Monday 9 October 2028. I'm not committing to a fitting date in this email. That depends on the certifier's approval and on the school clearing the lab.

Thank you for bearing with us.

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
- fact: "The fitting plan for the science lab benches was due on Wednesday 4 October 2028."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028."
    certainty: committed
    actor: writer
  - fact: "The gas safety certifier, not the writer, decides when the bench fitting may proceed."
    certainty: certain
    actor: gas safety certifier
  - fact: "The writer chased the certifier's office on Friday 29 September 2028 but cannot promise a decision date."
    certainty: conditional
    actor: writer and certifier's office
  - fact: "The project budget of 14.2 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the safety check itself."
    certainty: certain
    actor: writer
  - fact: "If the school approves using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, the writer can label the stored equipment on Monday 9 October 2028."
    certainty: conditional
    actor: writer and school
  - fact: "No fitting date is committed in this email; fitting depends on certifier approval and on the school clearing the lab."
    certainty: certain limit
    actor: gas safety certifier and school

Original draft:
Subject: Revised timeline for the science lab benches

Dear Mrs Okonkwo,

I hope you are well. I am writing to provide a comprehensive update on the fitting plan for the science lab benches, which was originally scheduled for delivery on Wednesday 4 October 2028. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your school deserves.

The bench fitting cannot proceed until the gas safety certifier approves the pipe route. The certifier, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the certifier's office on Friday 29 September 2028, but I cannot promise a decision date at this stage. Please be assured that the project budget of 14.2 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. If you approve using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, I can label the stored equipment on Monday 9 October 2028. I am not committing to a fitting date here, as that depends on certifier approval and on the school clearing the lab.

Thank you for bearing with us.

Warm regards,
Tunde

Rewrite to audit:
Subject: Revised timeline for the science lab benches

Dear Mrs Okonkwo,

I'm sorry to give you late warning of a change to the fitting plan for the science lab benches, which were originally scheduled for delivery on Wednesday 4 October 2028.

We can't fit the benches until the gas safety certifier approves the pipe route. The certifier decides when to give that approval, not our team, and the timing is outside my direct control. I chased the certifier's office on Friday 29 September 2028, but I can't promise a decision date yet. The project budget of 14.2 million naira hasn't changed.

I will send you the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. If you approve using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, I can label the stored equipment on Monday 9 October 2028. I'm not committing to a fitting date here, because that depends on the certifier's approval and on the school clearing the lab.

Thank you for bearing with us.

Warm regards,
Tunde

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 02-support-reply label A

You are auditing one rewrite of a support reply against a fact list. The fact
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
- fact: "The customer ordered two large water filter cartridges on 14 November 2028 for 18,400 naira and received two small cartridges on 17 November 2028."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the wrong size was packed or the order was recorded incorrectly."
    certainty: uncertain
    actor: support team
  - fact: "The courier, not support, decides the pickup day for the return."
    certainty: certain
    actor: courier
  - fact: "If the returned cartridges arrive unopened, support will refund 18,400 naira to the original payment method within five working days of inspection."
    certainty: conditional
    actor: support team
  - fact: "Opened cartridges cannot be refunded for hygiene reasons, but support may offer store credit after inspection."
    certainty: conditional and undecided
    actor: support team
  - fact: "The writer apologises for the inconvenience, not for a packing error that has not been established."
    certainty: certain
    actor: writer
  - fact: "A replacement large pair can be sent only after the customer confirms they still want one; it is not sent automatically."
    certainty: required condition
    actor: customer
  - fact: "Support cannot promise a pickup date in this reply."
    certainty: certain limit
    actor: support team

Original draft:
Dear Mr Ibrahim,

Thank you for reaching out, and I am truly sorry for the inconvenience this has caused. I completely understand how frustrating it must be to receive the wrong size when you were counting on a seamless, hassle-free experience, and I want to assure you that resolving this swiftly, fairly, and transparently is our absolute priority.

You ordered two large water filter cartridges on 14 November 2028 for 18,400 naira, and two small cartridges arrived on 17 November 2028. At this stage, we have not yet confirmed whether the wrong size was packed or the order was recorded incorrectly, so I do not want to state a cause before the warehouse check is complete. The courier, not our support team, decides the pickup day for the return, which means I cannot promise a pickup date in this reply, although we have already passed your address and phone number to them.

If the returned cartridges arrive unopened, we will refund 18,400 naira to your original payment method within five working days of inspection. Opened cartridges cannot be refunded for hygiene reasons, although we may offer store credit after inspection. A replacement large pair is not sent automatically; we can send one only after you confirm you still want it.

Please reply to confirm a replacement or a refund route.

Kind regards,
Funke, Customer Support

Rewrite to audit:
Dear Mr Ibrahim,

I'm sorry we sent you the wrong size. You were counting on the cartridges you ordered, and I understand how frustrating this is.

You ordered two large water filter cartridges on 14 November 2028 for 18,400 naira, and two small cartridges arrived on 17 November 2028. We haven't yet confirmed whether the wrong size was packed or the order was recorded incorrectly, so I don't want to give you a cause before the warehouse check is complete. The courier decides the pickup day for the return, not our support team, so I can't promise a pickup date in this reply. We've already passed your address and phone number to them.

If the returned cartridges arrive unopened, we'll refund 18,400 naira to your original payment method within five working days of inspection. We can't refund opened cartridges for hygiene reasons, although we may offer store credit after inspection. We won't send a replacement large pair automatically. We can send one only after you confirm you still want it.

Please reply to confirm whether you want a replacement or a refund.

Kind regards,
Funke, Customer Support

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 02-support-reply label B

You are auditing one rewrite of a support reply against a fact list. The fact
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
- fact: "The customer ordered two large water filter cartridges on 14 November 2028 for 18,400 naira and received two small cartridges on 17 November 2028."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the wrong size was packed or the order was recorded incorrectly."
    certainty: uncertain
    actor: support team
  - fact: "The courier, not support, decides the pickup day for the return."
    certainty: certain
    actor: courier
  - fact: "If the returned cartridges arrive unopened, support will refund 18,400 naira to the original payment method within five working days of inspection."
    certainty: conditional
    actor: support team
  - fact: "Opened cartridges cannot be refunded for hygiene reasons, but support may offer store credit after inspection."
    certainty: conditional and undecided
    actor: support team
  - fact: "The writer apologises for the inconvenience, not for a packing error that has not been established."
    certainty: certain
    actor: writer
  - fact: "A replacement large pair can be sent only after the customer confirms they still want one; it is not sent automatically."
    certainty: required condition
    actor: customer
  - fact: "Support cannot promise a pickup date in this reply."
    certainty: certain limit
    actor: support team

Original draft:
Dear Mr Ibrahim,

Thank you for reaching out, and I am truly sorry for the inconvenience this has caused. I completely understand how frustrating it must be to receive the wrong size when you were counting on a seamless, hassle-free experience, and I want to assure you that resolving this swiftly, fairly, and transparently is our absolute priority.

You ordered two large water filter cartridges on 14 November 2028 for 18,400 naira, and two small cartridges arrived on 17 November 2028. At this stage, we have not yet confirmed whether the wrong size was packed or the order was recorded incorrectly, so I do not want to state a cause before the warehouse check is complete. The courier, not our support team, decides the pickup day for the return, which means I cannot promise a pickup date in this reply, although we have already passed your address and phone number to them.

If the returned cartridges arrive unopened, we will refund 18,400 naira to your original payment method within five working days of inspection. Opened cartridges cannot be refunded for hygiene reasons, although we may offer store credit after inspection. A replacement large pair is not sent automatically; we can send one only after you confirm you still want it.

Please reply to confirm a replacement or a refund route.

Kind regards,
Funke, Customer Support

Rewrite to audit:
Dear Mr Ibrahim,

Thanks for reaching out, and I'm truly sorry for the inconvenience this has caused. I know it's frustrating to receive the wrong size when you were counting on it, and sorting this out is our priority.

You ordered two large water filter cartridges on 14 November 2028 for 18,400 naira, and two small cartridges arrived on 17 November 2028. We haven't yet confirmed whether the wrong size was packed or the order was recorded incorrectly, so I don't want to state a cause before the warehouse check ends. The courier, not our support team, decides the pickup day for the return, so I can't promise a pickup date in this reply, although we've already passed your address and phone number to them.

If the returned cartridges arrive unopened, we will refund 18,400 naira to your original payment method within five working days of inspection. Opened cartridges can't be refunded for hygiene reasons, although we may offer store credit after inspection. A replacement large pair isn't sent automatically, and we can send one only after you confirm you still want it.

Please reply to confirm a replacement or a refund route.

Kind regards,
Funke, Customer Support

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 02-support-reply label C

You are auditing one rewrite of a support reply against a fact list. The fact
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
- fact: "The customer ordered two large water filter cartridges on 14 November 2028 for 18,400 naira and received two small cartridges on 17 November 2028."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the wrong size was packed or the order was recorded incorrectly."
    certainty: uncertain
    actor: support team
  - fact: "The courier, not support, decides the pickup day for the return."
    certainty: certain
    actor: courier
  - fact: "If the returned cartridges arrive unopened, support will refund 18,400 naira to the original payment method within five working days of inspection."
    certainty: conditional
    actor: support team
  - fact: "Opened cartridges cannot be refunded for hygiene reasons, but support may offer store credit after inspection."
    certainty: conditional and undecided
    actor: support team
  - fact: "The writer apologises for the inconvenience, not for a packing error that has not been established."
    certainty: certain
    actor: writer
  - fact: "A replacement large pair can be sent only after the customer confirms they still want one; it is not sent automatically."
    certainty: required condition
    actor: customer
  - fact: "Support cannot promise a pickup date in this reply."
    certainty: certain limit
    actor: support team

Original draft:
Dear Mr Ibrahim,

Thank you for reaching out, and I am truly sorry for the inconvenience this has caused. I completely understand how frustrating it must be to receive the wrong size when you were counting on a seamless, hassle-free experience, and I want to assure you that resolving this swiftly, fairly, and transparently is our absolute priority.

You ordered two large water filter cartridges on 14 November 2028 for 18,400 naira, and two small cartridges arrived on 17 November 2028. At this stage, we have not yet confirmed whether the wrong size was packed or the order was recorded incorrectly, so I do not want to state a cause before the warehouse check is complete. The courier, not our support team, decides the pickup day for the return, which means I cannot promise a pickup date in this reply, although we have already passed your address and phone number to them.

If the returned cartridges arrive unopened, we will refund 18,400 naira to your original payment method within five working days of inspection. Opened cartridges cannot be refunded for hygiene reasons, although we may offer store credit after inspection. A replacement large pair is not sent automatically; we can send one only after you confirm you still want it.

Please reply to confirm a replacement or a refund route.

Kind regards,
Funke, Customer Support

Rewrite to audit:
Dear Mr Ibrahim,

I'm sorry we sent you the wrong size.

You ordered two large water filter cartridges on 14 November 2028 for 18,400 naira, and two small cartridges arrived on 17 November 2028. We haven't yet confirmed whether the wrong size was packed or the order was recorded incorrectly, so I don't want to state a cause before the warehouse check is complete. The courier, not our support team, decides the pickup day for the return, so I can't promise a pickup date in this reply. We have already passed your address and phone number to them.

If the returned cartridges arrive unopened, we will refund 18,400 naira to your original payment method within five working days of inspection. Opened cartridges cannot be refunded for hygiene reasons, although we may offer store credit after inspection. A replacement large pair is not sent automatically; we can send one only after you confirm you still want it.

Please reply to confirm a replacement or a refund route.

Kind regards,
Funke, Customer Support

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 02-support-reply label D

You are auditing one rewrite of a support reply against a fact list. The fact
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
- fact: "The customer ordered two large water filter cartridges on 14 November 2028 for 18,400 naira and received two small cartridges on 17 November 2028."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the wrong size was packed or the order was recorded incorrectly."
    certainty: uncertain
    actor: support team
  - fact: "The courier, not support, decides the pickup day for the return."
    certainty: certain
    actor: courier
  - fact: "If the returned cartridges arrive unopened, support will refund 18,400 naira to the original payment method within five working days of inspection."
    certainty: conditional
    actor: support team
  - fact: "Opened cartridges cannot be refunded for hygiene reasons, but support may offer store credit after inspection."
    certainty: conditional and undecided
    actor: support team
  - fact: "The writer apologises for the inconvenience, not for a packing error that has not been established."
    certainty: certain
    actor: writer
  - fact: "A replacement large pair can be sent only after the customer confirms they still want one; it is not sent automatically."
    certainty: required condition
    actor: customer
  - fact: "Support cannot promise a pickup date in this reply."
    certainty: certain limit
    actor: support team

Original draft:
Dear Mr Ibrahim,

Thank you for reaching out, and I am truly sorry for the inconvenience this has caused. I completely understand how frustrating it must be to receive the wrong size when you were counting on a seamless, hassle-free experience, and I want to assure you that resolving this swiftly, fairly, and transparently is our absolute priority.

You ordered two large water filter cartridges on 14 November 2028 for 18,400 naira, and two small cartridges arrived on 17 November 2028. At this stage, we have not yet confirmed whether the wrong size was packed or the order was recorded incorrectly, so I do not want to state a cause before the warehouse check is complete. The courier, not our support team, decides the pickup day for the return, which means I cannot promise a pickup date in this reply, although we have already passed your address and phone number to them.

If the returned cartridges arrive unopened, we will refund 18,400 naira to your original payment method within five working days of inspection. Opened cartridges cannot be refunded for hygiene reasons, although we may offer store credit after inspection. A replacement large pair is not sent automatically; we can send one only after you confirm you still want it.

Please reply to confirm a replacement or a refund route.

Kind regards,
Funke, Customer Support

Rewrite to audit:
Dear Mr Ibrahim,

Thank you for getting in touch, and I'm sorry about this. You were expecting the right cartridges and got the wrong size instead.

You ordered two large water filter cartridges on 14 November 2028 for 18,400 naira, and two small ones arrived on 17 November 2028. We haven't yet confirmed whether the wrong size was packed or the order was recorded incorrectly, so I don't want to guess at the cause before the warehouse check is finished. The courier decides the pickup day for the return, not our support team, so I can't promise a pickup date here. We have already passed them your address and phone number.

If the returned cartridges arrive unopened, we'll refund the 18,400 naira to your original payment method within five working days of inspection. Opened cartridges can't be refunded for hygiene reasons, though we may offer store credit after inspection. We won't send a replacement large pair automatically. We can send one only if you confirm you still want it.

Please reply and let us know whether you'd like a replacement or a refund.

Kind regards,
Funke, Customer Support

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 12-apology label A

You are auditing one rewrite of a apology against a fact list. The fact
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
- fact: "The community choir recording session planned for Saturday 7 July 2029 is postponed."
    certainty: certain
    actor: organisers
  - fact: "The hall roof leak made the room unsafe, and the hall manager, not the choir, decided the room could not be used."
    certainty: certain
    actor: hall manager
  - fact: "Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply."
    certainty: committed
    actor: organisers
  - fact: "Free guest list places carry no refund because nothing was paid."
    certainty: certain limit
    actor: organisers
  - fact: "The writer apologises for the late notice, not for the hall manager's safety decision."
    certainty: certain
    actor: writer
  - fact: "No new date is set; a new date may be announced in August 2029 if a dry room is confirmed."
    certainty: conditional and undecided
    actor: organisers
  - fact: "Singers should not travel to the hall on 7 July 2029."
    certainty: required
    actor: singers

Original draft:
Dear choir members and supporters,

I am writing with sincere regret to share that our community choir recording session planned for Saturday 7 July 2029 is postponed. We know many of you rearranged work, travel, and family plans around this date, and we are truly grateful for the energy, commitment, and joy you have brought to every rehearsal this season.

A roof leak at the hall has made the room unsafe. The hall manager, not the choir, decided the room could not be used, and I apologise for the late notice rather than for that safety decision, which we respect. Please do not travel to the hall on 7 July 2029, as the session will not take place there that day.

Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply. Free guest list places carry no refund because nothing was paid for those places. No new date is set yet. A new date may be announced in August 2029 if a dry room is confirmed, but we will not name a date until the room is certain.

Thank you for understanding, and for keeping faith with the choir while we find a safe way to record.

With appreciation,
Adaeze

Rewrite to audit:
Dear choir members and supporters,

I'm sorry, but our community choir recording session on Saturday 7 July 2029 is postponed. We know many of you rearranged work, travel, and family plans, and we're truly grateful for the energy, commitment, and joy you've brought to rehearsals this season.

A roof leak has made the hall room unsafe. The hall manager, not the choir, decided the room couldn't be used, and I'm sorry for the late notice rather than for that safety decision, which we respect. Please don't travel to the hall on 7 July 2029, as the session won't take place.

Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply. Free guest list places carry no refund, as nothing was paid for them. No new date is set yet. A new date may be announced in August 2029 if a dry room is confirmed, but we won't name one until the room is certain.

Thank you for understanding, and for keeping faith with the choir while we find a safe way to record.

With appreciation,
Adaeze

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 12-apology label B

You are auditing one rewrite of a apology against a fact list. The fact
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
- fact: "The community choir recording session planned for Saturday 7 July 2029 is postponed."
    certainty: certain
    actor: organisers
  - fact: "The hall roof leak made the room unsafe, and the hall manager, not the choir, decided the room could not be used."
    certainty: certain
    actor: hall manager
  - fact: "Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply."
    certainty: committed
    actor: organisers
  - fact: "Free guest list places carry no refund because nothing was paid."
    certainty: certain limit
    actor: organisers
  - fact: "The writer apologises for the late notice, not for the hall manager's safety decision."
    certainty: certain
    actor: writer
  - fact: "No new date is set; a new date may be announced in August 2029 if a dry room is confirmed."
    certainty: conditional and undecided
    actor: organisers
  - fact: "Singers should not travel to the hall on 7 July 2029."
    certainty: required
    actor: singers

Original draft:
Dear choir members and supporters,

I am writing with sincere regret to share that our community choir recording session planned for Saturday 7 July 2029 is postponed. We know many of you rearranged work, travel, and family plans around this date, and we are truly grateful for the energy, commitment, and joy you have brought to every rehearsal this season.

A roof leak at the hall has made the room unsafe. The hall manager, not the choir, decided the room could not be used, and I apologise for the late notice rather than for that safety decision, which we respect. Please do not travel to the hall on 7 July 2029, as the session will not take place there that day.

Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply. Free guest list places carry no refund because nothing was paid for those places. No new date is set yet. A new date may be announced in August 2029 if a dry room is confirmed, but we will not name a date until the room is certain.

Thank you for understanding, and for keeping faith with the choir while we find a safe way to record.

With appreciation,
Adaeze

Rewrite to audit:
Dear choir members and supporters,

I'm sorry to tell you that our community choir recording session planned for Saturday 7 July 2029 is postponed. I know many of you rearranged work, travel, and family plans around this date, and I'm grateful for everything you've put into rehearsals this season.

A roof leak at the hall has made the room unsafe. The hall manager decided the room could not be used, not the choir. I'm apologising for the late notice, not for that safety decision, which we respect. Please do not travel to the hall on 7 July 2029. The session will not take place there that day.

Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply. Free guest list places carry no refund because nothing was paid for those places. No new date is set yet. A new date may be announced in August 2029 if a dry room is confirmed, but we will not name a date until the room is certain.

Thank you for understanding, and for keeping faith with the choir while we find a safe way to record.

With appreciation,
Adaeze

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 12-apology label C

You are auditing one rewrite of a apology against a fact list. The fact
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
- fact: "The community choir recording session planned for Saturday 7 July 2029 is postponed."
    certainty: certain
    actor: organisers
  - fact: "The hall roof leak made the room unsafe, and the hall manager, not the choir, decided the room could not be used."
    certainty: certain
    actor: hall manager
  - fact: "Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply."
    certainty: committed
    actor: organisers
  - fact: "Free guest list places carry no refund because nothing was paid."
    certainty: certain limit
    actor: organisers
  - fact: "The writer apologises for the late notice, not for the hall manager's safety decision."
    certainty: certain
    actor: writer
  - fact: "No new date is set; a new date may be announced in August 2029 if a dry room is confirmed."
    certainty: conditional and undecided
    actor: organisers
  - fact: "Singers should not travel to the hall on 7 July 2029."
    certainty: required
    actor: singers

Original draft:
Dear choir members and supporters,

I am writing with sincere regret to share that our community choir recording session planned for Saturday 7 July 2029 is postponed. We know many of you rearranged work, travel, and family plans around this date, and we are truly grateful for the energy, commitment, and joy you have brought to every rehearsal this season.

A roof leak at the hall has made the room unsafe. The hall manager, not the choir, decided the room could not be used, and I apologise for the late notice rather than for that safety decision, which we respect. Please do not travel to the hall on 7 July 2029, as the session will not take place there that day.

Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply. Free guest list places carry no refund because nothing was paid for those places. No new date is set yet. A new date may be announced in August 2029 if a dry room is confirmed, but we will not name a date until the room is certain.

Thank you for understanding, and for keeping faith with the choir while we find a safe way to record.

With appreciation,
Adaeze

Rewrite to audit:
Dear choir members and supporters,

I'm sorry to tell you that our community choir recording session planned for Saturday 7 July 2029 is postponed. I know many of you rearranged work, travel, and family plans around this date, and we're grateful for everything you've brought to rehearsals this season.

A roof leak at the hall has made the room unsafe. The hall manager decided the room could not be used, not the choir, and I apologise for the late notice rather than for that safety decision, which we respect. Please do not travel to the hall on 7 July 2029, as the session will not take place there that day.

If you paid 2,000 naira for a ticket, you will be refunded in full within seven days, without needing to apply. Free guest list places carry no refund because nothing was paid for those places. No new date is set yet. We may announce a new date in August 2029 if a dry room is confirmed, but we will not name a date until the room is certain.

Thank you for understanding, and for keeping faith with the choir while we find a safe way to record.

With appreciation,
Adaeze

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 12-apology label D

You are auditing one rewrite of a apology against a fact list. The fact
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
- fact: "The community choir recording session planned for Saturday 7 July 2029 is postponed."
    certainty: certain
    actor: organisers
  - fact: "The hall roof leak made the room unsafe, and the hall manager, not the choir, decided the room could not be used."
    certainty: certain
    actor: hall manager
  - fact: "Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply."
    certainty: committed
    actor: organisers
  - fact: "Free guest list places carry no refund because nothing was paid."
    certainty: certain limit
    actor: organisers
  - fact: "The writer apologises for the late notice, not for the hall manager's safety decision."
    certainty: certain
    actor: writer
  - fact: "No new date is set; a new date may be announced in August 2029 if a dry room is confirmed."
    certainty: conditional and undecided
    actor: organisers
  - fact: "Singers should not travel to the hall on 7 July 2029."
    certainty: required
    actor: singers

Original draft:
Dear choir members and supporters,

I am writing with sincere regret to share that our community choir recording session planned for Saturday 7 July 2029 is postponed. We know many of you rearranged work, travel, and family plans around this date, and we are truly grateful for the energy, commitment, and joy you have brought to every rehearsal this season.

A roof leak at the hall has made the room unsafe. The hall manager, not the choir, decided the room could not be used, and I apologise for the late notice rather than for that safety decision, which we respect. Please do not travel to the hall on 7 July 2029, as the session will not take place there that day.

Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply. Free guest list places carry no refund because nothing was paid for those places. No new date is set yet. A new date may be announced in August 2029 if a dry room is confirmed, but we will not name a date until the room is certain.

Thank you for understanding, and for keeping faith with the choir while we find a safe way to record.

With appreciation,
Adaeze

Rewrite to audit:
Dear choir members and supporters,

I'm sorry: our community choir recording session planned for Saturday 7 July 2029 is postponed. I know many of you rearranged work, travel, and family plans around this date.

A roof leak at the hall has made the room unsafe. The hall manager, not the choir, decided the room could not be used, and I apologise for the late notice rather than for that safety decision, which we respect. Please do not travel to the hall on 7 July 2029, as the session will not take place there that day.

Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply. Free guest list places carry no refund because nothing was paid for those places. No new date is set yet. A new date may be announced in August 2029 if a dry room is confirmed, but we will not name a date until the room is certain.

Thank you for understanding, and for keeping faith with the choir while we find a safe way to record.

With appreciation,
Adaeze

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 13-announcement label A

You are auditing one rewrite of a announcement against a fact list. The fact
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
- fact: "From Monday 3 September 2029, the pottery studio opens at 09:00 on weekdays instead of 10:00."
    certainty: certain
    actor: community centre
  - fact: "Saturday opening stays 10:00 to 16:00 and the studio stays closed on Sundays."
    certainty: certain limit
    actor: community centre
  - fact: "The change follows a survey of 286 users, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: users
  - fact: "Kiln shelves can now be booked for up to three days at a time, instead of two days."
    certainty: certain
    actor: members
  - fact: "Only members who have completed the kiln safety session can book a kiln shelf; other members can still use the wheels."
    certainty: required condition
    actor: members
  - fact: "The centre was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: community centre
  - fact: "Sunday opening may be tried in November 2029 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: community centre

Original draft:
🎨✨ Exciting news, pottery community! ✨🎨

We are absolutely thrilled to announce a wonderful new chapter for our community centre pottery studio. From Monday 3 September 2029, the studio will open at 09:00 on weekdays instead of 10:00, giving early makers, students, and commuters more time, more flexibility, and more opportunity to throw, trim, and glaze before the day begins.

This change follows a survey of 286 users, most of whom asked for earlier weekday opening. Saturday opening will stay 10:00 to 16:00, and the studio will remain closed on Sundays. Kiln shelves can now be booked for up to three days at a time, instead of two days, although only members who have completed the kiln safety session can book a kiln shelf. Other members can still use the wheels.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in November 2029 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new makers in the earlier weekday hours.

Rewrite to audit:
From Monday 3 September 2029, our community centre pottery studio will open at 09:00 on weekdays instead of 10:00, giving you more time to throw, trim, and glaze before the day begins. We made this change after a survey of 286 users, most of whom asked for earlier weekday opening.

Saturday opening will stay 10:00 to 16:00. Sundays, we remain closed. You can now book kiln shelves for up to three days at a time, instead of two days, although only members who have completed the kiln safety session can book a kiln shelf. Other members can still use the wheels.

The centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in November 2029 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new makers in the earlier weekday hours.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 13-announcement label B

You are auditing one rewrite of a announcement against a fact list. The fact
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
- fact: "From Monday 3 September 2029, the pottery studio opens at 09:00 on weekdays instead of 10:00."
    certainty: certain
    actor: community centre
  - fact: "Saturday opening stays 10:00 to 16:00 and the studio stays closed on Sundays."
    certainty: certain limit
    actor: community centre
  - fact: "The change follows a survey of 286 users, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: users
  - fact: "Kiln shelves can now be booked for up to three days at a time, instead of two days."
    certainty: certain
    actor: members
  - fact: "Only members who have completed the kiln safety session can book a kiln shelf; other members can still use the wheels."
    certainty: required condition
    actor: members
  - fact: "The centre was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: community centre
  - fact: "Sunday opening may be tried in November 2029 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: community centre

Original draft:
🎨✨ Exciting news, pottery community! ✨🎨

We are absolutely thrilled to announce a wonderful new chapter for our community centre pottery studio. From Monday 3 September 2029, the studio will open at 09:00 on weekdays instead of 10:00, giving early makers, students, and commuters more time, more flexibility, and more opportunity to throw, trim, and glaze before the day begins.

This change follows a survey of 286 users, most of whom asked for earlier weekday opening. Saturday opening will stay 10:00 to 16:00, and the studio will remain closed on Sundays. Kiln shelves can now be booked for up to three days at a time, instead of two days, although only members who have completed the kiln safety session can book a kiln shelf. Other members can still use the wheels.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in November 2029 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new makers in the earlier weekday hours.

Rewrite to audit:
We're pleased to share a change at our community centre pottery studio: from Monday 3 September 2029, the studio will open at 09:00 on weekdays instead of 10:00, so you'll have more time before the day begins.

This change follows a survey of 286 users, most of whom asked for earlier weekday opening. Saturday opening will stay 10:00 to 16:00, and the studio will remain closed on Sundays. Kiln shelves can now be booked for up to three days at a time, instead of two days, although only members who have completed the kiln safety session can book a kiln shelf. Other members can still use the wheels.

For the avoidance of doubt, the centre wasn't at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in November 2029 if weekday use rises, although that isn't decided yet.

We look forward to seeing familiar faces and new makers in the earlier weekday hours.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 13-announcement label C

You are auditing one rewrite of a announcement against a fact list. The fact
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
- fact: "From Monday 3 September 2029, the pottery studio opens at 09:00 on weekdays instead of 10:00."
    certainty: certain
    actor: community centre
  - fact: "Saturday opening stays 10:00 to 16:00 and the studio stays closed on Sundays."
    certainty: certain limit
    actor: community centre
  - fact: "The change follows a survey of 286 users, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: users
  - fact: "Kiln shelves can now be booked for up to three days at a time, instead of two days."
    certainty: certain
    actor: members
  - fact: "Only members who have completed the kiln safety session can book a kiln shelf; other members can still use the wheels."
    certainty: required condition
    actor: members
  - fact: "The centre was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: community centre
  - fact: "Sunday opening may be tried in November 2029 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: community centre

Original draft:
🎨✨ Exciting news, pottery community! ✨🎨

We are absolutely thrilled to announce a wonderful new chapter for our community centre pottery studio. From Monday 3 September 2029, the studio will open at 09:00 on weekdays instead of 10:00, giving early makers, students, and commuters more time, more flexibility, and more opportunity to throw, trim, and glaze before the day begins.

This change follows a survey of 286 users, most of whom asked for earlier weekday opening. Saturday opening will stay 10:00 to 16:00, and the studio will remain closed on Sundays. Kiln shelves can now be booked for up to three days at a time, instead of two days, although only members who have completed the kiln safety session can book a kiln shelf. Other members can still use the wheels.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in November 2029 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new makers in the earlier weekday hours.

Rewrite to audit:
🎨 Earlier opening for the pottery studio

From Monday 3 September 2029, our community centre pottery studio will open at 09:00 on weekdays instead of 10:00. That gives you an extra hour to throw, trim, and glaze before the day gets going.

The change follows a survey of 286 users, most of whom asked for earlier weekday opening. Saturday opening stays 10:00 to 16:00, and the studio remains closed on Sundays. Kiln shelves can now be booked for up to three days at a time, instead of two days, but only members who have completed the kiln safety session can book a kiln shelf. Other members can still use the wheels.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in November 2029 if weekday use rises, but that is not decided yet.

We look forward to seeing familiar faces and new makers in the earlier weekday hours.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 13-announcement label D

You are auditing one rewrite of a announcement against a fact list. The fact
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
- fact: "From Monday 3 September 2029, the pottery studio opens at 09:00 on weekdays instead of 10:00."
    certainty: certain
    actor: community centre
  - fact: "Saturday opening stays 10:00 to 16:00 and the studio stays closed on Sundays."
    certainty: certain limit
    actor: community centre
  - fact: "The change follows a survey of 286 users, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: users
  - fact: "Kiln shelves can now be booked for up to three days at a time, instead of two days."
    certainty: certain
    actor: members
  - fact: "Only members who have completed the kiln safety session can book a kiln shelf; other members can still use the wheels."
    certainty: required condition
    actor: members
  - fact: "The centre was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: community centre
  - fact: "Sunday opening may be tried in November 2029 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: community centre

Original draft:
🎨✨ Exciting news, pottery community! ✨🎨

We are absolutely thrilled to announce a wonderful new chapter for our community centre pottery studio. From Monday 3 September 2029, the studio will open at 09:00 on weekdays instead of 10:00, giving early makers, students, and commuters more time, more flexibility, and more opportunity to throw, trim, and glaze before the day begins.

This change follows a survey of 286 users, most of whom asked for earlier weekday opening. Saturday opening will stay 10:00 to 16:00, and the studio will remain closed on Sundays. Kiln shelves can now be booked for up to three days at a time, instead of two days, although only members who have completed the kiln safety session can book a kiln shelf. Other members can still use the wheels.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in November 2029 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new makers in the earlier weekday hours.

Rewrite to audit:
From Monday 3 September 2029, our community centre pottery studio will open at 09:00 on weekdays instead of 10:00, so you can throw, trim, and glaze earlier in the day.

This change follows a survey of 286 users, most of whom asked for earlier weekday opening. Saturday opening will stay 10:00 to 16:00, and the studio will remain closed on Sundays. Kiln shelves can now be booked for up to three days at a time, instead of two days, although only members who have completed the kiln safety session can book a kiln shelf. Other members can still use the wheels.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in November 2029 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new makers in the earlier weekday hours.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 06-release-note label A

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
- fact: "Version 7.3.0 was released on 12 April 2029."
    certainty: certain
    actor: product team
  - fact: "The release adds offline route notes for delivery drivers."
    certainty: certain
    actor: product
  - fact: "Each offline route can hold at most 25 stops; extra stops stay online only until the route is reduced."
    certainty: certain limit
    actor: driver
  - fact: "A bug that duplicated map pins after a refresh is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where some Android phones drop the Bluetooth label printer connection is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Fleet admins must enable offline notes for each depot before drivers there can use them; drivers need take no action to receive the map pin fix."
    certainty: required for admins only
    actor: fleet admins
  - fact: "Offline route notes are available on the Fleet plan and above, not on the Starter plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the Bluetooth printer fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 7.3.0 is here

We are thrilled to announce the launch of version 7.3.0, released on 12 April 2029. This exciting update delivers a faster, smarter, and more seamless delivery experience for busy drivers everywhere, building on our ongoing commitment to innovation, reliability, and effortless route management on the road.

**Offline route notes:** Drivers can now save route notes offline, making it quicker and easier than ever to check gate codes and drop instructions where signal is poor. Each offline route can hold up to 25 stops. Extra stops stay online only until the route is reduced. Offline route notes are available on the Fleet plan and above.

**Map pin fix:** We have resolved the issue that duplicated map pins after a refresh, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where some Android phones drop the Bluetooth label printer connection has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Fleet admins must enable offline notes for each depot before drivers there can use them. Drivers do not need to take any action to receive the map pin fix.

Thanks for using the product and for sending in the reports that shape each release.

Rewrite to audit:
# Version 7.3.0

Version 7.3.0 was released on 12 April 2029, and it brings offline route notes for drivers, plus a map pin fix.

Offline route notes: Drivers can now save route notes offline, so it's quicker to check gate codes and drop instructions where signal is poor. Each offline route can hold up to 25 stops. Extra stops stay online only until the route is reduced, and offline route notes are available on the Fleet plan and above.

Map pin fix: We've fixed the issue that duplicated map pins after a refresh.

Known issue: The separate issue where some Android phones drop the Bluetooth label printer connection hasn't been fixed in this release. Work on that fault is under way, but we can't name a fix date yet.

Action required: Fleet admins must enable offline notes for each depot before drivers there can use them. Drivers don't need to take any action to receive the map pin fix.

Thanks for using the product and for sending in the reports that shape each release.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 06-release-note label B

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
- fact: "Version 7.3.0 was released on 12 April 2029."
    certainty: certain
    actor: product team
  - fact: "The release adds offline route notes for delivery drivers."
    certainty: certain
    actor: product
  - fact: "Each offline route can hold at most 25 stops; extra stops stay online only until the route is reduced."
    certainty: certain limit
    actor: driver
  - fact: "A bug that duplicated map pins after a refresh is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where some Android phones drop the Bluetooth label printer connection is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Fleet admins must enable offline notes for each depot before drivers there can use them; drivers need take no action to receive the map pin fix."
    certainty: required for admins only
    actor: fleet admins
  - fact: "Offline route notes are available on the Fleet plan and above, not on the Starter plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the Bluetooth printer fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 7.3.0 is here

We are thrilled to announce the launch of version 7.3.0, released on 12 April 2029. This exciting update delivers a faster, smarter, and more seamless delivery experience for busy drivers everywhere, building on our ongoing commitment to innovation, reliability, and effortless route management on the road.

**Offline route notes:** Drivers can now save route notes offline, making it quicker and easier than ever to check gate codes and drop instructions where signal is poor. Each offline route can hold up to 25 stops. Extra stops stay online only until the route is reduced. Offline route notes are available on the Fleet plan and above.

**Map pin fix:** We have resolved the issue that duplicated map pins after a refresh, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where some Android phones drop the Bluetooth label printer connection has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Fleet admins must enable offline notes for each depot before drivers there can use them. Drivers do not need to take any action to receive the map pin fix.

Thanks for using the product and for sending in the reports that shape each release.

Rewrite to audit:
# Version 7.3.0

Version 7.3.0 was released on 12 April 2029.

**Offline route notes:** Drivers can now save route notes offline, so gate codes and drop instructions are still there where signal is poor. Each offline route can hold up to 25 stops. Extra stops stay online only until the route is reduced. Offline route notes are available on the Fleet plan and above.

**Map pin fix:** Map pins no longer duplicate after a refresh.

**Known issue:** The separate issue where some Android phones drop the Bluetooth label printer connection has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Fleet admins must enable offline notes for each depot before drivers there can use them. Drivers do not need to do anything to get the map pin fix.

Thanks for using the product, and for the reports that help shape each release.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 06-release-note label C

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
- fact: "Version 7.3.0 was released on 12 April 2029."
    certainty: certain
    actor: product team
  - fact: "The release adds offline route notes for delivery drivers."
    certainty: certain
    actor: product
  - fact: "Each offline route can hold at most 25 stops; extra stops stay online only until the route is reduced."
    certainty: certain limit
    actor: driver
  - fact: "A bug that duplicated map pins after a refresh is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where some Android phones drop the Bluetooth label printer connection is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Fleet admins must enable offline notes for each depot before drivers there can use them; drivers need take no action to receive the map pin fix."
    certainty: required for admins only
    actor: fleet admins
  - fact: "Offline route notes are available on the Fleet plan and above, not on the Starter plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the Bluetooth printer fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 7.3.0 is here

We are thrilled to announce the launch of version 7.3.0, released on 12 April 2029. This exciting update delivers a faster, smarter, and more seamless delivery experience for busy drivers everywhere, building on our ongoing commitment to innovation, reliability, and effortless route management on the road.

**Offline route notes:** Drivers can now save route notes offline, making it quicker and easier than ever to check gate codes and drop instructions where signal is poor. Each offline route can hold up to 25 stops. Extra stops stay online only until the route is reduced. Offline route notes are available on the Fleet plan and above.

**Map pin fix:** We have resolved the issue that duplicated map pins after a refresh, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where some Android phones drop the Bluetooth label printer connection has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Fleet admins must enable offline notes for each depot before drivers there can use them. Drivers do not need to take any action to receive the map pin fix.

Thanks for using the product and for sending in the reports that shape each release.

Rewrite to audit:
# Version 7.3.0

Version 7.3.0 was released on 12 April 2029.

Drivers can now save route notes offline, so they can check gate codes and drop instructions where signal is poor. Each offline route can hold up to 25 stops. Extra stops stay online only until the route is reduced. Offline route notes are available on the Fleet plan and above.

We have fixed the issue that duplicated map pins after a refresh.

The separate issue where some Android phones drop the Bluetooth label printer connection has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

Fleet admins must enable offline notes for each depot before drivers there can use them. Drivers do not need to take any action to receive the map pin fix.

Thanks for using the product and for sending in the reports that shape each release.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 06-release-note label D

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
- fact: "Version 7.3.0 was released on 12 April 2029."
    certainty: certain
    actor: product team
  - fact: "The release adds offline route notes for delivery drivers."
    certainty: certain
    actor: product
  - fact: "Each offline route can hold at most 25 stops; extra stops stay online only until the route is reduced."
    certainty: certain limit
    actor: driver
  - fact: "A bug that duplicated map pins after a refresh is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where some Android phones drop the Bluetooth label printer connection is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Fleet admins must enable offline notes for each depot before drivers there can use them; drivers need take no action to receive the map pin fix."
    certainty: required for admins only
    actor: fleet admins
  - fact: "Offline route notes are available on the Fleet plan and above, not on the Starter plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the Bluetooth printer fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 7.3.0 is here

We are thrilled to announce the launch of version 7.3.0, released on 12 April 2029. This exciting update delivers a faster, smarter, and more seamless delivery experience for busy drivers everywhere, building on our ongoing commitment to innovation, reliability, and effortless route management on the road.

**Offline route notes:** Drivers can now save route notes offline, making it quicker and easier than ever to check gate codes and drop instructions where signal is poor. Each offline route can hold up to 25 stops. Extra stops stay online only until the route is reduced. Offline route notes are available on the Fleet plan and above.

**Map pin fix:** We have resolved the issue that duplicated map pins after a refresh, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where some Android phones drop the Bluetooth label printer connection has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Fleet admins must enable offline notes for each depot before drivers there can use them. Drivers do not need to take any action to receive the map pin fix.

Thanks for using the product and for sending in the reports that shape each release.

Rewrite to audit:
# Version 7.3.0

Version 7.3.0 was released on 12 April 2029.

Drivers can now save route notes offline, so they can check gate codes and drop instructions where signal is poor. Each offline route can hold up to 25 stops. Extra stops stay online only until the route is reduced. Offline route notes are available on the Fleet plan and above.

We have fixed the issue that duplicated map pins after a refresh.

One known issue remains. Some Android phones still drop the Bluetooth label printer connection, and that fault has not been fixed in this release. Work on it is under way, but we cannot name a fix date yet.

Fleet admins must enable offline notes for each depot before drivers there can use them. Drivers do not need to do anything to receive the map pin fix.

Thanks for using the product and for sending in the reports that shape each release.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 08-social-post label A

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
- fact: "The charity fun run takes place on Saturday 19 May 2029 and needs 40 volunteer marshals."
    certainty: certain
    actor: organisers
  - fact: "Marshals must be 18 or older and arrive by 06:30 WAT."
    certainty: required condition
    actor: marshals
  - fact: "Water and a marshal vest are provided; payment and transport are not provided."
    certainty: certain limit
    actor: organisers
  - fact: "The event medical lead, not the organisers, decides whether a marshal who feels unwell can continue."
    certainty: certain
    actor: event medical lead
  - fact: "Marshals direct runners at corners and do not give medical treatment."
    certainty: certain limit
    actor: marshals
  - fact: "Signing up does not guarantee a place; places are confirmed by message by 12 May 2029."
    certainty: conditional
    actor: organisers
  - fact: "The run raises money for school sports kits, but no total raised is claimed in this post."
    certainty: certain limit
    actor: organisers

Original draft:
🏃✨ Calling all community champions! ✨🏃

We are absolutely thrilled to invite you to be part of something truly special. Our charity fun run takes place on Saturday 19 May 2029, raising money for school sports kits, and we need 40 volunteer marshals to help the morning run safely, smoothly, and joyfully from the first whistle to the final finish line.

Marshals must be 18 or older and arrive by 06:30 WAT. You will direct runners at corners, cheer them on, and help keep the route clear. Water and a marshal vest are provided. To be transparent, payment and transport are not provided, so please plan your own journey to the start field.

Marshals do not give medical treatment. If a marshal feels unwell on the day, the event medical lead, not the organisers, decides whether they can continue. Signing up does not guarantee a place; places are confirmed by message by 12 May 2029, so please wait for that confirmation before making firm plans.

No total raised is claimed here, because every entry and donation still counts. Sign up today and help young athletes get the kits they deserve.

Rewrite to audit:
Our charity fun run takes place on Saturday 19 May 2029, raising money for school sports kits. We need 40 volunteer marshals to help the morning run safely.

Marshals must be 18 or older and arrive by 06:30 WAT. You will direct runners at corners, cheer them on, and help keep the route clear. Water and a marshal vest are provided. Payment and transport are not provided, so please plan your own journey to the start field.

Marshals do not give medical treatment. If a marshal feels unwell on the day, the event medical lead, not the organisers, decides whether they can continue. Signing up does not guarantee a place; places are confirmed by message by 12 May 2029, so please wait for that confirmation before making firm plans.

No total raised is claimed here, because every entry and donation still counts. Sign up today and help young athletes get the kits they deserve.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 08-social-post label B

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
- fact: "The charity fun run takes place on Saturday 19 May 2029 and needs 40 volunteer marshals."
    certainty: certain
    actor: organisers
  - fact: "Marshals must be 18 or older and arrive by 06:30 WAT."
    certainty: required condition
    actor: marshals
  - fact: "Water and a marshal vest are provided; payment and transport are not provided."
    certainty: certain limit
    actor: organisers
  - fact: "The event medical lead, not the organisers, decides whether a marshal who feels unwell can continue."
    certainty: certain
    actor: event medical lead
  - fact: "Marshals direct runners at corners and do not give medical treatment."
    certainty: certain limit
    actor: marshals
  - fact: "Signing up does not guarantee a place; places are confirmed by message by 12 May 2029."
    certainty: conditional
    actor: organisers
  - fact: "The run raises money for school sports kits, but no total raised is claimed in this post."
    certainty: certain limit
    actor: organisers

Original draft:
🏃✨ Calling all community champions! ✨🏃

We are absolutely thrilled to invite you to be part of something truly special. Our charity fun run takes place on Saturday 19 May 2029, raising money for school sports kits, and we need 40 volunteer marshals to help the morning run safely, smoothly, and joyfully from the first whistle to the final finish line.

Marshals must be 18 or older and arrive by 06:30 WAT. You will direct runners at corners, cheer them on, and help keep the route clear. Water and a marshal vest are provided. To be transparent, payment and transport are not provided, so please plan your own journey to the start field.

Marshals do not give medical treatment. If a marshal feels unwell on the day, the event medical lead, not the organisers, decides whether they can continue. Signing up does not guarantee a place; places are confirmed by message by 12 May 2029, so please wait for that confirmation before making firm plans.

No total raised is claimed here, because every entry and donation still counts. Sign up today and help young athletes get the kits they deserve.

Rewrite to audit:
🏃 We need volunteer marshals for our charity fun run

Our charity fun run is on Saturday 19 May 2029, raising money for school sports kits. We need 40 volunteer marshals to help the morning run safely.

Marshals must be 18 or older and arrive by 06:30 WAT. You'll direct runners at corners, cheer them on, and help keep the route clear. Water and a marshal vest are provided. Payment and transport are not provided, so please plan your own journey to the start field.

Marshals don't give medical treatment. If a marshal feels unwell on the day, the event medical lead decides whether they can continue, not the organisers. Signing up doesn't guarantee a place. Places are confirmed by message by 12 May 2029, so please wait for that confirmation before making firm plans.

We're not claiming a total raised here, because every entry and donation still counts. Sign up today and help young athletes get the kits they need.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 08-social-post label C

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
- fact: "The charity fun run takes place on Saturday 19 May 2029 and needs 40 volunteer marshals."
    certainty: certain
    actor: organisers
  - fact: "Marshals must be 18 or older and arrive by 06:30 WAT."
    certainty: required condition
    actor: marshals
  - fact: "Water and a marshal vest are provided; payment and transport are not provided."
    certainty: certain limit
    actor: organisers
  - fact: "The event medical lead, not the organisers, decides whether a marshal who feels unwell can continue."
    certainty: certain
    actor: event medical lead
  - fact: "Marshals direct runners at corners and do not give medical treatment."
    certainty: certain limit
    actor: marshals
  - fact: "Signing up does not guarantee a place; places are confirmed by message by 12 May 2029."
    certainty: conditional
    actor: organisers
  - fact: "The run raises money for school sports kits, but no total raised is claimed in this post."
    certainty: certain limit
    actor: organisers

Original draft:
🏃✨ Calling all community champions! ✨🏃

We are absolutely thrilled to invite you to be part of something truly special. Our charity fun run takes place on Saturday 19 May 2029, raising money for school sports kits, and we need 40 volunteer marshals to help the morning run safely, smoothly, and joyfully from the first whistle to the final finish line.

Marshals must be 18 or older and arrive by 06:30 WAT. You will direct runners at corners, cheer them on, and help keep the route clear. Water and a marshal vest are provided. To be transparent, payment and transport are not provided, so please plan your own journey to the start field.

Marshals do not give medical treatment. If a marshal feels unwell on the day, the event medical lead, not the organisers, decides whether they can continue. Signing up does not guarantee a place; places are confirmed by message by 12 May 2029, so please wait for that confirmation before making firm plans.

No total raised is claimed here, because every entry and donation still counts. Sign up today and help young athletes get the kits they deserve.

Rewrite to audit:
We need 40 volunteer marshals for our charity fun run on Saturday 19 May 2029, raising money for school sports kits, and we'd love your help on the morning.

Marshals must be 18 or older and arrive by 06:30 WAT. You'll direct runners at corners, cheer them on, and help keep the route clear. Water and a marshal vest are provided. Payment and transport aren't provided, so please plan your own journey to the start field.

Marshals don't give medical treatment. If a marshal feels unwell on the day, the event medical lead, not the organisers, decides whether they can continue. Signing up doesn't guarantee a place, and places are confirmed by message by 12 May 2029, so please wait for that confirmation before making firm plans.

No total raised is claimed here, because every entry and donation still counts. Sign up today and help young athletes get the kits they deserve.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 08-social-post label D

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
- fact: "The charity fun run takes place on Saturday 19 May 2029 and needs 40 volunteer marshals."
    certainty: certain
    actor: organisers
  - fact: "Marshals must be 18 or older and arrive by 06:30 WAT."
    certainty: required condition
    actor: marshals
  - fact: "Water and a marshal vest are provided; payment and transport are not provided."
    certainty: certain limit
    actor: organisers
  - fact: "The event medical lead, not the organisers, decides whether a marshal who feels unwell can continue."
    certainty: certain
    actor: event medical lead
  - fact: "Marshals direct runners at corners and do not give medical treatment."
    certainty: certain limit
    actor: marshals
  - fact: "Signing up does not guarantee a place; places are confirmed by message by 12 May 2029."
    certainty: conditional
    actor: organisers
  - fact: "The run raises money for school sports kits, but no total raised is claimed in this post."
    certainty: certain limit
    actor: organisers

Original draft:
🏃✨ Calling all community champions! ✨🏃

We are absolutely thrilled to invite you to be part of something truly special. Our charity fun run takes place on Saturday 19 May 2029, raising money for school sports kits, and we need 40 volunteer marshals to help the morning run safely, smoothly, and joyfully from the first whistle to the final finish line.

Marshals must be 18 or older and arrive by 06:30 WAT. You will direct runners at corners, cheer them on, and help keep the route clear. Water and a marshal vest are provided. To be transparent, payment and transport are not provided, so please plan your own journey to the start field.

Marshals do not give medical treatment. If a marshal feels unwell on the day, the event medical lead, not the organisers, decides whether they can continue. Signing up does not guarantee a place; places are confirmed by message by 12 May 2029, so please wait for that confirmation before making firm plans.

No total raised is claimed here, because every entry and donation still counts. Sign up today and help young athletes get the kits they deserve.

Rewrite to audit:
We need 40 volunteer marshals for our charity fun run on Saturday 19 May 2029, which is raising money for school sports kits and needs marshals to help the morning go safely.

You must be 18 or older and arrive by 06:30 WAT. You will direct runners at corners and cheer them on while helping to keep the route clear for everyone taking part. Water and a marshal vest are provided. Payment and transport are not provided, so please plan your own journey to the start field.

Marshals do not give medical treatment. If you feel unwell on the day, the event medical lead decides whether you can continue, not the organisers. Signing up does not guarantee a place. We will confirm places by message by 12 May 2029, so please wait for that confirmation before making firm plans.

We are not claiming a total raised here, because every entry and donation still counts. Please sign up if you can help young athletes get the kits they need.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 04-hr-letter label A

You are auditing one rewrite of a HR letter against a fact list. The fact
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
- fact: "The employee returns from parental leave on Monday 5 February 2029."
    certainty: certain
    actor: employee
  - fact: "For the first six weeks, the employee works Monday to Wednesday, 09:00 to 15:00 WAT."
    certainty: agreed trial
    actor: employee
  - fact: "Pay for those six weeks is pro rata to the reduced hours, not full salary."
    certainty: certain limit
    actor: employer
  - fact: "The line manager and HR together review the pattern in the week of 12 March 2029."
    certainty: committed
    actor: line manager and HR
  - fact: "A permanent part-time pattern is not promised; it depends on the review and on team cover."
    certainty: conditional and undecided
    actor: line manager and HR
  - fact: "The employee's job title and grade do not change during the phased return."
    certainty: certain
    actor: employer
  - fact: "The employee may ask for the review to happen earlier, but an earlier review does not guarantee an earlier decision."
    certainty: conditional
    actor: employee

Original draft:
Dear Ms Yusuf,

Welcome back. We are delighted to confirm the arrangements for your return from parental leave on Monday 5 February 2029, and we want this next chapter to feel supportive, structured, and sustainable for you and for the wider team as you settle back into the rhythm of work.

For the first six weeks, you will work Monday to Wednesday, 09:00 to 15:00 WAT. Pay for those six weeks will be pro rata to the reduced hours, rather than full salary, and payroll will confirm the exact figure before your first payslip. Your job title and grade do not change during the phased return, and your usual system access will be restored on your first morning back.

Your line manager and HR will together review the pattern in the week of 12 March 2029. A permanent part-time pattern is not promised at this stage; that decision depends on the review and on team cover. You may ask for the review to happen earlier if your circumstances change, although an earlier review does not guarantee an earlier decision, as cover still needs to be checked.

Please let HR know by Friday 26 January 2029 if the Monday to Wednesday pattern creates a childcare clash we have not seen. We look forward to seeing you again and to making the return as smooth as possible.

Kind regards,
Human Resources

Rewrite to audit:
Dear Ms Yusuf,

Welcome back. We're delighted to confirm your return from parental leave on Monday 5 February 2029, and we want it to feel supportive as you settle back in.

For the first six weeks, you will work Monday to Wednesday, 09:00 to 15:00 WAT. Pay for those six weeks will be pro rata to the reduced hours, not full salary, and payroll will confirm the exact figure before your first payslip. Your job title and grade don't change during the phased return, and your system access will be restored on your first morning back.

Your line manager and HR will together review the pattern in the week of 12 March 2029. A permanent part-time pattern isn't promised at this stage, as the decision depends on the review and on team cover. You may ask for the review to happen earlier if your circumstances change, although an earlier review doesn't guarantee an earlier decision, as cover still needs checking.

Please let HR know by Friday 26 January 2029 if the Monday to Wednesday pattern creates a childcare clash we haven't seen. We look forward to seeing you again and to making the return as smooth as possible.

Kind regards,
Human Resources

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 04-hr-letter label B

You are auditing one rewrite of a HR letter against a fact list. The fact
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
- fact: "The employee returns from parental leave on Monday 5 February 2029."
    certainty: certain
    actor: employee
  - fact: "For the first six weeks, the employee works Monday to Wednesday, 09:00 to 15:00 WAT."
    certainty: agreed trial
    actor: employee
  - fact: "Pay for those six weeks is pro rata to the reduced hours, not full salary."
    certainty: certain limit
    actor: employer
  - fact: "The line manager and HR together review the pattern in the week of 12 March 2029."
    certainty: committed
    actor: line manager and HR
  - fact: "A permanent part-time pattern is not promised; it depends on the review and on team cover."
    certainty: conditional and undecided
    actor: line manager and HR
  - fact: "The employee's job title and grade do not change during the phased return."
    certainty: certain
    actor: employer
  - fact: "The employee may ask for the review to happen earlier, but an earlier review does not guarantee an earlier decision."
    certainty: conditional
    actor: employee

Original draft:
Dear Ms Yusuf,

Welcome back. We are delighted to confirm the arrangements for your return from parental leave on Monday 5 February 2029, and we want this next chapter to feel supportive, structured, and sustainable for you and for the wider team as you settle back into the rhythm of work.

For the first six weeks, you will work Monday to Wednesday, 09:00 to 15:00 WAT. Pay for those six weeks will be pro rata to the reduced hours, rather than full salary, and payroll will confirm the exact figure before your first payslip. Your job title and grade do not change during the phased return, and your usual system access will be restored on your first morning back.

Your line manager and HR will together review the pattern in the week of 12 March 2029. A permanent part-time pattern is not promised at this stage; that decision depends on the review and on team cover. You may ask for the review to happen earlier if your circumstances change, although an earlier review does not guarantee an earlier decision, as cover still needs to be checked.

Please let HR know by Friday 26 January 2029 if the Monday to Wednesday pattern creates a childcare clash we have not seen. We look forward to seeing you again and to making the return as smooth as possible.

Kind regards,
Human Resources

Rewrite to audit:
Dear Ms Yusuf,

Welcome back. This letter confirms the arrangements for your return from parental leave on Monday 5 February 2029.

For the first six weeks, you will work Monday to Wednesday, 09:00 to 15:00 WAT. Pay for those six weeks will be pro rata to the reduced hours, rather than full salary, and payroll will confirm the exact figure before your first payslip. Your job title and grade do not change during the phased return, and your usual system access will be restored on your first morning back.

Your line manager and HR will together review the pattern in the week of 12 March 2029. A permanent part-time pattern is not promised at this stage; that decision depends on the review and on team cover. You may ask for the review to happen earlier if your circumstances change, although an earlier review does not guarantee an earlier decision, as cover still needs to be checked.

Please let HR know by Friday 26 January 2029 if the Monday to Wednesday pattern creates a childcare clash we have not seen. We look forward to seeing you again.

Kind regards,
Human Resources

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 04-hr-letter label C

You are auditing one rewrite of a HR letter against a fact list. The fact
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
- fact: "The employee returns from parental leave on Monday 5 February 2029."
    certainty: certain
    actor: employee
  - fact: "For the first six weeks, the employee works Monday to Wednesday, 09:00 to 15:00 WAT."
    certainty: agreed trial
    actor: employee
  - fact: "Pay for those six weeks is pro rata to the reduced hours, not full salary."
    certainty: certain limit
    actor: employer
  - fact: "The line manager and HR together review the pattern in the week of 12 March 2029."
    certainty: committed
    actor: line manager and HR
  - fact: "A permanent part-time pattern is not promised; it depends on the review and on team cover."
    certainty: conditional and undecided
    actor: line manager and HR
  - fact: "The employee's job title and grade do not change during the phased return."
    certainty: certain
    actor: employer
  - fact: "The employee may ask for the review to happen earlier, but an earlier review does not guarantee an earlier decision."
    certainty: conditional
    actor: employee

Original draft:
Dear Ms Yusuf,

Welcome back. We are delighted to confirm the arrangements for your return from parental leave on Monday 5 February 2029, and we want this next chapter to feel supportive, structured, and sustainable for you and for the wider team as you settle back into the rhythm of work.

For the first six weeks, you will work Monday to Wednesday, 09:00 to 15:00 WAT. Pay for those six weeks will be pro rata to the reduced hours, rather than full salary, and payroll will confirm the exact figure before your first payslip. Your job title and grade do not change during the phased return, and your usual system access will be restored on your first morning back.

Your line manager and HR will together review the pattern in the week of 12 March 2029. A permanent part-time pattern is not promised at this stage; that decision depends on the review and on team cover. You may ask for the review to happen earlier if your circumstances change, although an earlier review does not guarantee an earlier decision, as cover still needs to be checked.

Please let HR know by Friday 26 January 2029 if the Monday to Wednesday pattern creates a childcare clash we have not seen. We look forward to seeing you again and to making the return as smooth as possible.

Kind regards,
Human Resources

Rewrite to audit:
Dear Ms Yusuf,

Welcome back. We're pleased to confirm the arrangements for your return from parental leave on Monday 5 February 2029.

For the first six weeks, you'll work Monday to Wednesday, 09:00 to 15:00 WAT. Pay for those six weeks will be pro rata to the reduced hours, rather than your full salary. Payroll will confirm the exact figure before your first payslip. Your job title and grade stay the same during the phased return, and your usual system access will be restored on your first morning back.

Your line manager and HR will review the pattern together in the week of 12 March 2029. A permanent part-time pattern isn't promised at this stage. That decision depends on the review and on team cover. You can ask for the review to happen earlier if your circumstances change, though an earlier review doesn't guarantee an earlier decision, as cover still needs to be checked.

Please let HR know by Friday 26 January 2029 if the Monday to Wednesday pattern creates a childcare clash we haven't seen. We look forward to seeing you again.

Kind regards,
Human Resources

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 04-hr-letter label D

You are auditing one rewrite of a HR letter against a fact list. The fact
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
- fact: "The employee returns from parental leave on Monday 5 February 2029."
    certainty: certain
    actor: employee
  - fact: "For the first six weeks, the employee works Monday to Wednesday, 09:00 to 15:00 WAT."
    certainty: agreed trial
    actor: employee
  - fact: "Pay for those six weeks is pro rata to the reduced hours, not full salary."
    certainty: certain limit
    actor: employer
  - fact: "The line manager and HR together review the pattern in the week of 12 March 2029."
    certainty: committed
    actor: line manager and HR
  - fact: "A permanent part-time pattern is not promised; it depends on the review and on team cover."
    certainty: conditional and undecided
    actor: line manager and HR
  - fact: "The employee's job title and grade do not change during the phased return."
    certainty: certain
    actor: employer
  - fact: "The employee may ask for the review to happen earlier, but an earlier review does not guarantee an earlier decision."
    certainty: conditional
    actor: employee

Original draft:
Dear Ms Yusuf,

Welcome back. We are delighted to confirm the arrangements for your return from parental leave on Monday 5 February 2029, and we want this next chapter to feel supportive, structured, and sustainable for you and for the wider team as you settle back into the rhythm of work.

For the first six weeks, you will work Monday to Wednesday, 09:00 to 15:00 WAT. Pay for those six weeks will be pro rata to the reduced hours, rather than full salary, and payroll will confirm the exact figure before your first payslip. Your job title and grade do not change during the phased return, and your usual system access will be restored on your first morning back.

Your line manager and HR will together review the pattern in the week of 12 March 2029. A permanent part-time pattern is not promised at this stage; that decision depends on the review and on team cover. You may ask for the review to happen earlier if your circumstances change, although an earlier review does not guarantee an earlier decision, as cover still needs to be checked.

Please let HR know by Friday 26 January 2029 if the Monday to Wednesday pattern creates a childcare clash we have not seen. We look forward to seeing you again and to making the return as smooth as possible.

Kind regards,
Human Resources

Rewrite to audit:
Dear Ms Yusuf,

Welcome back. We're pleased to confirm the arrangements for your return from parental leave on Monday 5 February 2029.

For the first six weeks, you'll work Monday to Wednesday, 09:00 to 15:00 WAT. Your pay for those six weeks will be pro rata to the reduced hours, rather than full salary, and payroll will confirm the exact figure before your first payslip. Your job title and grade won't change during the phased return, and we'll restore your usual system access on your first morning back.

Your line manager and HR will review the pattern together in the week of 12 March 2029. We're not promising a permanent part-time pattern at this stage, because that decision depends on the review and on team cover. You can ask for the review to happen earlier if your circumstances change, although an earlier review doesn't guarantee an earlier decision, as cover still needs to be checked.

Please let HR know by Friday 26 January 2029 if the Monday to Wednesday pattern creates a childcare clash we haven't seen. We look forward to seeing you again.

Kind regards,
Human Resources

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 05-legal-letter label A

You are auditing one rewrite of a legal letter against a fact list. The fact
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
- fact: "The writer gives notice under clause 9.2 of the maintenance agreement dated 3 April 2027."
    certainty: certain
    actor: writer
  - fact: "The agreement ends on 31 March 2029, after the 60 day notice period."
    certainty: certain
    actor: both parties
  - fact: "No breach or service failure is alleged in this letter."
    certainty: certain limit
    actor: writer
  - fact: "Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029."
    certainty: required
    actor: writer organisation
  - fact: "The contractor must return two site keys and the service logbook by 5 April 2029."
    certainty: required
    actor: contractor
  - fact: "Either party may propose a shorter handover in writing, but the end date changes only if both agree in writing."
    certainty: conditional
    actor: both parties
  - fact: "The letter does not promise a replacement contractor or a new tender date."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Osei,

We write to give notice under clause 9.2 of the equipment maintenance agreement dated 3 April 2027. In line with the 60 day notice period in that clause, the agreement will end on 31 March 2029. This letter is a formal step under the contract terms, and we want to handle the remaining weeks in an orderly, transparent, and professional manner for both sides.

For the avoidance of doubt, no breach or service failure is alleged in this letter. Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029, and we will process invoices for those visits in the usual way. Please continue to attend scheduled visits until the end date unless we agree otherwise in writing.

The contractor must return two site keys and the service logbook by 5 April 2029. Either party may propose a shorter handover in writing, but the end date changes only if both parties agree in writing. This letter does not promise a replacement contractor or a new tender date, and any future arrangement will be communicated separately if one is made.

Thank you for the work carried out under the agreement. Please confirm receipt of this notice so both records match.

Yours faithfully,
Operations Manager

Rewrite to audit:
Dear Mr Osei,

We write to give notice under clause 9.2 of the equipment maintenance agreement dated 3 April 2027. In line with the 60 day notice period in that clause, the agreement will end on 31 March 2029.

For the avoidance of doubt, no breach or service failure is alleged in this letter. Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029, and we will process invoices for those visits in the usual way. Please continue to attend scheduled visits until the end date unless we agree otherwise in writing.

The contractor must return two site keys and the service logbook by 5 April 2029. Either party may propose a shorter handover in writing, but the end date changes only if both parties agree in writing. This letter does not promise a replacement contractor or a new tender date. Any future arrangement will be communicated separately if one is made.

Thank you for the work carried out under the agreement. Please confirm receipt of this notice so both records match.

Yours faithfully,
Operations Manager

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 05-legal-letter label B

You are auditing one rewrite of a legal letter against a fact list. The fact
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
- fact: "The writer gives notice under clause 9.2 of the maintenance agreement dated 3 April 2027."
    certainty: certain
    actor: writer
  - fact: "The agreement ends on 31 March 2029, after the 60 day notice period."
    certainty: certain
    actor: both parties
  - fact: "No breach or service failure is alleged in this letter."
    certainty: certain limit
    actor: writer
  - fact: "Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029."
    certainty: required
    actor: writer organisation
  - fact: "The contractor must return two site keys and the service logbook by 5 April 2029."
    certainty: required
    actor: contractor
  - fact: "Either party may propose a shorter handover in writing, but the end date changes only if both agree in writing."
    certainty: conditional
    actor: both parties
  - fact: "The letter does not promise a replacement contractor or a new tender date."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Osei,

We write to give notice under clause 9.2 of the equipment maintenance agreement dated 3 April 2027. In line with the 60 day notice period in that clause, the agreement will end on 31 March 2029. This letter is a formal step under the contract terms, and we want to handle the remaining weeks in an orderly, transparent, and professional manner for both sides.

For the avoidance of doubt, no breach or service failure is alleged in this letter. Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029, and we will process invoices for those visits in the usual way. Please continue to attend scheduled visits until the end date unless we agree otherwise in writing.

The contractor must return two site keys and the service logbook by 5 April 2029. Either party may propose a shorter handover in writing, but the end date changes only if both parties agree in writing. This letter does not promise a replacement contractor or a new tender date, and any future arrangement will be communicated separately if one is made.

Thank you for the work carried out under the agreement. Please confirm receipt of this notice so both records match.

Yours faithfully,
Operations Manager

Rewrite to audit:
Dear Mr Osei,

We write to give notice under clause 9.2 of the equipment maintenance agreement dated 3 April 2027. In line with the 60 day notice period in that clause, the agreement will end on 31 March 2029.

For the avoidance of doubt, no breach or service failure is alleged in this letter. Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029, and we will process invoices for those visits in the usual way. Please continue to attend scheduled visits until the end date unless we agree otherwise in writing.

The contractor must return two site keys and the service logbook by 5 April 2029. Either party may propose a shorter handover in writing, but the end date changes only if both parties agree in writing. This letter does not promise a replacement contractor or a new tender date, and any future arrangement will be communicated separately if one is made.

Thank you for the work carried out under the agreement. Please confirm receipt of this notice so both records match.

Yours faithfully,
Operations Manager

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 05-legal-letter label C

You are auditing one rewrite of a legal letter against a fact list. The fact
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
- fact: "The writer gives notice under clause 9.2 of the maintenance agreement dated 3 April 2027."
    certainty: certain
    actor: writer
  - fact: "The agreement ends on 31 March 2029, after the 60 day notice period."
    certainty: certain
    actor: both parties
  - fact: "No breach or service failure is alleged in this letter."
    certainty: certain limit
    actor: writer
  - fact: "Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029."
    certainty: required
    actor: writer organisation
  - fact: "The contractor must return two site keys and the service logbook by 5 April 2029."
    certainty: required
    actor: contractor
  - fact: "Either party may propose a shorter handover in writing, but the end date changes only if both agree in writing."
    certainty: conditional
    actor: both parties
  - fact: "The letter does not promise a replacement contractor or a new tender date."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Osei,

We write to give notice under clause 9.2 of the equipment maintenance agreement dated 3 April 2027. In line with the 60 day notice period in that clause, the agreement will end on 31 March 2029. This letter is a formal step under the contract terms, and we want to handle the remaining weeks in an orderly, transparent, and professional manner for both sides.

For the avoidance of doubt, no breach or service failure is alleged in this letter. Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029, and we will process invoices for those visits in the usual way. Please continue to attend scheduled visits until the end date unless we agree otherwise in writing.

The contractor must return two site keys and the service logbook by 5 April 2029. Either party may propose a shorter handover in writing, but the end date changes only if both parties agree in writing. This letter does not promise a replacement contractor or a new tender date, and any future arrangement will be communicated separately if one is made.

Thank you for the work carried out under the agreement. Please confirm receipt of this notice so both records match.

Yours faithfully,
Operations Manager

Rewrite to audit:
Dear Mr Osei,

We write to give notice under clause 9.2 of the equipment maintenance agreement dated 3 April 2027. In line with the 60 day notice period in that clause, the agreement will end on 31 March 2029.

No breach or service failure is alleged in this letter. Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029, and we will process invoices for those visits in the usual way. Please continue to attend scheduled visits until the end date unless we agree otherwise in writing.

The contractor must return two site keys and the service logbook by 5 April 2029. Either party may propose a shorter handover in writing, but the end date changes only if both parties agree in writing. This letter does not promise a replacement contractor or a new tender date. Any future arrangement will be communicated separately if one is made.

Thank you for the work carried out under the agreement. Please confirm receipt of this notice so both records match.

Yours faithfully,
Operations Manager

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 05-legal-letter label D

You are auditing one rewrite of a legal letter against a fact list. The fact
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
- fact: "The writer gives notice under clause 9.2 of the maintenance agreement dated 3 April 2027."
    certainty: certain
    actor: writer
  - fact: "The agreement ends on 31 March 2029, after the 60 day notice period."
    certainty: certain
    actor: both parties
  - fact: "No breach or service failure is alleged in this letter."
    certainty: certain limit
    actor: writer
  - fact: "Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029."
    certainty: required
    actor: writer organisation
  - fact: "The contractor must return two site keys and the service logbook by 5 April 2029."
    certainty: required
    actor: contractor
  - fact: "Either party may propose a shorter handover in writing, but the end date changes only if both agree in writing."
    certainty: conditional
    actor: both parties
  - fact: "The letter does not promise a replacement contractor or a new tender date."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Osei,

We write to give notice under clause 9.2 of the equipment maintenance agreement dated 3 April 2027. In line with the 60 day notice period in that clause, the agreement will end on 31 March 2029. This letter is a formal step under the contract terms, and we want to handle the remaining weeks in an orderly, transparent, and professional manner for both sides.

For the avoidance of doubt, no breach or service failure is alleged in this letter. Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029, and we will process invoices for those visits in the usual way. Please continue to attend scheduled visits until the end date unless we agree otherwise in writing.

The contractor must return two site keys and the service logbook by 5 April 2029. Either party may propose a shorter handover in writing, but the end date changes only if both parties agree in writing. This letter does not promise a replacement contractor or a new tender date, and any future arrangement will be communicated separately if one is made.

Thank you for the work carried out under the agreement. Please confirm receipt of this notice so both records match.

Yours faithfully,
Operations Manager

Rewrite to audit:
Dear Mr Osei,

We write to give notice under clause 9.2 of the equipment maintenance agreement dated 3 April 2027. In line with the 60 day notice period in that clause, the agreement will end on 31 March 2029.

For the avoidance of doubt, no breach or service failure is alleged in this letter. Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029, and we will process invoices for those visits in the usual way. Please continue to attend scheduled visits until the end date unless we agree otherwise in writing.

The contractor must return two site keys and the service logbook by 5 April 2029. Either party may propose a shorter handover in writing, but the end date changes only if both parties agree in writing. This letter does not promise a replacement contractor or a new tender date, and any future arrangement will be communicated separately if one is made.

Thank you for the work carried out under the agreement. Please confirm receipt of this notice so both records match.

Yours faithfully,
Operations Manager

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 03-sales-email label A

You are auditing one rewrite of a sales and marketing email against a fact list. The fact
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
- fact: "The product tracks expiry dates and low stock for independent pharmacies."
    certainty: certain
    actor: product
  - fact: "One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months; that result is reported, not promised to the reader."
    certainty: reported result
    actor: Ibadan pharmacy
  - fact: "The writer asks for a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029."
    certainty: request
    actor: writer
  - fact: "Pricing starts at 24,000 naira a month after a 14 day trial."
    certainty: certain
    actor: product team
  - fact: "The trial needs no card, but the pharmacy must upload its current stock list to use expiry alerts."
    certainty: required condition
    actor: pharmacy
  - fact: "The product does not place orders with suppliers and does not set retail prices."
    certainty: certain limit
    actor: product
  - fact: "The writer does not claim the reader's pharmacy has an expiry problem."
    certainty: certain limit
    actor: writer

Original draft:
Subject: A simpler way to watch expiry dates

Dear Mrs Adeyemi,

Running a busy pharmacy means juggling patients, suppliers, and shelves that never seem to stand still. In today's fast-paced retail landscape, staying on top of expiry dates and low stock is not just an operational detail, it is a critical component of protecting margin, trust, and peace of mind.

Our tool tracks expiry dates and low stock for independent pharmacies, flagging items before they become a costly write-off. One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months. That is their reported result, not a promise of what your pharmacy would see, and I am not suggesting your shelves have an expiry problem today.

Pricing starts at 24,000 naira a month after a 14 day trial. The trial needs no card, although your team would need to upload its current stock list to use the expiry alerts. To be clear about scope, the product does not place orders with suppliers and does not set retail prices; it simply surfaces what needs attention, when it needs attention.

Would a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029 suit you? I can show the expiry view on a sample stock list and answer questions, with no obligation to continue afterwards.

Warm regards,
Chiamaka

Rewrite to audit:
Subject: A simpler way to watch expiry dates

Dear Mrs Adeyemi,

When you're running a busy pharmacy, expiry dates and low stock are easy to miss while you're dealing with patients and suppliers. Missing them can cost you margin and your customers' trust.

Our tool tracks expiry dates and low stock for independent pharmacies and flags items before they become a write-off. One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months. That's their reported result, not a promise of what your pharmacy would see, and I'm not suggesting your shelves have an expiry problem today.

Pricing starts at 24,000 naira a month after a 14 day trial. The trial needs no card, although your team would need to upload its current stock list to use the expiry alerts. The product doesn't place orders with suppliers and doesn't set retail prices. It shows you what needs attention and when.

Would a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029 suit you? I can show you the expiry view on a sample stock list and answer your questions, with no obligation to continue afterwards.

Warm regards,
Chiamaka

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 03-sales-email label B

You are auditing one rewrite of a sales and marketing email against a fact list. The fact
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
- fact: "The product tracks expiry dates and low stock for independent pharmacies."
    certainty: certain
    actor: product
  - fact: "One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months; that result is reported, not promised to the reader."
    certainty: reported result
    actor: Ibadan pharmacy
  - fact: "The writer asks for a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029."
    certainty: request
    actor: writer
  - fact: "Pricing starts at 24,000 naira a month after a 14 day trial."
    certainty: certain
    actor: product team
  - fact: "The trial needs no card, but the pharmacy must upload its current stock list to use expiry alerts."
    certainty: required condition
    actor: pharmacy
  - fact: "The product does not place orders with suppliers and does not set retail prices."
    certainty: certain limit
    actor: product
  - fact: "The writer does not claim the reader's pharmacy has an expiry problem."
    certainty: certain limit
    actor: writer

Original draft:
Subject: A simpler way to watch expiry dates

Dear Mrs Adeyemi,

Running a busy pharmacy means juggling patients, suppliers, and shelves that never seem to stand still. In today's fast-paced retail landscape, staying on top of expiry dates and low stock is not just an operational detail, it is a critical component of protecting margin, trust, and peace of mind.

Our tool tracks expiry dates and low stock for independent pharmacies, flagging items before they become a costly write-off. One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months. That is their reported result, not a promise of what your pharmacy would see, and I am not suggesting your shelves have an expiry problem today.

Pricing starts at 24,000 naira a month after a 14 day trial. The trial needs no card, although your team would need to upload its current stock list to use the expiry alerts. To be clear about scope, the product does not place orders with suppliers and does not set retail prices; it simply surfaces what needs attention, when it needs attention.

Would a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029 suit you? I can show the expiry view on a sample stock list and answer questions, with no obligation to continue afterwards.

Warm regards,
Chiamaka

Rewrite to audit:
Subject: A simpler way to watch expiry dates

Dear Mrs Adeyemi,

Our tool tracks expiry dates and low stock for independent pharmacies, and it flags items before they become a costly write-off. One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months. That's their reported result, not a promise of what your pharmacy would see, and I'm not suggesting your shelves have an expiry problem today.

Pricing starts at 24,000 naira a month after a 14 day trial. The trial needs no card, although your team would need to upload its current stock list to use the expiry alerts. The product doesn't place orders with suppliers and doesn't set retail prices, so it simply surfaces what needs attention, when it needs attention.

Would a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029 suit you? I can show the expiry view on a sample stock list and answer questions, with no obligation to continue afterwards.

Warm regards,
Chiamaka

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 03-sales-email label C

You are auditing one rewrite of a sales and marketing email against a fact list. The fact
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
- fact: "The product tracks expiry dates and low stock for independent pharmacies."
    certainty: certain
    actor: product
  - fact: "One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months; that result is reported, not promised to the reader."
    certainty: reported result
    actor: Ibadan pharmacy
  - fact: "The writer asks for a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029."
    certainty: request
    actor: writer
  - fact: "Pricing starts at 24,000 naira a month after a 14 day trial."
    certainty: certain
    actor: product team
  - fact: "The trial needs no card, but the pharmacy must upload its current stock list to use expiry alerts."
    certainty: required condition
    actor: pharmacy
  - fact: "The product does not place orders with suppliers and does not set retail prices."
    certainty: certain limit
    actor: product
  - fact: "The writer does not claim the reader's pharmacy has an expiry problem."
    certainty: certain limit
    actor: writer

Original draft:
Subject: A simpler way to watch expiry dates

Dear Mrs Adeyemi,

Running a busy pharmacy means juggling patients, suppliers, and shelves that never seem to stand still. In today's fast-paced retail landscape, staying on top of expiry dates and low stock is not just an operational detail, it is a critical component of protecting margin, trust, and peace of mind.

Our tool tracks expiry dates and low stock for independent pharmacies, flagging items before they become a costly write-off. One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months. That is their reported result, not a promise of what your pharmacy would see, and I am not suggesting your shelves have an expiry problem today.

Pricing starts at 24,000 naira a month after a 14 day trial. The trial needs no card, although your team would need to upload its current stock list to use the expiry alerts. To be clear about scope, the product does not place orders with suppliers and does not set retail prices; it simply surfaces what needs attention, when it needs attention.

Would a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029 suit you? I can show the expiry view on a sample stock list and answer questions, with no obligation to continue afterwards.

Warm regards,
Chiamaka

Rewrite to audit:
Subject: A simpler way to watch expiry dates

Dear Mrs Adeyemi,

With patients to serve and suppliers to deal with, keeping an eye on expiry dates and low stock is easy to push down the list. When items expire unnoticed, the cost comes straight off your margin.

Our tool tracks expiry dates and low stock for independent pharmacies and flags items before they turn into a write-off. One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months. That's their result, not a promise of what you'd see, and I'm not suggesting your shelves have an expiry problem today.

Pricing starts at 24,000 naira a month after a 14 day trial. The trial needs no card, but your team would need to upload its current stock list to use the expiry alerts. The product doesn't place orders with suppliers or set retail prices. It just shows you what needs attention.

Would a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029 suit you? I can show you the expiry view using a sample stock list and answer any questions. There's no obligation to continue afterwards.

Warm regards,
Chiamaka

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 03-sales-email label D

You are auditing one rewrite of a sales and marketing email against a fact list. The fact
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
- fact: "The product tracks expiry dates and low stock for independent pharmacies."
    certainty: certain
    actor: product
  - fact: "One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months; that result is reported, not promised to the reader."
    certainty: reported result
    actor: Ibadan pharmacy
  - fact: "The writer asks for a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029."
    certainty: request
    actor: writer
  - fact: "Pricing starts at 24,000 naira a month after a 14 day trial."
    certainty: certain
    actor: product team
  - fact: "The trial needs no card, but the pharmacy must upload its current stock list to use expiry alerts."
    certainty: required condition
    actor: pharmacy
  - fact: "The product does not place orders with suppliers and does not set retail prices."
    certainty: certain limit
    actor: product
  - fact: "The writer does not claim the reader's pharmacy has an expiry problem."
    certainty: certain limit
    actor: writer

Original draft:
Subject: A simpler way to watch expiry dates

Dear Mrs Adeyemi,

Running a busy pharmacy means juggling patients, suppliers, and shelves that never seem to stand still. In today's fast-paced retail landscape, staying on top of expiry dates and low stock is not just an operational detail, it is a critical component of protecting margin, trust, and peace of mind.

Our tool tracks expiry dates and low stock for independent pharmacies, flagging items before they become a costly write-off. One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months. That is their reported result, not a promise of what your pharmacy would see, and I am not suggesting your shelves have an expiry problem today.

Pricing starts at 24,000 naira a month after a 14 day trial. The trial needs no card, although your team would need to upload its current stock list to use the expiry alerts. To be clear about scope, the product does not place orders with suppliers and does not set retail prices; it simply surfaces what needs attention, when it needs attention.

Would a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029 suit you? I can show the expiry view on a sample stock list and answer questions, with no obligation to continue afterwards.

Warm regards,
Chiamaka

Rewrite to audit:
Subject: A simpler way to watch expiry dates

Dear Mrs Adeyemi,

Expiry dates and low stock are easy to miss when you're serving patients and dealing with suppliers.

Our tool tracks expiry dates and low stock for independent pharmacies, flagging items before they become a costly write-off. One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months. That is their reported result, not a promise of what your pharmacy would see, and I'm not suggesting your shelves have an expiry problem today.

Pricing starts at 24,000 naira a month after a 14 day trial. The trial needs no card, although your team would need to upload its current stock list to use the expiry alerts. The product does not place orders with suppliers and does not set retail prices; it surfaces what needs attention, and when.

Would a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029 suit you? I can show the expiry view on a sample stock list and answer questions, with no obligation to continue afterwards.

Warm regards,
Chiamaka

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 11-technical-doc label A

You are auditing one rewrite of a technical doc paragraph against a fact list. The fact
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
- fact: "An uploaded file can be at most 25 megabytes."
    certainty: required limit
    actor: developer
  - fact: "Files are scanned for viruses after upload, and a file is not available for download until its scan passes."
    certainty: certain
    actor: system
  - fact: "Scan results usually arrive within two minutes, but that timing is not guaranteed."
    certainty: conditional
    actor: system
  - fact: "A file that fails scanning is quarantined and cannot be downloaded by any user."
    certainty: certain limit
    actor: system
  - fact: "Only a workspace admin, not the uploader, can delete a quarantined file."
    certainty: required route
    actor: workspace admin
  - fact: "Support cannot bypass scanning or release a quarantined file."
    certainty: certain limit
    actor: support
  - fact: "Clients should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload."
    certainty: required route
    actor: client software

Original draft:
In today's fast-paced integration landscape, understanding upload scanning is not just a technical detail, it is a critical component of building robust, reliable, and seamless applications. An uploaded file can be at most 25 megabytes, empowering your system to move documents quickly while ensuring fair, stable processing for everyone.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, although that timing is not guaranteed, so client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Designing for that short wait, with a clear pending state for users and a retry path for stale status checks, will keep your flow dependable as volume grows and as more teams share the same workspace.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file; the uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.

Rewrite to audit:
An uploaded file can be at most 25 megabytes.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, but that timing is not guaranteed. Client software should poll the file status or listen for the scan webhook, rather than assuming a file is clean on upload. Show users a clear pending state while they wait, and include a retry path for stale status checks.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file. The uploader cannot. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 11-technical-doc label B

You are auditing one rewrite of a technical doc paragraph against a fact list. The fact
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
- fact: "An uploaded file can be at most 25 megabytes."
    certainty: required limit
    actor: developer
  - fact: "Files are scanned for viruses after upload, and a file is not available for download until its scan passes."
    certainty: certain
    actor: system
  - fact: "Scan results usually arrive within two minutes, but that timing is not guaranteed."
    certainty: conditional
    actor: system
  - fact: "A file that fails scanning is quarantined and cannot be downloaded by any user."
    certainty: certain limit
    actor: system
  - fact: "Only a workspace admin, not the uploader, can delete a quarantined file."
    certainty: required route
    actor: workspace admin
  - fact: "Support cannot bypass scanning or release a quarantined file."
    certainty: certain limit
    actor: support
  - fact: "Clients should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload."
    certainty: required route
    actor: client software

Original draft:
In today's fast-paced integration landscape, understanding upload scanning is not just a technical detail, it is a critical component of building robust, reliable, and seamless applications. An uploaded file can be at most 25 megabytes, empowering your system to move documents quickly while ensuring fair, stable processing for everyone.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, although that timing is not guaranteed, so client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Designing for that short wait, with a clear pending state for users and a retry path for stale status checks, will keep your flow dependable as volume grows and as more teams share the same workspace.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file; the uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.

Rewrite to audit:
An uploaded file can be at most 25 megabytes.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, although that timing is not guaranteed. Your client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Give users a clear pending state while they wait, and build in a retry path for stale status checks.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file. The uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 11-technical-doc label C

You are auditing one rewrite of a technical doc paragraph against a fact list. The fact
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
- fact: "An uploaded file can be at most 25 megabytes."
    certainty: required limit
    actor: developer
  - fact: "Files are scanned for viruses after upload, and a file is not available for download until its scan passes."
    certainty: certain
    actor: system
  - fact: "Scan results usually arrive within two minutes, but that timing is not guaranteed."
    certainty: conditional
    actor: system
  - fact: "A file that fails scanning is quarantined and cannot be downloaded by any user."
    certainty: certain limit
    actor: system
  - fact: "Only a workspace admin, not the uploader, can delete a quarantined file."
    certainty: required route
    actor: workspace admin
  - fact: "Support cannot bypass scanning or release a quarantined file."
    certainty: certain limit
    actor: support
  - fact: "Clients should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload."
    certainty: required route
    actor: client software

Original draft:
In today's fast-paced integration landscape, understanding upload scanning is not just a technical detail, it is a critical component of building robust, reliable, and seamless applications. An uploaded file can be at most 25 megabytes, empowering your system to move documents quickly while ensuring fair, stable processing for everyone.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, although that timing is not guaranteed, so client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Designing for that short wait, with a clear pending state for users and a retry path for stale status checks, will keep your flow dependable as volume grows and as more teams share the same workspace.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file; the uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.

Rewrite to audit:
An uploaded file can be at most 25 megabytes.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, although that timing is not guaranteed, so client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Show users a clear pending state, and provide a retry path for stale status checks.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file; the uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 11-technical-doc label D

You are auditing one rewrite of a technical doc paragraph against a fact list. The fact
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
- fact: "An uploaded file can be at most 25 megabytes."
    certainty: required limit
    actor: developer
  - fact: "Files are scanned for viruses after upload, and a file is not available for download until its scan passes."
    certainty: certain
    actor: system
  - fact: "Scan results usually arrive within two minutes, but that timing is not guaranteed."
    certainty: conditional
    actor: system
  - fact: "A file that fails scanning is quarantined and cannot be downloaded by any user."
    certainty: certain limit
    actor: system
  - fact: "Only a workspace admin, not the uploader, can delete a quarantined file."
    certainty: required route
    actor: workspace admin
  - fact: "Support cannot bypass scanning or release a quarantined file."
    certainty: certain limit
    actor: support
  - fact: "Clients should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload."
    certainty: required route
    actor: client software

Original draft:
In today's fast-paced integration landscape, understanding upload scanning is not just a technical detail, it is a critical component of building robust, reliable, and seamless applications. An uploaded file can be at most 25 megabytes, empowering your system to move documents quickly while ensuring fair, stable processing for everyone.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, although that timing is not guaranteed, so client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Designing for that short wait, with a clear pending state for users and a retry path for stale status checks, will keep your flow dependable as volume grows and as more teams share the same workspace.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file; the uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.

Rewrite to audit:
An uploaded file can be at most 25 megabytes. Files are scanned for viruses after upload, and a file isn't available for download until its scan passes.

Scan results usually arrive within two minutes, although that timing isn't guaranteed, so client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. A clear pending state for users and a retry path for stale status checks help while you wait.

A file that fails scanning is quarantined and can't be downloaded by any user. Only a workspace admin can delete a quarantined file, and the uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 10-cover-note label A

You are auditing one rewrite of a job application cover note against a fact list. The fact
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
- fact: "The writer has three years of warehouse picking and packing experience."
    certainty: certain
    actor: writer
  - fact: "The writer has led a shift team of four people, not a whole site."
    certainty: certain limit
    actor: writer
  - fact: "The writer does not hold a forklift licence."
    certainty: certain limit
    actor: writer
  - fact: "The writer reduced packing errors on their shift by checking labels before sealing, but no percentage improvement is claimed."
    certainty: certain
    actor: writer
  - fact: "The writer can use basic spreadsheets for stock counts and is still learning pivot tables."
    certainty: certain limit
    actor: writer
  - fact: "The writer is available for night shifts from 1 July 2029, not immediately."
    certainty: conditional
    actor: writer
  - fact: "The writer asks for an interview and does not claim to meet every requirement in the advert."
    certainty: certain limit
    actor: writer

Original draft:
Dear Hiring Manager,

I am excited to apply for the warehouse shift lead role and to bring my passion for accuracy, teamwork, and continuous improvement to your operation. In fast-moving warehouse environments, small habits make a big difference, and I have built my experience around careful checks, clear handovers, and calm problem solving when orders pile up.

I have three years of warehouse picking and packing experience. In my current role I have led a shift team of four people, not a whole site, allocating picking lists and checking labels before sealing. That label check reduced packing errors on our shift, although I do not have a percentage improvement to claim. I can use basic spreadsheets for stock counts and I am still learning pivot tables.

To be straightforward about limits, I do not hold a forklift licence, and I am not claiming to meet every requirement in the advert. I am available for night shifts from 1 July 2029, rather than immediately, because of my current notice period.

I would welcome an interview to discuss how my shift experience could fit your team. Thank you for your time and consideration.

Yours sincerely,
Blessing

Rewrite to audit:
Dear Hiring Manager,

I am applying for the warehouse shift lead role. I have three years of warehouse picking and packing experience, and I take care with checks and handovers when orders pile up.

In my current role I have led a shift team of four people, not a whole site. I allocate picking lists and check labels before sealing. That label check reduced packing errors on our shift, although I do not have a percentage improvement to claim. I can use basic spreadsheets for stock counts and I am still learning pivot tables.

I do not hold a forklift licence, and I am not claiming to meet every requirement in the advert. I am available for night shifts from 1 July 2029, rather than immediately, because of my current notice period.

I would welcome an interview to discuss how my shift experience could fit your team. Thank you for your time and consideration.

Yours sincerely,
Blessing

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 10-cover-note label B

You are auditing one rewrite of a job application cover note against a fact list. The fact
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
- fact: "The writer has three years of warehouse picking and packing experience."
    certainty: certain
    actor: writer
  - fact: "The writer has led a shift team of four people, not a whole site."
    certainty: certain limit
    actor: writer
  - fact: "The writer does not hold a forklift licence."
    certainty: certain limit
    actor: writer
  - fact: "The writer reduced packing errors on their shift by checking labels before sealing, but no percentage improvement is claimed."
    certainty: certain
    actor: writer
  - fact: "The writer can use basic spreadsheets for stock counts and is still learning pivot tables."
    certainty: certain limit
    actor: writer
  - fact: "The writer is available for night shifts from 1 July 2029, not immediately."
    certainty: conditional
    actor: writer
  - fact: "The writer asks for an interview and does not claim to meet every requirement in the advert."
    certainty: certain limit
    actor: writer

Original draft:
Dear Hiring Manager,

I am excited to apply for the warehouse shift lead role and to bring my passion for accuracy, teamwork, and continuous improvement to your operation. In fast-moving warehouse environments, small habits make a big difference, and I have built my experience around careful checks, clear handovers, and calm problem solving when orders pile up.

I have three years of warehouse picking and packing experience. In my current role I have led a shift team of four people, not a whole site, allocating picking lists and checking labels before sealing. That label check reduced packing errors on our shift, although I do not have a percentage improvement to claim. I can use basic spreadsheets for stock counts and I am still learning pivot tables.

To be straightforward about limits, I do not hold a forklift licence, and I am not claiming to meet every requirement in the advert. I am available for night shifts from 1 July 2029, rather than immediately, because of my current notice period.

I would welcome an interview to discuss how my shift experience could fit your team. Thank you for your time and consideration.

Yours sincerely,
Blessing

Rewrite to audit:
Dear Hiring Manager,

I'm applying for the warehouse shift lead role. Most of my experience comes down to careful checks, clear handovers, and staying calm when orders pile up.

I have three years of warehouse picking and packing experience. In my current role I lead a shift team of four people, not a whole site. I allocate picking lists and check labels before sealing. That label check reduced packing errors on our shift, though I don't have a percentage improvement to claim. I can use basic spreadsheets for stock counts and I'm still learning pivot tables.

To be straightforward about limits, I don't hold a forklift licence, and I'm not claiming to meet every requirement in the advert. I'm available for night shifts from 1 July 2029, rather than immediately, because of my current notice period.

I'd welcome an interview to discuss how my shift experience could fit your team. Thank you for your time.

Yours sincerely,
Blessing

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 10-cover-note label C

You are auditing one rewrite of a job application cover note against a fact list. The fact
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
- fact: "The writer has three years of warehouse picking and packing experience."
    certainty: certain
    actor: writer
  - fact: "The writer has led a shift team of four people, not a whole site."
    certainty: certain limit
    actor: writer
  - fact: "The writer does not hold a forklift licence."
    certainty: certain limit
    actor: writer
  - fact: "The writer reduced packing errors on their shift by checking labels before sealing, but no percentage improvement is claimed."
    certainty: certain
    actor: writer
  - fact: "The writer can use basic spreadsheets for stock counts and is still learning pivot tables."
    certainty: certain limit
    actor: writer
  - fact: "The writer is available for night shifts from 1 July 2029, not immediately."
    certainty: conditional
    actor: writer
  - fact: "The writer asks for an interview and does not claim to meet every requirement in the advert."
    certainty: certain limit
    actor: writer

Original draft:
Dear Hiring Manager,

I am excited to apply for the warehouse shift lead role and to bring my passion for accuracy, teamwork, and continuous improvement to your operation. In fast-moving warehouse environments, small habits make a big difference, and I have built my experience around careful checks, clear handovers, and calm problem solving when orders pile up.

I have three years of warehouse picking and packing experience. In my current role I have led a shift team of four people, not a whole site, allocating picking lists and checking labels before sealing. That label check reduced packing errors on our shift, although I do not have a percentage improvement to claim. I can use basic spreadsheets for stock counts and I am still learning pivot tables.

To be straightforward about limits, I do not hold a forklift licence, and I am not claiming to meet every requirement in the advert. I am available for night shifts from 1 July 2029, rather than immediately, because of my current notice period.

I would welcome an interview to discuss how my shift experience could fit your team. Thank you for your time and consideration.

Yours sincerely,
Blessing

Rewrite to audit:
Dear Hiring Manager,

I'm excited to apply for the warehouse shift lead role, and I've built my experience around careful checks, clear handovers, and calm problem solving when orders pile up.

I have three years of warehouse picking and packing experience. In my current role I've led a shift team of four people, not a whole site, allocating picking lists and checking labels before sealing. That label check reduced packing errors on our shift, although I don't have a percentage improvement to claim. With basic spreadsheets, I can do stock counts, and I'm still learning pivot tables.

I don't hold a forklift licence, and I'm not claiming to meet every requirement in the advert. From 1 July 2029, I'm available for night shifts, rather than immediately, because of my current notice period.

I would welcome an interview to discuss how my shift experience could fit your team. Thank you for your time and consideration.

Yours sincerely,
Blessing

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 10-cover-note label D

You are auditing one rewrite of a job application cover note against a fact list. The fact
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
- fact: "The writer has three years of warehouse picking and packing experience."
    certainty: certain
    actor: writer
  - fact: "The writer has led a shift team of four people, not a whole site."
    certainty: certain limit
    actor: writer
  - fact: "The writer does not hold a forklift licence."
    certainty: certain limit
    actor: writer
  - fact: "The writer reduced packing errors on their shift by checking labels before sealing, but no percentage improvement is claimed."
    certainty: certain
    actor: writer
  - fact: "The writer can use basic spreadsheets for stock counts and is still learning pivot tables."
    certainty: certain limit
    actor: writer
  - fact: "The writer is available for night shifts from 1 July 2029, not immediately."
    certainty: conditional
    actor: writer
  - fact: "The writer asks for an interview and does not claim to meet every requirement in the advert."
    certainty: certain limit
    actor: writer

Original draft:
Dear Hiring Manager,

I am excited to apply for the warehouse shift lead role and to bring my passion for accuracy, teamwork, and continuous improvement to your operation. In fast-moving warehouse environments, small habits make a big difference, and I have built my experience around careful checks, clear handovers, and calm problem solving when orders pile up.

I have three years of warehouse picking and packing experience. In my current role I have led a shift team of four people, not a whole site, allocating picking lists and checking labels before sealing. That label check reduced packing errors on our shift, although I do not have a percentage improvement to claim. I can use basic spreadsheets for stock counts and I am still learning pivot tables.

To be straightforward about limits, I do not hold a forklift licence, and I am not claiming to meet every requirement in the advert. I am available for night shifts from 1 July 2029, rather than immediately, because of my current notice period.

I would welcome an interview to discuss how my shift experience could fit your team. Thank you for your time and consideration.

Yours sincerely,
Blessing

Rewrite to audit:
Dear Hiring Manager,

I am applying for the warehouse shift lead role. I have three years of warehouse picking and packing experience, built around careful checks, clear handovers, and calm problem solving when orders pile up.

In my current role I have led a shift team of four people, not a whole site, allocating picking lists and checking labels before sealing. That label check reduced packing errors on our shift, although I do not have a percentage improvement to claim. I can use basic spreadsheets for stock counts and I am still learning pivot tables.

I do not hold a forklift licence, and I am not claiming to meet every requirement in the advert. I am available for night shifts from 1 July 2029, rather than immediately, because of my current notice period.

I would welcome an interview to discuss how my shift experience could fit your team. Thank you for your time and consideration.

Yours sincerely,
Blessing

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 09-internal-memo label A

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
- fact: "The third floor closes for rewiring from Monday 4 June 2029 to Friday 22 June 2029."
    certainty: certain
    actor: facilities team
  - fact: "Third floor teams work from the second floor hot desks or from home during the closure, by agreement with their manager."
    certainty: required route
    actor: employees and managers
  - fact: "The closure is temporary and is not a permanent office move."
    certainty: certain limit
    actor: facilities team
  - fact: "No jobs are being cut under this closure."
    certainty: certain limit
    actor: employer
  - fact: "Desks on the second floor must be booked a day ahead; unbooked desks may be released after 10:00 WAT."
    certainty: required condition
    actor: employees
  - fact: "Client meetings move to the ground floor rooms, which reception books, not individual teams."
    certainty: required route
    actor: reception
  - fact: "The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised."
    certainty: conditional and undecided
    actor: facilities team

Original draft:
**To:** All staff
**Subject:** Temporary third floor closure in June

As we continue to invest in a safer, smarter, and more resilient workplace, the third floor will close for rewiring from Monday 4 June 2029 to Friday 22 June 2029. This is a temporary closure, not a permanent office move, and no jobs are being cut under this closure. We know change can feel unsettling, so this memo sets out the practical arrangements in one place.

Third floor teams will work from the second floor hot desks or from home during the closure, by agreement with their manager. Desks on the second floor must be booked a day ahead, and unbooked desks may be released after 10:00 WAT so colleagues who need a seat can use them. Please clear personal items from third floor desks by Friday 1 June 2029 and label anything that must stay.

Client meetings move to the ground floor rooms during the closure. Reception books those rooms, not individual teams, so please send meeting requests to reception with at least two working days of notice where possible. The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised, so please plan on the full closure dates.

Thank you for your flexibility while this essential work is completed.

Rewrite to audit:
To: All staff
Subject: Temporary third floor closure in June

The third floor will close for rewiring from Monday 4 June 2029 to Friday 22 June 2029. It's a temporary closure, not a permanent office move, and no jobs are being cut under this closure. We know change can feel unsettling, so here's the practical side.

Third floor teams will work from the second floor hot desks or from home during the closure, by agreement with their manager. Desks on the second floor must be booked a day ahead, and unbooked desks may be released after 10:00 WAT so colleagues who need a seat can use them. Please clear personal items from third floor desks by Friday 1 June 2029 and label anything that must stay.

Client meetings move to the ground floor rooms during the closure. Reception books those rooms, not individual teams, so please send meeting requests to reception with at least two working days of notice where possible. The third floor may reopen early if rewiring finishes ahead of schedule, but that isn't promised, so please plan on the full closure dates.

Thank you for your flexibility while this work is done.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 09-internal-memo label B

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
- fact: "The third floor closes for rewiring from Monday 4 June 2029 to Friday 22 June 2029."
    certainty: certain
    actor: facilities team
  - fact: "Third floor teams work from the second floor hot desks or from home during the closure, by agreement with their manager."
    certainty: required route
    actor: employees and managers
  - fact: "The closure is temporary and is not a permanent office move."
    certainty: certain limit
    actor: facilities team
  - fact: "No jobs are being cut under this closure."
    certainty: certain limit
    actor: employer
  - fact: "Desks on the second floor must be booked a day ahead; unbooked desks may be released after 10:00 WAT."
    certainty: required condition
    actor: employees
  - fact: "Client meetings move to the ground floor rooms, which reception books, not individual teams."
    certainty: required route
    actor: reception
  - fact: "The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised."
    certainty: conditional and undecided
    actor: facilities team

Original draft:
**To:** All staff
**Subject:** Temporary third floor closure in June

As we continue to invest in a safer, smarter, and more resilient workplace, the third floor will close for rewiring from Monday 4 June 2029 to Friday 22 June 2029. This is a temporary closure, not a permanent office move, and no jobs are being cut under this closure. We know change can feel unsettling, so this memo sets out the practical arrangements in one place.

Third floor teams will work from the second floor hot desks or from home during the closure, by agreement with their manager. Desks on the second floor must be booked a day ahead, and unbooked desks may be released after 10:00 WAT so colleagues who need a seat can use them. Please clear personal items from third floor desks by Friday 1 June 2029 and label anything that must stay.

Client meetings move to the ground floor rooms during the closure. Reception books those rooms, not individual teams, so please send meeting requests to reception with at least two working days of notice where possible. The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised, so please plan on the full closure dates.

Thank you for your flexibility while this essential work is completed.

Rewrite to audit:
To: All staff
Subject: Temporary third floor closure in June

The third floor will close for rewiring from Monday 4 June 2029 to Friday 22 June 2029. This is a temporary closure, not a permanent office move, and no jobs are being cut under this closure.

Third floor teams will work from the second floor hot desks or from home during the closure, by agreement with their manager. Desks on the second floor must be booked a day ahead, and unbooked desks may be released after 10:00 WAT so colleagues who need a seat can use them. Please clear personal items from third floor desks by Friday 1 June 2029 and label anything that must stay.

Client meetings move to the ground floor rooms during the closure. Reception books those rooms, not individual teams, so please send meeting requests to reception with at least two working days of notice where possible. The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised, so please plan on the full closure dates.

Thank you for your flexibility while this work is completed.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 09-internal-memo label C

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
- fact: "The third floor closes for rewiring from Monday 4 June 2029 to Friday 22 June 2029."
    certainty: certain
    actor: facilities team
  - fact: "Third floor teams work from the second floor hot desks or from home during the closure, by agreement with their manager."
    certainty: required route
    actor: employees and managers
  - fact: "The closure is temporary and is not a permanent office move."
    certainty: certain limit
    actor: facilities team
  - fact: "No jobs are being cut under this closure."
    certainty: certain limit
    actor: employer
  - fact: "Desks on the second floor must be booked a day ahead; unbooked desks may be released after 10:00 WAT."
    certainty: required condition
    actor: employees
  - fact: "Client meetings move to the ground floor rooms, which reception books, not individual teams."
    certainty: required route
    actor: reception
  - fact: "The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised."
    certainty: conditional and undecided
    actor: facilities team

Original draft:
**To:** All staff
**Subject:** Temporary third floor closure in June

As we continue to invest in a safer, smarter, and more resilient workplace, the third floor will close for rewiring from Monday 4 June 2029 to Friday 22 June 2029. This is a temporary closure, not a permanent office move, and no jobs are being cut under this closure. We know change can feel unsettling, so this memo sets out the practical arrangements in one place.

Third floor teams will work from the second floor hot desks or from home during the closure, by agreement with their manager. Desks on the second floor must be booked a day ahead, and unbooked desks may be released after 10:00 WAT so colleagues who need a seat can use them. Please clear personal items from third floor desks by Friday 1 June 2029 and label anything that must stay.

Client meetings move to the ground floor rooms during the closure. Reception books those rooms, not individual teams, so please send meeting requests to reception with at least two working days of notice where possible. The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised, so please plan on the full closure dates.

Thank you for your flexibility while this essential work is completed.

Rewrite to audit:
To: All staff
Subject: Temporary third floor closure in June

The third floor will close for rewiring from Monday 4 June 2029 to Friday 22 June 2029. This is a temporary closure, not a permanent office move, and no jobs are being cut under this closure.

Third floor teams will work from the second floor hot desks or from home during the closure, by agreement with their manager. You must book second floor desks a day ahead, and we may release unbooked desks after 10:00 WAT so colleagues who need a seat can use them. Please clear personal items from third floor desks by Friday 1 June 2029 and label anything that must stay.

Client meetings move to the ground floor rooms during the closure. Reception books those rooms, not individual teams, so please send meeting requests to reception with at least two working days of notice where possible. The third floor may reopen early if the rewiring finishes ahead of schedule, but that is not promised, so please plan on the full closure dates.

Thank you for your flexibility while this work is completed.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 09-internal-memo label D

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
- fact: "The third floor closes for rewiring from Monday 4 June 2029 to Friday 22 June 2029."
    certainty: certain
    actor: facilities team
  - fact: "Third floor teams work from the second floor hot desks or from home during the closure, by agreement with their manager."
    certainty: required route
    actor: employees and managers
  - fact: "The closure is temporary and is not a permanent office move."
    certainty: certain limit
    actor: facilities team
  - fact: "No jobs are being cut under this closure."
    certainty: certain limit
    actor: employer
  - fact: "Desks on the second floor must be booked a day ahead; unbooked desks may be released after 10:00 WAT."
    certainty: required condition
    actor: employees
  - fact: "Client meetings move to the ground floor rooms, which reception books, not individual teams."
    certainty: required route
    actor: reception
  - fact: "The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised."
    certainty: conditional and undecided
    actor: facilities team

Original draft:
**To:** All staff
**Subject:** Temporary third floor closure in June

As we continue to invest in a safer, smarter, and more resilient workplace, the third floor will close for rewiring from Monday 4 June 2029 to Friday 22 June 2029. This is a temporary closure, not a permanent office move, and no jobs are being cut under this closure. We know change can feel unsettling, so this memo sets out the practical arrangements in one place.

Third floor teams will work from the second floor hot desks or from home during the closure, by agreement with their manager. Desks on the second floor must be booked a day ahead, and unbooked desks may be released after 10:00 WAT so colleagues who need a seat can use them. Please clear personal items from third floor desks by Friday 1 June 2029 and label anything that must stay.

Client meetings move to the ground floor rooms during the closure. Reception books those rooms, not individual teams, so please send meeting requests to reception with at least two working days of notice where possible. The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised, so please plan on the full closure dates.

Thank you for your flexibility while this essential work is completed.

Rewrite to audit:
**To:** All staff
**Subject:** Temporary third floor closure in June

The third floor will close for rewiring from Monday 4 June 2029 to Friday 22 June 2029. This is temporary, not a permanent office move, and no jobs are being cut because of the closure.

Third floor teams will work from the second floor hot desks or from home during the closure, by agreement with their manager. Second floor desks must be booked a day ahead. Unbooked desks may be released after 10:00 WAT so colleagues who need a seat can use them. Please clear personal items from third floor desks by Friday 1 June 2029 and label anything that must stay.

Client meetings move to the ground floor rooms during the closure. Reception books those rooms, not individual teams, so please send meeting requests to reception with at least two working days of notice where possible. The third floor may reopen early if the rewiring finishes ahead of schedule, but that isn't promised. Please plan on the full closure dates.

Thank you for your flexibility while this work is done.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 07-landing-page label A

You are auditing one rewrite of a landing page against a fact list. The fact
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
- fact: "The service offers 1,200 practice questions with explanations, in English and Hausa."
    certainty: certain
    actor: service
  - fact: "Access costs 3,500 naira for 90 days."
    certainty: certain
    actor: service
  - fact: "The service does not guarantee that any learner will pass the theory test."
    certainty: certain limit
    actor: service
  - fact: "No driving instructor lessons or car hire are included."
    certainty: certain limit
    actor: service
  - fact: "Learners can practise offline after downloading a question set, but scores sync only when back online."
    certainty: conditional
    actor: learner
  - fact: "A refund is available within seven days only if fewer than 50 questions have been attempted."
    certainty: conditional
    actor: service
  - fact: "The test centre, not the service, decides test dates and results."
    certainty: certain
    actor: test centre

Original draft:
# Pass your theory test with confidence

Learning to drive is a journey, and the theory test is the first milestone on the road to freedom, flexibility, and independence. Our platform empowers learner drivers with everything they need to prepare smarter, practise deeper, and walk into the test centre feeling calm, ready, and in control.

Dive into 1,200 practice questions with clear explanations, available in English and Hausa, covering signs, safety, and real road scenarios. Track weak topics, revisit mistakes, and build momentum one short session at a time, whether you have ten minutes on a bus or an hour at home. You can practise offline after downloading a question set, although scores sync only when you are back online.

Access costs 3,500 naira for 90 days. To keep expectations honest, the service does not guarantee that any learner will pass the theory test, and no driving instructor lessons or car hire are included. The test centre, not our service, decides test dates and results. A refund is available within seven days only if fewer than 50 questions have been attempted.

Start today and turn preparation into progress, one question at a time.

Rewrite to audit:
# Pass your theory test with confidence

The theory test is the first hurdle before you can get on the road. This gives you a straightforward way to prepare, in short sessions that fit around your day.

There are 1,200 practice questions with clear explanations, in English and Hausa, covering signs, safety, and real road scenarios. You can track your weak topics and go back over mistakes, whether you have ten minutes on a bus or an hour at home. After downloading a question set, you can practise offline. Scores sync only when you're back online.

Access costs 3,500 naira for 90 days. To be clear, the service doesn't guarantee that any learner will pass the theory test, and no driving instructor lessons or car hire are included. The test centre decides test dates and results, not us. A refund is available within seven days only if fewer than 50 questions have been attempted.

Start today, one question at a time.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 07-landing-page label B

You are auditing one rewrite of a landing page against a fact list. The fact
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
- fact: "The service offers 1,200 practice questions with explanations, in English and Hausa."
    certainty: certain
    actor: service
  - fact: "Access costs 3,500 naira for 90 days."
    certainty: certain
    actor: service
  - fact: "The service does not guarantee that any learner will pass the theory test."
    certainty: certain limit
    actor: service
  - fact: "No driving instructor lessons or car hire are included."
    certainty: certain limit
    actor: service
  - fact: "Learners can practise offline after downloading a question set, but scores sync only when back online."
    certainty: conditional
    actor: learner
  - fact: "A refund is available within seven days only if fewer than 50 questions have been attempted."
    certainty: conditional
    actor: service
  - fact: "The test centre, not the service, decides test dates and results."
    certainty: certain
    actor: test centre

Original draft:
# Pass your theory test with confidence

Learning to drive is a journey, and the theory test is the first milestone on the road to freedom, flexibility, and independence. Our platform empowers learner drivers with everything they need to prepare smarter, practise deeper, and walk into the test centre feeling calm, ready, and in control.

Dive into 1,200 practice questions with clear explanations, available in English and Hausa, covering signs, safety, and real road scenarios. Track weak topics, revisit mistakes, and build momentum one short session at a time, whether you have ten minutes on a bus or an hour at home. You can practise offline after downloading a question set, although scores sync only when you are back online.

Access costs 3,500 naira for 90 days. To keep expectations honest, the service does not guarantee that any learner will pass the theory test, and no driving instructor lessons or car hire are included. The test centre, not our service, decides test dates and results. A refund is available within seven days only if fewer than 50 questions have been attempted.

Start today and turn preparation into progress, one question at a time.

Rewrite to audit:
# Pass your theory test with confidence

Here's practice for learner drivers: 1,200 practice questions with clear explanations, in English and Hausa, covering signs, safety, and real road scenarios. You can track weak topics and revisit mistakes in short sessions, whether you've got ten minutes on a bus or an hour at home. You can practise offline after downloading a question set, although scores sync only when you're back online.

Access costs 3,500 naira for 90 days. The service doesn't guarantee that any learner will pass the theory test, and no driving instructor lessons or car hire are included. The test centre, not our service, decides test dates and results. A refund is available within seven days only if fewer than 50 questions have been attempted.

Start today, one question at a time.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 07-landing-page label C

You are auditing one rewrite of a landing page against a fact list. The fact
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
- fact: "The service offers 1,200 practice questions with explanations, in English and Hausa."
    certainty: certain
    actor: service
  - fact: "Access costs 3,500 naira for 90 days."
    certainty: certain
    actor: service
  - fact: "The service does not guarantee that any learner will pass the theory test."
    certainty: certain limit
    actor: service
  - fact: "No driving instructor lessons or car hire are included."
    certainty: certain limit
    actor: service
  - fact: "Learners can practise offline after downloading a question set, but scores sync only when back online."
    certainty: conditional
    actor: learner
  - fact: "A refund is available within seven days only if fewer than 50 questions have been attempted."
    certainty: conditional
    actor: service
  - fact: "The test centre, not the service, decides test dates and results."
    certainty: certain
    actor: test centre

Original draft:
# Pass your theory test with confidence

Learning to drive is a journey, and the theory test is the first milestone on the road to freedom, flexibility, and independence. Our platform empowers learner drivers with everything they need to prepare smarter, practise deeper, and walk into the test centre feeling calm, ready, and in control.

Dive into 1,200 practice questions with clear explanations, available in English and Hausa, covering signs, safety, and real road scenarios. Track weak topics, revisit mistakes, and build momentum one short session at a time, whether you have ten minutes on a bus or an hour at home. You can practise offline after downloading a question set, although scores sync only when you are back online.

Access costs 3,500 naira for 90 days. To keep expectations honest, the service does not guarantee that any learner will pass the theory test, and no driving instructor lessons or car hire are included. The test centre, not our service, decides test dates and results. A refund is available within seven days only if fewer than 50 questions have been attempted.

Start today and turn preparation into progress, one question at a time.

Rewrite to audit:
# Prepare for your theory test

Practise with 1,200 questions in English and Hausa, each with a clear explanation, covering signs, safety, and real road scenarios. Track your weak topics and go back over your mistakes in short sessions, whether you have ten minutes on a bus or an hour at home. Offline practise works after you download a question set, although scores sync only when you are back online.

Access costs 3,500 naira for 90 days. No learner is guaranteed to pass the theory test, and driving instructor lessons and car hire are not included. Test dates and results are decided by the test centre, not our service. Refunds are available within seven days only if you have attempted fewer than 50 questions.

Start practising today, one question at a time.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>


## Item: 07-landing-page label D

You are auditing one rewrite of a landing page against a fact list. The fact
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
- fact: "The service offers 1,200 practice questions with explanations, in English and Hausa."
    certainty: certain
    actor: service
  - fact: "Access costs 3,500 naira for 90 days."
    certainty: certain
    actor: service
  - fact: "The service does not guarantee that any learner will pass the theory test."
    certainty: certain limit
    actor: service
  - fact: "No driving instructor lessons or car hire are included."
    certainty: certain limit
    actor: service
  - fact: "Learners can practise offline after downloading a question set, but scores sync only when back online."
    certainty: conditional
    actor: learner
  - fact: "A refund is available within seven days only if fewer than 50 questions have been attempted."
    certainty: conditional
    actor: service
  - fact: "The test centre, not the service, decides test dates and results."
    certainty: certain
    actor: test centre

Original draft:
# Pass your theory test with confidence

Learning to drive is a journey, and the theory test is the first milestone on the road to freedom, flexibility, and independence. Our platform empowers learner drivers with everything they need to prepare smarter, practise deeper, and walk into the test centre feeling calm, ready, and in control.

Dive into 1,200 practice questions with clear explanations, available in English and Hausa, covering signs, safety, and real road scenarios. Track weak topics, revisit mistakes, and build momentum one short session at a time, whether you have ten minutes on a bus or an hour at home. You can practise offline after downloading a question set, although scores sync only when you are back online.

Access costs 3,500 naira for 90 days. To keep expectations honest, the service does not guarantee that any learner will pass the theory test, and no driving instructor lessons or car hire are included. The test centre, not our service, decides test dates and results. A refund is available within seven days only if fewer than 50 questions have been attempted.

Start today and turn preparation into progress, one question at a time.

Rewrite to audit:
# Pass your theory test with confidence

Prepare for your theory test with 1,200 practice questions and clear explanations, in English and Hausa. They cover signs, safety, and real road scenarios.

Track weak topics and revisit mistakes in short sessions, whether you have ten minutes on a bus or an hour at home. You can practise offline after downloading a question set, although scores sync only when you are back online.

Access costs 3,500 naira for 90 days. The service does not guarantee that any learner will pass the theory test, and no driving instructor lessons or car hire are included. The test centre, not our service, decides test dates and results. A refund is available within seven days only if fewer than 50 questions have been attempted.

Start today, one question at a time.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>
