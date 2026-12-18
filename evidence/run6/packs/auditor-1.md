# auditor-1: meaning audit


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
- fact: "The wedding cake ordered for Saturday 20 November 2027 is cancelled by the bakery."
    certainty: certain
    actor: bakery
  - fact: "An oven engineer found a fault that makes the main oven unsafe to use; the writer does not blame the engineer."
    certainty: certain
    actor: oven engineer
  - fact: "The customer paid an 85,000 naira deposit on a 210,000 naira cake, and the deposit will be refunded in full."
    certainty: committed
    actor: bakery and customer
  - fact: "The refund will be sent by Friday 12 November 2027 and may take up to three working days after that to reach the customer bank."
    certainty: committed with bank timing
    actor: bakery and bank
  - fact: "The writer apologises for cancelling at short notice and for the distress, not for the oven fault itself."
    certainty: certain
    actor: writer
  - fact: "A December slot may open if a second oven is installed, but that is not confirmed and the customer is not automatically booked into it."
    certainty: uncertain and conditional
    actor: bakery and customer
  - fact: "The bakery cannot pay the extra cost of a replacement baker."
    certainty: certain limit
    actor: bakery

Original draft:
Dear Mrs Adeyemi,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding your wedding cake, which was ordered for Saturday 20 November 2027. After careful review, we have made the difficult decision to cancel the order, as our oven engineer has found a fault that makes the main oven unsafe to use. This is not a reflection on the engineer, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the distress this will cause. You paid an 85,000 naira deposit on a 210,000 naira cake, and that deposit will be refunded in full. The refund will be sent by Friday 12 November 2027, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement baker.

A December slot may open if a second oven is installed, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for your understanding, patience, and continued support.

Warm regards,
Folake
Bakery Owner

Rewrite to audit:
Dear Mrs Adeyemi,

I am sorry to tell you that we have to cancel your wedding cake, which was ordered for Saturday 20 November 2027. Our oven engineer has found a fault that makes the main oven unsafe to use. The engineer acted promptly and in the interests of safety.

I apologise for cancelling at short notice and for the distress this will cause. You paid an 85,000 naira deposit on a 210,000 naira cake, and that deposit will be refunded in full. The refund will be sent by Friday 12 November 2027, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement baker.

A December slot may open if a second oven is installed, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for your understanding.

Warm regards,
Folake
Bakery Owner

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
- fact: "The wedding cake ordered for Saturday 20 November 2027 is cancelled by the bakery."
    certainty: certain
    actor: bakery
  - fact: "An oven engineer found a fault that makes the main oven unsafe to use; the writer does not blame the engineer."
    certainty: certain
    actor: oven engineer
  - fact: "The customer paid an 85,000 naira deposit on a 210,000 naira cake, and the deposit will be refunded in full."
    certainty: committed
    actor: bakery and customer
  - fact: "The refund will be sent by Friday 12 November 2027 and may take up to three working days after that to reach the customer bank."
    certainty: committed with bank timing
    actor: bakery and bank
  - fact: "The writer apologises for cancelling at short notice and for the distress, not for the oven fault itself."
    certainty: certain
    actor: writer
  - fact: "A December slot may open if a second oven is installed, but that is not confirmed and the customer is not automatically booked into it."
    certainty: uncertain and conditional
    actor: bakery and customer
  - fact: "The bakery cannot pay the extra cost of a replacement baker."
    certainty: certain limit
    actor: bakery

Original draft:
Dear Mrs Adeyemi,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding your wedding cake, which was ordered for Saturday 20 November 2027. After careful review, we have made the difficult decision to cancel the order, as our oven engineer has found a fault that makes the main oven unsafe to use. This is not a reflection on the engineer, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the distress this will cause. You paid an 85,000 naira deposit on a 210,000 naira cake, and that deposit will be refunded in full. The refund will be sent by Friday 12 November 2027, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement baker.

A December slot may open if a second oven is installed, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for your understanding, patience, and continued support.

Warm regards,
Folake
Bakery Owner

Rewrite to audit:
Dear Mrs Adeyemi,

I apologise for cancelling your wedding cake order for Saturday 20 November 2027 at short notice, and for the distress this will cause. Our oven engineer has found a fault that makes the main oven unsafe to use, so we have had to cancel the order. This is not a reflection on the engineer, who acted promptly and in the interests of safety.

You paid an 85,000 naira deposit on a 210,000 naira cake, and that deposit will be refunded in full. The refund will be sent by Friday 12 November 2027, and it may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement baker.

A December slot may open if a second oven is installed, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for your understanding.

Warm regards,
Folake
Bakery Owner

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
- fact: "The wedding cake ordered for Saturday 20 November 2027 is cancelled by the bakery."
    certainty: certain
    actor: bakery
  - fact: "An oven engineer found a fault that makes the main oven unsafe to use; the writer does not blame the engineer."
    certainty: certain
    actor: oven engineer
  - fact: "The customer paid an 85,000 naira deposit on a 210,000 naira cake, and the deposit will be refunded in full."
    certainty: committed
    actor: bakery and customer
  - fact: "The refund will be sent by Friday 12 November 2027 and may take up to three working days after that to reach the customer bank."
    certainty: committed with bank timing
    actor: bakery and bank
  - fact: "The writer apologises for cancelling at short notice and for the distress, not for the oven fault itself."
    certainty: certain
    actor: writer
  - fact: "A December slot may open if a second oven is installed, but that is not confirmed and the customer is not automatically booked into it."
    certainty: uncertain and conditional
    actor: bakery and customer
  - fact: "The bakery cannot pay the extra cost of a replacement baker."
    certainty: certain limit
    actor: bakery

Original draft:
Dear Mrs Adeyemi,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding your wedding cake, which was ordered for Saturday 20 November 2027. After careful review, we have made the difficult decision to cancel the order, as our oven engineer has found a fault that makes the main oven unsafe to use. This is not a reflection on the engineer, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the distress this will cause. You paid an 85,000 naira deposit on a 210,000 naira cake, and that deposit will be refunded in full. The refund will be sent by Friday 12 November 2027, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement baker.

A December slot may open if a second oven is installed, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for your understanding, patience, and continued support.

Warm regards,
Folake
Bakery Owner

Rewrite to audit:
Dear Mrs Adeyemi,

I am very sorry, but we have to cancel your wedding cake ordered for Saturday 20 November 2027. Our oven engineer has found a fault that makes the main oven unsafe to use. This is not a reflection on the engineer, who acted promptly and in the interests of safety.

I apologise for cancelling at short notice and for the distress this will cause. You paid an 85,000 naira deposit on a 210,000 naira cake, and that deposit will be refunded in full. The refund will be sent by Friday 12 November 2027, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement baker.

A December slot may open if a second oven is installed, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Warm regards,
Folake
Bakery Owner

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
- fact: "The wedding cake ordered for Saturday 20 November 2027 is cancelled by the bakery."
    certainty: certain
    actor: bakery
  - fact: "An oven engineer found a fault that makes the main oven unsafe to use; the writer does not blame the engineer."
    certainty: certain
    actor: oven engineer
  - fact: "The customer paid an 85,000 naira deposit on a 210,000 naira cake, and the deposit will be refunded in full."
    certainty: committed
    actor: bakery and customer
  - fact: "The refund will be sent by Friday 12 November 2027 and may take up to three working days after that to reach the customer bank."
    certainty: committed with bank timing
    actor: bakery and bank
  - fact: "The writer apologises for cancelling at short notice and for the distress, not for the oven fault itself."
    certainty: certain
    actor: writer
  - fact: "A December slot may open if a second oven is installed, but that is not confirmed and the customer is not automatically booked into it."
    certainty: uncertain and conditional
    actor: bakery and customer
  - fact: "The bakery cannot pay the extra cost of a replacement baker."
    certainty: certain limit
    actor: bakery

Original draft:
Dear Mrs Adeyemi,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding your wedding cake, which was ordered for Saturday 20 November 2027. After careful review, we have made the difficult decision to cancel the order, as our oven engineer has found a fault that makes the main oven unsafe to use. This is not a reflection on the engineer, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the distress this will cause. You paid an 85,000 naira deposit on a 210,000 naira cake, and that deposit will be refunded in full. The refund will be sent by Friday 12 November 2027, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement baker.

A December slot may open if a second oven is installed, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for your understanding, patience, and continued support.

Warm regards,
Folake
Bakery Owner

Rewrite to audit:
Dear Mrs Adeyemi,

I'm very sorry, but we have to cancel your wedding cake ordered for Saturday 20 November 2027. Our oven engineer has found a fault that makes the main oven unsafe to use. This is not a reflection on the engineer, who acted promptly and in the interests of safety.

I apologise for cancelling at short notice and for the distress this will cause. You paid an 85,000 naira deposit on a 210,000 naira cake, and that deposit will be refunded in full. The refund will be sent by Friday 12 November 2027, and may take up to three working days after that to reach your bank. I'm very sorry that we cannot pay the extra cost of a replacement baker.

A December slot may open if a second oven is installed, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for your understanding.

Warm regards,
Folake
Bakery Owner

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
- fact: "Version 3.8.2 was released on 24 September 2027."
    certainty: certain
    actor: product team
  - fact: "The release adds offline receipt capture for expense claims."
    certainty: certain
    actor: product
  - fact: "Each device can queue at most 40 receipts offline; a 41st receipt is blocked until the user syncs or deletes a queued receipt."
    certainty: certain limit
    actor: user
  - fact: "A bug that rounded some currency amounts the wrong way is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where PDF exports sometimes come out blank on some Android phones is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Team admins must turn on offline capture in settings before anyone on the team can use it; other users need take no action to receive the rounding fix."
    certainty: required for admins only
    actor: team admins
  - fact: "Offline capture is available on the Growth plan and above, not on the Starter plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the PDF export fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 3.8.2 is here

We are thrilled to announce the launch of version 3.8.2, released on 24 September 2027. This exciting update delivers a faster, smarter, and more seamless expenses experience for busy teams everywhere, building on our ongoing commitment to innovation, reliability, and effortless record keeping on the move.

**Offline receipt capture:** You can now capture receipts for expense claims while offline, making it quicker and easier than ever to record spending the moment it happens. Each device can queue up to 40 receipts offline. A 41st receipt will be blocked until you sync or delete a queued receipt. Offline capture is available on the Growth plan and above.

**Rounding fix:** We have resolved the issue that rounded some currency amounts the wrong way, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where PDF exports sometimes come out blank on some Android phones has not been fixed in this release. Our team is actively investigating, and we do not yet have a date to share for that fix.

**Action required:** Team admins must turn on offline capture in settings before anyone on the team can use it. All other users do not need to take any action to receive the rounding fix.

Thank you for being part of this journey with us.

Rewrite to audit:
# Version 3.8.2 is here

Version 3.8.2 was released on 24 September 2027.

**Offline receipt capture:** You can now capture receipts for expense claims while offline. Each device can queue up to 40 receipts offline. A 41st receipt will be blocked until you sync or delete a queued receipt. Offline capture is available on the Growth plan and above.

**Rounding fix:** We have fixed the issue that rounded some currency amounts the wrong way.

**Known issue:** The separate issue where PDF exports sometimes come out blank on some Android phones has not been fixed in this release. We are looking into it, and we do not yet have a date for that fix.

**Action required:** Team admins must turn on offline capture in settings before anyone on the team can use it. All other users do not need to take any action to receive the rounding fix.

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
- fact: "Version 3.8.2 was released on 24 September 2027."
    certainty: certain
    actor: product team
  - fact: "The release adds offline receipt capture for expense claims."
    certainty: certain
    actor: product
  - fact: "Each device can queue at most 40 receipts offline; a 41st receipt is blocked until the user syncs or deletes a queued receipt."
    certainty: certain limit
    actor: user
  - fact: "A bug that rounded some currency amounts the wrong way is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where PDF exports sometimes come out blank on some Android phones is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Team admins must turn on offline capture in settings before anyone on the team can use it; other users need take no action to receive the rounding fix."
    certainty: required for admins only
    actor: team admins
  - fact: "Offline capture is available on the Growth plan and above, not on the Starter plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the PDF export fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 3.8.2 is here

We are thrilled to announce the launch of version 3.8.2, released on 24 September 2027. This exciting update delivers a faster, smarter, and more seamless expenses experience for busy teams everywhere, building on our ongoing commitment to innovation, reliability, and effortless record keeping on the move.

**Offline receipt capture:** You can now capture receipts for expense claims while offline, making it quicker and easier than ever to record spending the moment it happens. Each device can queue up to 40 receipts offline. A 41st receipt will be blocked until you sync or delete a queued receipt. Offline capture is available on the Growth plan and above.

**Rounding fix:** We have resolved the issue that rounded some currency amounts the wrong way, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where PDF exports sometimes come out blank on some Android phones has not been fixed in this release. Our team is actively investigating, and we do not yet have a date to share for that fix.

**Action required:** Team admins must turn on offline capture in settings before anyone on the team can use it. All other users do not need to take any action to receive the rounding fix.

Thank you for being part of this journey with us.

Rewrite to audit:
# Version 3.8.2

Version 3.8.2 was released on 24 September 2027.

Offline receipt capture: You can now capture receipts for expense claims while offline, so you can record spending when it happens. Each device can queue up to 40 receipts offline. A 41st receipt will be blocked until you sync or delete a queued receipt. Offline capture is available on the Growth plan and above.

Rounding fix: We fixed the issue that rounded some currency amounts the wrong way.

Known issue: The separate issue where PDF exports sometimes come out blank on some Android phones has not been fixed in this release. We're still investigating it, and we don't yet have a date to share for that fix.

Action required: Team admins must turn on offline capture in settings before anyone on the team can use it. All other users don't need to take any action to receive the rounding fix.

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
- fact: "Version 3.8.2 was released on 24 September 2027."
    certainty: certain
    actor: product team
  - fact: "The release adds offline receipt capture for expense claims."
    certainty: certain
    actor: product
  - fact: "Each device can queue at most 40 receipts offline; a 41st receipt is blocked until the user syncs or deletes a queued receipt."
    certainty: certain limit
    actor: user
  - fact: "A bug that rounded some currency amounts the wrong way is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where PDF exports sometimes come out blank on some Android phones is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Team admins must turn on offline capture in settings before anyone on the team can use it; other users need take no action to receive the rounding fix."
    certainty: required for admins only
    actor: team admins
  - fact: "Offline capture is available on the Growth plan and above, not on the Starter plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the PDF export fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 3.8.2 is here

We are thrilled to announce the launch of version 3.8.2, released on 24 September 2027. This exciting update delivers a faster, smarter, and more seamless expenses experience for busy teams everywhere, building on our ongoing commitment to innovation, reliability, and effortless record keeping on the move.

**Offline receipt capture:** You can now capture receipts for expense claims while offline, making it quicker and easier than ever to record spending the moment it happens. Each device can queue up to 40 receipts offline. A 41st receipt will be blocked until you sync or delete a queued receipt. Offline capture is available on the Growth plan and above.

**Rounding fix:** We have resolved the issue that rounded some currency amounts the wrong way, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where PDF exports sometimes come out blank on some Android phones has not been fixed in this release. Our team is actively investigating, and we do not yet have a date to share for that fix.

**Action required:** Team admins must turn on offline capture in settings before anyone on the team can use it. All other users do not need to take any action to receive the rounding fix.

Thank you for being part of this journey with us.

Rewrite to audit:
# Version 3.8.2

Version 3.8.2 was released on 24 September 2027.

## Offline receipt capture

You can now capture receipts for expense claims while offline. Each device can queue up to 40 receipts offline, and a 41st receipt will be blocked until you sync or delete a queued receipt. Offline capture is available on the Growth plan and above.

Team admins must turn on offline capture in settings before anyone on the team can use it.

## Rounding fix

We have fixed the issue that rounded some currency amounts the wrong way. All other users do not need to take any action to receive this fix.

## Known issue

The separate issue where PDF exports sometimes come out blank on some Android phones has not been fixed in this release. Our team is investigating it, and we do not yet have a date to share for that fix.

Thanks for being with us.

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
- fact: "Version 3.8.2 was released on 24 September 2027."
    certainty: certain
    actor: product team
  - fact: "The release adds offline receipt capture for expense claims."
    certainty: certain
    actor: product
  - fact: "Each device can queue at most 40 receipts offline; a 41st receipt is blocked until the user syncs or deletes a queued receipt."
    certainty: certain limit
    actor: user
  - fact: "A bug that rounded some currency amounts the wrong way is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where PDF exports sometimes come out blank on some Android phones is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Team admins must turn on offline capture in settings before anyone on the team can use it; other users need take no action to receive the rounding fix."
    certainty: required for admins only
    actor: team admins
  - fact: "Offline capture is available on the Growth plan and above, not on the Starter plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the PDF export fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 3.8.2 is here

We are thrilled to announce the launch of version 3.8.2, released on 24 September 2027. This exciting update delivers a faster, smarter, and more seamless expenses experience for busy teams everywhere, building on our ongoing commitment to innovation, reliability, and effortless record keeping on the move.

**Offline receipt capture:** You can now capture receipts for expense claims while offline, making it quicker and easier than ever to record spending the moment it happens. Each device can queue up to 40 receipts offline. A 41st receipt will be blocked until you sync or delete a queued receipt. Offline capture is available on the Growth plan and above.

**Rounding fix:** We have resolved the issue that rounded some currency amounts the wrong way, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where PDF exports sometimes come out blank on some Android phones has not been fixed in this release. Our team is actively investigating, and we do not yet have a date to share for that fix.

**Action required:** Team admins must turn on offline capture in settings before anyone on the team can use it. All other users do not need to take any action to receive the rounding fix.

Thank you for being part of this journey with us.

Rewrite to audit:
# Version 3.8.2

Version 3.8.2 was released on 24 September 2027.

You can now capture receipts for expense claims while offline. Each device can queue up to 40 receipts offline. A 41st receipt will be blocked until you sync or delete a queued receipt. Offline capture is available on the Growth plan and above. Team admins must turn on offline capture in settings before anyone on the team can use it.

We have also fixed the issue that rounded some currency amounts the wrong way. All other users do not need to take any action to receive the rounding fix.

Known issue: PDF exports sometimes come out blank on some Android phones. That has not been fixed in this release. We are investigating, and we do not yet have a date for that fix.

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
- fact: "The customer renewed home fibre on 14 August 2027 for 48,500 naira and saw two debits of that amount on 16 August 2027."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the second debit settled or is only a pending hold."
    certainty: uncertain
    actor: support team
  - fact: "The customer bank, not support, decides when a pending hold is released."
    certainty: certain
    actor: customer bank
  - fact: "Support has asked the billing team to check both references and expects an answer within three working days, but cannot promise the bank timing."
    certainty: conditional
    actor: support team and customer bank
  - fact: "If both debits settled, support will refund the second 48,500 naira to the original card."
    certainty: conditional
    actor: support team
  - fact: "No refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the confusion and the wait, not for charging the customer twice."
    certainty: certain
    actor: writer
  - fact: "The customer should reply on this thread with a bank screenshot showing both references, with the full card number hidden."
    certainty: requested
    actor: customer

Original draft:
Hello Mr Ibrahim,

Thank you for reaching out, and please accept my sincere apologies for the confusion and the wait this has caused. I completely understand how worrying it is to see two debits for one renewal, and I appreciate you bringing this important issue to our attention so promptly.

After carefully reviewing your account, I can confirm that you renewed your home fibre on 14 August 2027 for 48,500 naira, and that you saw two debits of that amount on 16 August 2027. At this stage, we have not yet confirmed whether the second debit actually settled or is only a pending hold on your card. That distinction matters, and I do not want to give you an answer that is not fully verified.

We have asked our billing team to check both references and expect an answer within three working days. If the second amount is only a hold, your bank, not our team, decides when it is released, so I cannot promise that timing. If both debits did settle, we will refund the second 48,500 naira to the original card. No refund has been approved yet, as that step depends on the check.

Please reply on this thread with a bank screenshot showing both references, with your full card number hidden. I will update you as soon as the billing team responds.

Kind regards,
Zainab
Customer Support

Rewrite to audit:
Hello Mr Ibrahim,

Thank you for getting in touch, and I am sorry for the confusion and the wait. I understand why seeing two debits for one renewal would worry you.

I have checked your account. You renewed your home fibre on 14 August 2027 for 48,500 naira, and you saw two debits of that amount on 16 August 2027. We have not yet confirmed whether the second debit actually settled or is only a pending hold on your card. I do not want to guess, because the answer changes what happens next.

We have asked our billing team to check both references and expect an answer within three working days. If the second amount is only a hold, your bank, not our team, decides when it is released, so I cannot promise that timing. If both debits did settle, we will refund the second 48,500 naira to the original card. No refund has been approved yet, as that depends on the check.

Please reply on this thread with a bank screenshot showing both references, with your full card number hidden. I will update you as soon as the billing team responds.

Kind regards,
Zainab
Customer Support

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
- fact: "The customer renewed home fibre on 14 August 2027 for 48,500 naira and saw two debits of that amount on 16 August 2027."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the second debit settled or is only a pending hold."
    certainty: uncertain
    actor: support team
  - fact: "The customer bank, not support, decides when a pending hold is released."
    certainty: certain
    actor: customer bank
  - fact: "Support has asked the billing team to check both references and expects an answer within three working days, but cannot promise the bank timing."
    certainty: conditional
    actor: support team and customer bank
  - fact: "If both debits settled, support will refund the second 48,500 naira to the original card."
    certainty: conditional
    actor: support team
  - fact: "No refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the confusion and the wait, not for charging the customer twice."
    certainty: certain
    actor: writer
  - fact: "The customer should reply on this thread with a bank screenshot showing both references, with the full card number hidden."
    certainty: requested
    actor: customer

Original draft:
Hello Mr Ibrahim,

Thank you for reaching out, and please accept my sincere apologies for the confusion and the wait this has caused. I completely understand how worrying it is to see two debits for one renewal, and I appreciate you bringing this important issue to our attention so promptly.

After carefully reviewing your account, I can confirm that you renewed your home fibre on 14 August 2027 for 48,500 naira, and that you saw two debits of that amount on 16 August 2027. At this stage, we have not yet confirmed whether the second debit actually settled or is only a pending hold on your card. That distinction matters, and I do not want to give you an answer that is not fully verified.

We have asked our billing team to check both references and expect an answer within three working days. If the second amount is only a hold, your bank, not our team, decides when it is released, so I cannot promise that timing. If both debits did settle, we will refund the second 48,500 naira to the original card. No refund has been approved yet, as that step depends on the check.

Please reply on this thread with a bank screenshot showing both references, with your full card number hidden. I will update you as soon as the billing team responds.

Kind regards,
Zainab
Customer Support

Rewrite to audit:
Hello Mr Ibrahim,

Thanks for flagging this so quickly, and I apologise for the confusion and the wait. I can see why two debits for one renewal would worry you.

You renewed your home fibre on 14 August 2027 for 48,500 naira, and you saw two debits of that amount on 16 August 2027. We have not yet confirmed whether the second debit actually settled or is only a pending hold on your card, and I don't want to give you an answer before we know.

We've asked our billing team to check both references, and we expect an answer within three working days. If the second amount is only a hold, your bank, not our team, decides when it is released, so I cannot promise that timing. If both debits did settle, we will refund the second 48,500 naira to the original card. No refund has been approved yet, because that step depends on the check.

Please reply on this thread with a bank screenshot showing both references, with your full card number hidden. I'll update you as soon as the billing team responds.

Kind regards,
Zainab
Customer Support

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
- fact: "The customer renewed home fibre on 14 August 2027 for 48,500 naira and saw two debits of that amount on 16 August 2027."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the second debit settled or is only a pending hold."
    certainty: uncertain
    actor: support team
  - fact: "The customer bank, not support, decides when a pending hold is released."
    certainty: certain
    actor: customer bank
  - fact: "Support has asked the billing team to check both references and expects an answer within three working days, but cannot promise the bank timing."
    certainty: conditional
    actor: support team and customer bank
  - fact: "If both debits settled, support will refund the second 48,500 naira to the original card."
    certainty: conditional
    actor: support team
  - fact: "No refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the confusion and the wait, not for charging the customer twice."
    certainty: certain
    actor: writer
  - fact: "The customer should reply on this thread with a bank screenshot showing both references, with the full card number hidden."
    certainty: requested
    actor: customer

Original draft:
Hello Mr Ibrahim,

Thank you for reaching out, and please accept my sincere apologies for the confusion and the wait this has caused. I completely understand how worrying it is to see two debits for one renewal, and I appreciate you bringing this important issue to our attention so promptly.

After carefully reviewing your account, I can confirm that you renewed your home fibre on 14 August 2027 for 48,500 naira, and that you saw two debits of that amount on 16 August 2027. At this stage, we have not yet confirmed whether the second debit actually settled or is only a pending hold on your card. That distinction matters, and I do not want to give you an answer that is not fully verified.

We have asked our billing team to check both references and expect an answer within three working days. If the second amount is only a hold, your bank, not our team, decides when it is released, so I cannot promise that timing. If both debits did settle, we will refund the second 48,500 naira to the original card. No refund has been approved yet, as that step depends on the check.

Please reply on this thread with a bank screenshot showing both references, with your full card number hidden. I will update you as soon as the billing team responds.

Kind regards,
Zainab
Customer Support

Rewrite to audit:
Hello Mr Ibrahim,

I am sorry for the confusion and the wait. Seeing two debits for one renewal is worrying, and I am glad you told us quickly.

You renewed your home fibre on 14 August 2027 for 48,500 naira, and you saw two debits of that amount on 16 August 2027. We have not yet confirmed whether the second debit actually settled or is only a pending hold on your card. I do not want to give you an answer before we know which it is.

Our billing team is checking both references and we expect an answer within three working days. If the second amount is only a hold, your bank, not our team, decides when it is released, so I cannot promise that timing. If both debits did settle, we will refund the second 48,500 naira to the original card. No refund has been approved yet, as that depends on the check.

Please reply on this thread with a bank screenshot showing both references, with your full card number hidden. I will update you as soon as the billing team responds.

Kind regards,
Zainab
Customer Support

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
- fact: "The customer renewed home fibre on 14 August 2027 for 48,500 naira and saw two debits of that amount on 16 August 2027."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the second debit settled or is only a pending hold."
    certainty: uncertain
    actor: support team
  - fact: "The customer bank, not support, decides when a pending hold is released."
    certainty: certain
    actor: customer bank
  - fact: "Support has asked the billing team to check both references and expects an answer within three working days, but cannot promise the bank timing."
    certainty: conditional
    actor: support team and customer bank
  - fact: "If both debits settled, support will refund the second 48,500 naira to the original card."
    certainty: conditional
    actor: support team
  - fact: "No refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the confusion and the wait, not for charging the customer twice."
    certainty: certain
    actor: writer
  - fact: "The customer should reply on this thread with a bank screenshot showing both references, with the full card number hidden."
    certainty: requested
    actor: customer

Original draft:
Hello Mr Ibrahim,

Thank you for reaching out, and please accept my sincere apologies for the confusion and the wait this has caused. I completely understand how worrying it is to see two debits for one renewal, and I appreciate you bringing this important issue to our attention so promptly.

After carefully reviewing your account, I can confirm that you renewed your home fibre on 14 August 2027 for 48,500 naira, and that you saw two debits of that amount on 16 August 2027. At this stage, we have not yet confirmed whether the second debit actually settled or is only a pending hold on your card. That distinction matters, and I do not want to give you an answer that is not fully verified.

We have asked our billing team to check both references and expect an answer within three working days. If the second amount is only a hold, your bank, not our team, decides when it is released, so I cannot promise that timing. If both debits did settle, we will refund the second 48,500 naira to the original card. No refund has been approved yet, as that step depends on the check.

Please reply on this thread with a bank screenshot showing both references, with your full card number hidden. I will update you as soon as the billing team responds.

Kind regards,
Zainab
Customer Support

Rewrite to audit:
Hello Mr Ibrahim,

I'm sorry for the confusion and the wait. Seeing two debits for one renewal is worrying, and you were right to flag it quickly.

You renewed your home fibre on 14 August 2027 for 48,500 naira, and you saw two debits of that amount on 16 August 2027. We have not yet confirmed whether the second debit actually settled or is only a pending hold on your card, and I don't want to give you an answer that isn't fully verified.

We've asked our billing team to check both references and expect an answer within three working days. If the second amount is only a hold, your bank, not our team, decides when it's released, so I can't promise that timing. If both debits did settle, we'll refund the second 48,500 naira to the original card. No refund has been approved yet, because that step depends on the check.

Please reply on this thread with a bank screenshot showing both references, with your full card number hidden. I'll update you as soon as the billing team responds.

Kind regards,
Zainab
Customer Support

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
- fact: "The installation plan for the cold store sensors was due on Wednesday 8 September 2027."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027."
    certainty: committed
    actor: writer
  - fact: "The imported sensor units are held pending an inspection, and the customs officer, not the writer, decides when they are released."
    certainty: certain
    actor: customs officer
  - fact: "The writer chased the clearing agent on Friday 3 September 2027 but cannot promise a release date."
    certainty: conditional
    actor: writer and clearing agent
  - fact: "The project budget of 11.4 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the inspection itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, the writer can train depot staff on it on Friday 10 September 2027."
    certainty: conditional
    actor: writer and client
  - fact: "No installation date is committed in this email; installation depends on the units being released and on client access to the depot."
    certainty: certain limit
    actor: customs officer and client

Original draft:
Subject: Revised timeline for the cold store sensors

Dear Mrs Okonkwo,

I hope you are well. I am writing to provide a comprehensive update on the installation plan for the cold store sensors, which was originally scheduled for delivery on Wednesday 8 September 2027. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your depot operation deserves.

The imported sensor units are currently held pending an inspection. The customs officer, not our team, decides when they are released, and that timing sits entirely outside my direct control. I chased the clearing agent on Friday 3 September 2027, but I cannot promise a release date at this stage. Please be assured that the project budget of 11.4 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. If you approve a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, I can train depot staff on it on Friday 10 September 2027. I am not committing to an installation date here, as that depends on the units being released and on access to the depot.

Thank you for your patience and continued partnership.

Warm regards,
Tayo

Rewrite to audit:
Subject: Revised timeline for the cold store sensors

Dear Mrs Okonkwo,

I hope you are well. I need to update you on the cold store sensors. They were due for delivery on Wednesday 8 September 2027, but we have hit a delay we need to get past first.

The imported sensor units are being held for inspection. The customs officer, not our team, decides when they are released, so that timing is outside my control. I chased the clearing agent on Friday 3 September 2027, but I cannot promise a release date yet. The project budget is still 11.4 million naira. I am sorry for the late warning.

Here is what I can commit to: I will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. If you approve a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, I can train depot staff on it on Friday 10 September 2027. I am not committing to an installation date here, as that depends on the units being released and on access to the depot.

Thank you for your patience.

Warm regards,
Tayo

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
- fact: "The installation plan for the cold store sensors was due on Wednesday 8 September 2027."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027."
    certainty: committed
    actor: writer
  - fact: "The imported sensor units are held pending an inspection, and the customs officer, not the writer, decides when they are released."
    certainty: certain
    actor: customs officer
  - fact: "The writer chased the clearing agent on Friday 3 September 2027 but cannot promise a release date."
    certainty: conditional
    actor: writer and clearing agent
  - fact: "The project budget of 11.4 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the inspection itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, the writer can train depot staff on it on Friday 10 September 2027."
    certainty: conditional
    actor: writer and client
  - fact: "No installation date is committed in this email; installation depends on the units being released and on client access to the depot."
    certainty: certain limit
    actor: customs officer and client

Original draft:
Subject: Revised timeline for the cold store sensors

Dear Mrs Okonkwo,

I hope you are well. I am writing to provide a comprehensive update on the installation plan for the cold store sensors, which was originally scheduled for delivery on Wednesday 8 September 2027. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your depot operation deserves.

The imported sensor units are currently held pending an inspection. The customs officer, not our team, decides when they are released, and that timing sits entirely outside my direct control. I chased the clearing agent on Friday 3 September 2027, but I cannot promise a release date at this stage. Please be assured that the project budget of 11.4 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. If you approve a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, I can train depot staff on it on Friday 10 September 2027. I am not committing to an installation date here, as that depends on the units being released and on access to the depot.

Thank you for your patience and continued partnership.

Warm regards,
Tayo

Rewrite to audit:
Subject: Revised timeline for the cold store sensors

Dear Mrs Okonkwo,

I am sorry to give you late warning, but the cold store sensors will not be delivered on Wednesday 8 September 2027 as planned.

The imported units are being held for inspection. The customs officer, not our team, decides when they are released, so that timing is outside my control. I chased the clearing agent on Friday 3 September 2027, but I cannot promise a release date yet. The project budget of 11.4 million naira has not changed.

I will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. If you approve a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, I can train depot staff on it on Friday 10 September 2027. I am not committing to an installation date here, as that depends on the units being released and on access to the depot.

Thank you for your patience.

Warm regards,
Tayo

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
- fact: "The installation plan for the cold store sensors was due on Wednesday 8 September 2027."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027."
    certainty: committed
    actor: writer
  - fact: "The imported sensor units are held pending an inspection, and the customs officer, not the writer, decides when they are released."
    certainty: certain
    actor: customs officer
  - fact: "The writer chased the clearing agent on Friday 3 September 2027 but cannot promise a release date."
    certainty: conditional
    actor: writer and clearing agent
  - fact: "The project budget of 11.4 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the inspection itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, the writer can train depot staff on it on Friday 10 September 2027."
    certainty: conditional
    actor: writer and client
  - fact: "No installation date is committed in this email; installation depends on the units being released and on client access to the depot."
    certainty: certain limit
    actor: customs officer and client

Original draft:
Subject: Revised timeline for the cold store sensors

Dear Mrs Okonkwo,

I hope you are well. I am writing to provide a comprehensive update on the installation plan for the cold store sensors, which was originally scheduled for delivery on Wednesday 8 September 2027. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your depot operation deserves.

The imported sensor units are currently held pending an inspection. The customs officer, not our team, decides when they are released, and that timing sits entirely outside my direct control. I chased the clearing agent on Friday 3 September 2027, but I cannot promise a release date at this stage. Please be assured that the project budget of 11.4 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. If you approve a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, I can train depot staff on it on Friday 10 September 2027. I am not committing to an installation date here, as that depends on the units being released and on access to the depot.

Thank you for your patience and continued partnership.

Warm regards,
Tayo

Rewrite to audit:
Subject: Revised timeline for the cold store sensors

Dear Mrs Okonkwo,

I'm sorry for the late warning, but the cold store sensors will not be installed to the original plan, with delivery on Wednesday 8 September 2027. The imported sensor units are held pending an inspection, and the customs officer, not our team, decides when they're released. That timing is outside my direct control. I chased the clearing agent on Friday 3 September 2027, but I can't promise a release date yet. The project budget of 11.4 million naira has not changed.

I will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. If you approve a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, I can train depot staff on it on Friday 10 September 2027. I'm not committing to an installation date here, because that depends on the units being released and on access to the depot.

Thank you for your patience.

Warm regards,
Tayo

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
- fact: "The installation plan for the cold store sensors was due on Wednesday 8 September 2027."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027."
    certainty: committed
    actor: writer
  - fact: "The imported sensor units are held pending an inspection, and the customs officer, not the writer, decides when they are released."
    certainty: certain
    actor: customs officer
  - fact: "The writer chased the clearing agent on Friday 3 September 2027 but cannot promise a release date."
    certainty: conditional
    actor: writer and clearing agent
  - fact: "The project budget of 11.4 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the inspection itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, the writer can train depot staff on it on Friday 10 September 2027."
    certainty: conditional
    actor: writer and client
  - fact: "No installation date is committed in this email; installation depends on the units being released and on client access to the depot."
    certainty: certain limit
    actor: customs officer and client

Original draft:
Subject: Revised timeline for the cold store sensors

Dear Mrs Okonkwo,

I hope you are well. I am writing to provide a comprehensive update on the installation plan for the cold store sensors, which was originally scheduled for delivery on Wednesday 8 September 2027. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your depot operation deserves.

The imported sensor units are currently held pending an inspection. The customs officer, not our team, decides when they are released, and that timing sits entirely outside my direct control. I chased the clearing agent on Friday 3 September 2027, but I cannot promise a release date at this stage. Please be assured that the project budget of 11.4 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. If you approve a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, I can train depot staff on it on Friday 10 September 2027. I am not committing to an installation date here, as that depends on the units being released and on access to the depot.

Thank you for your patience and continued partnership.

Warm regards,
Tayo

Rewrite to audit:
Subject: Revised timeline for the cold store sensors

Dear Mrs Okonkwo,

I apologise for warning you late about this change. The cold store sensors were due for delivery on Wednesday 8 September 2027, but the imported units are still held pending an inspection.

The customs officer, not our team, decides when they are released, so that timing is outside my direct control. I chased the clearing agent on Friday 3 September 2027, and I still cannot promise a release date. The project budget of 11.4 million naira has not changed.

I will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. If you approve a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, I can train depot staff on it on Friday 10 September 2027. I am not committing to an installation date here, because that depends on the units being released and on access to the depot.

Thank you for your patience.

Warm regards,
Tayo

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
- fact: "The software licence began on 1 February 2027 and either side may end it with 45 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the licence ends on 21 November 2027."
    certainty: certain
    actor: writer company
  - fact: "Access continues until 21 November 2027, and the writer company should export its records before that date."
    certainty: certain with condition
    actor: writer company
  - fact: "The writer does not allege that the supplier misused the licence or breached the agreement."
    certainty: certain limit
    actor: writer
  - fact: "The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence."
    certainty: certain
    actor: writer company
  - fact: "Queries about that quote should go to the licensing desk, not to the writer."
    certainty: required route
    actor: supplier and licensing desk
  - fact: "The writer may discuss a smaller seat count later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Ms Hartley,

I write in relation to our software licence, which began on 1 February 2027, and to the notice provisions contained within it. As you will appreciate, arrangements of this kind must be handled with the utmost care, clarity, and professionalism at all times, particularly when internal priorities and budgets evolve over the course of a year.

Under the licence, either side may bring it to an end with 45 days written notice. This letter is that notice, and the licence will therefore end on 21 November 2027. For the avoidance of doubt, our access continues until that date, and we will export our records before it. This letter does not allege that you misused the licence or breached the agreement in any way.

The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Please direct any queries about that quote to our licensing desk rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a smaller seat count at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your support to date.

Yours faithfully,
Head of Operations

Rewrite to audit:
Dear Ms Hartley,

I am writing about our software licence, which began on 1 February 2027, and its notice provisions.

Under the licence, either side may bring it to an end with 45 days written notice. This letter is that notice, and the licence will therefore end on 21 November 2027. Our access continues until that date, and we will export our records before it. This letter does not allege that you misused the licence or breached the agreement in any way.

The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Please direct any queries about that quote to our licensing desk rather than to me. We may be open to discussing a smaller seat count at a later date, although I make no promise in that regard.

I am not a lawyer and this letter is not legal advice. Thank you for your support to date.

Yours faithfully,
Head of Operations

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
- fact: "The software licence began on 1 February 2027 and either side may end it with 45 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the licence ends on 21 November 2027."
    certainty: certain
    actor: writer company
  - fact: "Access continues until 21 November 2027, and the writer company should export its records before that date."
    certainty: certain with condition
    actor: writer company
  - fact: "The writer does not allege that the supplier misused the licence or breached the agreement."
    certainty: certain limit
    actor: writer
  - fact: "The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence."
    certainty: certain
    actor: writer company
  - fact: "Queries about that quote should go to the licensing desk, not to the writer."
    certainty: required route
    actor: supplier and licensing desk
  - fact: "The writer may discuss a smaller seat count later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Ms Hartley,

I write in relation to our software licence, which began on 1 February 2027, and to the notice provisions contained within it. As you will appreciate, arrangements of this kind must be handled with the utmost care, clarity, and professionalism at all times, particularly when internal priorities and budgets evolve over the course of a year.

Under the licence, either side may bring it to an end with 45 days written notice. This letter is that notice, and the licence will therefore end on 21 November 2027. For the avoidance of doubt, our access continues until that date, and we will export our records before it. This letter does not allege that you misused the licence or breached the agreement in any way.

The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Please direct any queries about that quote to our licensing desk rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a smaller seat count at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your support to date.

Yours faithfully,
Head of Operations

Rewrite to audit:
Dear Ms Hartley,

I am writing about our software licence, which began on 1 February 2027, and its notice terms.

Under the licence, either side may end it with 45 days written notice. This letter is that notice, and the licence will end on 21 November 2027. Our access continues until that date, and we will export our records before it. This letter does not allege that you misused the licence or breached the agreement in any way.

The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Please direct any queries about that quote to our licensing desk rather than to me. We may be open to discussing a smaller seat count at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. Thank you for your support to date. I hope we can manage this change smoothly.

Yours faithfully,
Head of Operations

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
- fact: "The software licence began on 1 February 2027 and either side may end it with 45 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the licence ends on 21 November 2027."
    certainty: certain
    actor: writer company
  - fact: "Access continues until 21 November 2027, and the writer company should export its records before that date."
    certainty: certain with condition
    actor: writer company
  - fact: "The writer does not allege that the supplier misused the licence or breached the agreement."
    certainty: certain limit
    actor: writer
  - fact: "The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence."
    certainty: certain
    actor: writer company
  - fact: "Queries about that quote should go to the licensing desk, not to the writer."
    certainty: required route
    actor: supplier and licensing desk
  - fact: "The writer may discuss a smaller seat count later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Ms Hartley,

I write in relation to our software licence, which began on 1 February 2027, and to the notice provisions contained within it. As you will appreciate, arrangements of this kind must be handled with the utmost care, clarity, and professionalism at all times, particularly when internal priorities and budgets evolve over the course of a year.

Under the licence, either side may bring it to an end with 45 days written notice. This letter is that notice, and the licence will therefore end on 21 November 2027. For the avoidance of doubt, our access continues until that date, and we will export our records before it. This letter does not allege that you misused the licence or breached the agreement in any way.

The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Please direct any queries about that quote to our licensing desk rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a smaller seat count at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your support to date.

Yours faithfully,
Head of Operations

Rewrite to audit:
Dear Ms Hartley,

I write about our software licence, which began on 1 February 2027, and the notice provisions in it.

Under the licence, either side may bring it to an end with 45 days written notice. This letter is that notice, and the licence will therefore end on 21 November 2027. Our access continues until that date, and we will export our records before it. This letter does not allege that you misused the licence or breached the agreement in any way.

The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Please direct any queries about that quote to our licensing desk rather than to me. We may be open to discussing a smaller seat count at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your support to date.

Yours faithfully,
Head of Operations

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
- fact: "The software licence began on 1 February 2027 and either side may end it with 45 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the licence ends on 21 November 2027."
    certainty: certain
    actor: writer company
  - fact: "Access continues until 21 November 2027, and the writer company should export its records before that date."
    certainty: certain with condition
    actor: writer company
  - fact: "The writer does not allege that the supplier misused the licence or breached the agreement."
    certainty: certain limit
    actor: writer
  - fact: "The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence."
    certainty: certain
    actor: writer company
  - fact: "Queries about that quote should go to the licensing desk, not to the writer."
    certainty: required route
    actor: supplier and licensing desk
  - fact: "The writer may discuss a smaller seat count later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Ms Hartley,

I write in relation to our software licence, which began on 1 February 2027, and to the notice provisions contained within it. As you will appreciate, arrangements of this kind must be handled with the utmost care, clarity, and professionalism at all times, particularly when internal priorities and budgets evolve over the course of a year.

Under the licence, either side may bring it to an end with 45 days written notice. This letter is that notice, and the licence will therefore end on 21 November 2027. For the avoidance of doubt, our access continues until that date, and we will export our records before it. This letter does not allege that you misused the licence or breached the agreement in any way.

The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Please direct any queries about that quote to our licensing desk rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a smaller seat count at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your support to date.

Yours faithfully,
Head of Operations

Rewrite to audit:
Dear Ms Hartley,

This letter gives notice under our software licence, which began on 1 February 2027. Either side may bring the licence to an end with 45 days written notice, and the licence will therefore end on 21 November 2027.

Our access continues until that date, and we will export our records before it. This letter does not allege that you misused the licence or breached the agreement in any way.

The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Please send any questions about that quote to our licensing desk rather than to me. We may be open to discussing a smaller seat count at a later date, although I make no promise in that regard.

I am not a lawyer, and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your support to date.

Yours faithfully,
Head of Operations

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
- fact: "The writer has four years of experience in dispatch for a food distributor."
    certainty: certain
    actor: writer
  - fact: "The writer planned daily routes for nine drivers."
    certainty: certain
    actor: writer and drivers
  - fact: "The writer worked under a dispatch supervisor, who approved overtime and route changes."
    certainty: certain limit
    actor: writer and dispatch supervisor
  - fact: "The writer uses spreadsheets and a tracking tool daily, and has basic route planning software skills, but does not hold a forklift licence."
    certainty: certain with limit
    actor: writer
  - fact: "The writer trained two new dispatchers but has not managed a team."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role is in manufacturing, where the writer wants to work long term."
    certainty: certain
    actor: writer
  - fact: "The writer can start three weeks after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer

Original draft:
With four years of experience in dispatch for a food distributor, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I planned daily routes for nine drivers, working closely under a dispatch supervisor who approved overtime and route changes and with whom I built a strong and productive working relationship. I have trained two new dispatchers, although I have not managed a team.

I use spreadsheets and a tracking tool daily, and I have basic route planning software skills, although I do not hold a forklift licence. I am particularly drawn to this role because it sits in manufacturing, where I want to work long term, at the exciting intersection of planning, production, and operational improvement. I would be able to start three weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your customers, and your wider operation in the months ahead, and I would be proud to grow with a team that values careful planning and honest communication.

Rewrite to audit:
I have four years of experience in dispatch for a food distributor. In my current role, I planned daily routes for nine drivers, working under a dispatch supervisor who approved overtime and route changes. We built a strong working relationship. I have trained two new dispatchers, although I have not managed a team.

I use spreadsheets and a tracking tool daily, and I have basic route planning software skills, although I do not hold a forklift licence. I am drawn to this role because it sits in manufacturing, where I want to work long term, and it brings together planning, production, and operational improvement. I would be able to start three weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the chance to discuss how my skills could contribute to your team and your customers, and I would be proud to grow with a team that values careful planning and honest communication.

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
- fact: "The writer has four years of experience in dispatch for a food distributor."
    certainty: certain
    actor: writer
  - fact: "The writer planned daily routes for nine drivers."
    certainty: certain
    actor: writer and drivers
  - fact: "The writer worked under a dispatch supervisor, who approved overtime and route changes."
    certainty: certain limit
    actor: writer and dispatch supervisor
  - fact: "The writer uses spreadsheets and a tracking tool daily, and has basic route planning software skills, but does not hold a forklift licence."
    certainty: certain with limit
    actor: writer
  - fact: "The writer trained two new dispatchers but has not managed a team."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role is in manufacturing, where the writer wants to work long term."
    certainty: certain
    actor: writer
  - fact: "The writer can start three weeks after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer

Original draft:
With four years of experience in dispatch for a food distributor, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I planned daily routes for nine drivers, working closely under a dispatch supervisor who approved overtime and route changes and with whom I built a strong and productive working relationship. I have trained two new dispatchers, although I have not managed a team.

I use spreadsheets and a tracking tool daily, and I have basic route planning software skills, although I do not hold a forklift licence. I am particularly drawn to this role because it sits in manufacturing, where I want to work long term, at the exciting intersection of planning, production, and operational improvement. I would be able to start three weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your customers, and your wider operation in the months ahead, and I would be proud to grow with a team that values careful planning and honest communication.

Rewrite to audit:
I have four years of experience in dispatch for a food distributor. In my current role, I planned daily routes for nine drivers, working under a dispatch supervisor who approved overtime and route changes. We built a strong and productive working relationship. I have trained two new dispatchers, although I have not managed a team.

I use spreadsheets and a tracking tool daily, and I have basic route planning software skills, although I do not hold a forklift licence. I am drawn to this role because it sits in manufacturing, where I want to work long term. I would be able to start three weeks after an offer, and I cannot start sooner because of my notice period.

I would like to discuss how my skills could contribute to your team. I would be proud to grow with a team that values careful planning and honest communication.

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
- fact: "The writer has four years of experience in dispatch for a food distributor."
    certainty: certain
    actor: writer
  - fact: "The writer planned daily routes for nine drivers."
    certainty: certain
    actor: writer and drivers
  - fact: "The writer worked under a dispatch supervisor, who approved overtime and route changes."
    certainty: certain limit
    actor: writer and dispatch supervisor
  - fact: "The writer uses spreadsheets and a tracking tool daily, and has basic route planning software skills, but does not hold a forklift licence."
    certainty: certain with limit
    actor: writer
  - fact: "The writer trained two new dispatchers but has not managed a team."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role is in manufacturing, where the writer wants to work long term."
    certainty: certain
    actor: writer
  - fact: "The writer can start three weeks after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer

Original draft:
With four years of experience in dispatch for a food distributor, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I planned daily routes for nine drivers, working closely under a dispatch supervisor who approved overtime and route changes and with whom I built a strong and productive working relationship. I have trained two new dispatchers, although I have not managed a team.

I use spreadsheets and a tracking tool daily, and I have basic route planning software skills, although I do not hold a forklift licence. I am particularly drawn to this role because it sits in manufacturing, where I want to work long term, at the exciting intersection of planning, production, and operational improvement. I would be able to start three weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your customers, and your wider operation in the months ahead, and I would be proud to grow with a team that values careful planning and honest communication.

Rewrite to audit:
I have four years of experience in dispatch for a food distributor. In my current role, I planned daily routes for nine drivers. I worked under a dispatch supervisor who approved overtime and route changes. I have trained two new dispatchers, although I have not managed a team.

I use spreadsheets and a tracking tool daily, and I have basic route planning software skills, although I do not hold a forklift licence. I want this role because it is in manufacturing, where I want to work long term, and it brings together planning, production, and operational improvement. I could start three weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the chance to discuss the role, and I would be glad to join a team that values careful planning and honest communication.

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
- fact: "The writer has four years of experience in dispatch for a food distributor."
    certainty: certain
    actor: writer
  - fact: "The writer planned daily routes for nine drivers."
    certainty: certain
    actor: writer and drivers
  - fact: "The writer worked under a dispatch supervisor, who approved overtime and route changes."
    certainty: certain limit
    actor: writer and dispatch supervisor
  - fact: "The writer uses spreadsheets and a tracking tool daily, and has basic route planning software skills, but does not hold a forklift licence."
    certainty: certain with limit
    actor: writer
  - fact: "The writer trained two new dispatchers but has not managed a team."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role is in manufacturing, where the writer wants to work long term."
    certainty: certain
    actor: writer
  - fact: "The writer can start three weeks after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer

Original draft:
With four years of experience in dispatch for a food distributor, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I planned daily routes for nine drivers, working closely under a dispatch supervisor who approved overtime and route changes and with whom I built a strong and productive working relationship. I have trained two new dispatchers, although I have not managed a team.

I use spreadsheets and a tracking tool daily, and I have basic route planning software skills, although I do not hold a forklift licence. I am particularly drawn to this role because it sits in manufacturing, where I want to work long term, at the exciting intersection of planning, production, and operational improvement. I would be able to start three weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your customers, and your wider operation in the months ahead, and I would be proud to grow with a team that values careful planning and honest communication.

Rewrite to audit:
I have four years of experience in dispatch for a food distributor. In my current role, I planned daily routes for nine drivers, working under a dispatch supervisor who approved overtime and route changes. I have trained two new dispatchers, although I have not managed a team.

I use spreadsheets and a tracking tool daily, and I have basic route planning software skills, although I do not hold a forklift licence. I want this role because it sits in manufacturing, where I want to work long term. I would be able to start three weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the chance to discuss the role, and I would be glad to join a team that values careful planning and honest communication.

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
- fact: "From 11 October to 19 November 2027, internal meetings are not booked on Wednesdays, except for client emergencies."
    certainty: certain for a fixed period
    actor: staff
  - fact: "Field engineers are an exception and keep their Wednesday safety briefings during that period."
    certainty: required exception
    actor: field engineers
  - fact: "Expense claims above 250,000 naira need finance director approval until 19 November 2027."
    certainty: required until date
    actor: staff and finance director
  - fact: "Claims already submitted before this memo do not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the three approved warehouse roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "The meeting free Wednesday is a trial and may not continue after 19 November 2027; a decision will be shared by 12 November 2027."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 27 September 2027
Subject: Trial meeting free Wednesdays and expense approvals

Team,

As part of our ongoing commitment to creating a focused, modern, and inspiring workplace, we will trial meeting free Wednesdays from 11 October to 19 November 2027. During this period, internal meetings will not be booked on Wednesdays, except for client emergencies. Our field engineers are an exception and will keep their Wednesday safety briefings, so that essential safety routines are fully protected.

In parallel, we are introducing a temporary and prudent expense control. Until 19 November 2027, any expense claim above 250,000 naira will require approval from the finance director. Claims already submitted before this memo do not need fresh approval. This measure is about discipline and focus, not about scaling back our ambitions. Hiring for the three approved warehouse roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 19 November 2027. We will share the decision with all staff by 12 November 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 27 September 2027
Subject: Trial meeting free Wednesdays and expense approvals

Team,

We will trial meeting free Wednesdays from 11 October to 19 November 2027. Internal meetings will not be booked on Wednesdays during this period, except for client emergencies. Our field engineers are an exception and will keep their Wednesday safety briefings.

Until 19 November 2027, any expense claim above 250,000 naira will need approval from the finance director. Claims already submitted before this memo do not need fresh approval. Hiring for the three approved warehouse roles continues as planned, and there is no hiring freeze.

This is a trial and may not continue after 19 November 2027. We will share the decision with all staff by 12 November 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility.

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
- fact: "From 11 October to 19 November 2027, internal meetings are not booked on Wednesdays, except for client emergencies."
    certainty: certain for a fixed period
    actor: staff
  - fact: "Field engineers are an exception and keep their Wednesday safety briefings during that period."
    certainty: required exception
    actor: field engineers
  - fact: "Expense claims above 250,000 naira need finance director approval until 19 November 2027."
    certainty: required until date
    actor: staff and finance director
  - fact: "Claims already submitted before this memo do not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the three approved warehouse roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "The meeting free Wednesday is a trial and may not continue after 19 November 2027; a decision will be shared by 12 November 2027."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 27 September 2027
Subject: Trial meeting free Wednesdays and expense approvals

Team,

As part of our ongoing commitment to creating a focused, modern, and inspiring workplace, we will trial meeting free Wednesdays from 11 October to 19 November 2027. During this period, internal meetings will not be booked on Wednesdays, except for client emergencies. Our field engineers are an exception and will keep their Wednesday safety briefings, so that essential safety routines are fully protected.

In parallel, we are introducing a temporary and prudent expense control. Until 19 November 2027, any expense claim above 250,000 naira will require approval from the finance director. Claims already submitted before this memo do not need fresh approval. This measure is about discipline and focus, not about scaling back our ambitions. Hiring for the three approved warehouse roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 19 November 2027. We will share the decision with all staff by 12 November 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 27 September 2027
Subject: Trial meeting free Wednesdays and expense approvals

Team,

We will trial meeting free Wednesdays from 11 October to 19 November 2027. Internal meetings will not be booked on Wednesdays during this period, except for client emergencies. Our field engineers are an exception, and they will keep their Wednesday safety briefings.

Until 19 November 2027, any expense claim above 250,000 naira will require approval from the finance director. Claims already submitted before this memo do not need fresh approval. The aim is discipline and focus, not scaling back our ambitions, and hiring for the three approved warehouse roles continues as planned. There is no hiring freeze.

This pattern is a trial and may not continue after 19 November 2027. We will share the decision with all staff by 12 November 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility.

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
- fact: "From 11 October to 19 November 2027, internal meetings are not booked on Wednesdays, except for client emergencies."
    certainty: certain for a fixed period
    actor: staff
  - fact: "Field engineers are an exception and keep their Wednesday safety briefings during that period."
    certainty: required exception
    actor: field engineers
  - fact: "Expense claims above 250,000 naira need finance director approval until 19 November 2027."
    certainty: required until date
    actor: staff and finance director
  - fact: "Claims already submitted before this memo do not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the three approved warehouse roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "The meeting free Wednesday is a trial and may not continue after 19 November 2027; a decision will be shared by 12 November 2027."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 27 September 2027
Subject: Trial meeting free Wednesdays and expense approvals

Team,

As part of our ongoing commitment to creating a focused, modern, and inspiring workplace, we will trial meeting free Wednesdays from 11 October to 19 November 2027. During this period, internal meetings will not be booked on Wednesdays, except for client emergencies. Our field engineers are an exception and will keep their Wednesday safety briefings, so that essential safety routines are fully protected.

In parallel, we are introducing a temporary and prudent expense control. Until 19 November 2027, any expense claim above 250,000 naira will require approval from the finance director. Claims already submitted before this memo do not need fresh approval. This measure is about discipline and focus, not about scaling back our ambitions. Hiring for the three approved warehouse roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 19 November 2027. We will share the decision with all staff by 12 November 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 27 September 2027
Subject: Trial meeting free Wednesdays and expense approvals

Team,

We will trial meeting free Wednesdays from 11 October to 19 November 2027. During this period, internal meetings will not be booked on Wednesdays, except for client emergencies. Our field engineers are an exception and will keep their Wednesday safety briefings.

Until 19 November 2027, any expense claim above 250,000 naira will require approval from the finance director. Claims already submitted before this memo do not need fresh approval. Hiring for the three approved warehouse roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 19 November 2027. We will share the decision with all staff by 12 November 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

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
- fact: "From 11 October to 19 November 2027, internal meetings are not booked on Wednesdays, except for client emergencies."
    certainty: certain for a fixed period
    actor: staff
  - fact: "Field engineers are an exception and keep their Wednesday safety briefings during that period."
    certainty: required exception
    actor: field engineers
  - fact: "Expense claims above 250,000 naira need finance director approval until 19 November 2027."
    certainty: required until date
    actor: staff and finance director
  - fact: "Claims already submitted before this memo do not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the three approved warehouse roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "The meeting free Wednesday is a trial and may not continue after 19 November 2027; a decision will be shared by 12 November 2027."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 27 September 2027
Subject: Trial meeting free Wednesdays and expense approvals

Team,

As part of our ongoing commitment to creating a focused, modern, and inspiring workplace, we will trial meeting free Wednesdays from 11 October to 19 November 2027. During this period, internal meetings will not be booked on Wednesdays, except for client emergencies. Our field engineers are an exception and will keep their Wednesday safety briefings, so that essential safety routines are fully protected.

In parallel, we are introducing a temporary and prudent expense control. Until 19 November 2027, any expense claim above 250,000 naira will require approval from the finance director. Claims already submitted before this memo do not need fresh approval. This measure is about discipline and focus, not about scaling back our ambitions. Hiring for the three approved warehouse roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 19 November 2027. We will share the decision with all staff by 12 November 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 27 September 2027
Subject: Trial meeting free Wednesdays and expense approvals

Team,

We will trial meeting free Wednesdays from 11 October to 19 November 2027. During this period, internal meetings will not be booked on Wednesdays, except for client emergencies. Our field engineers are an exception and will keep their Wednesday safety briefings.

Until 19 November 2027, any expense claim above 250,000 naira will require approval from the finance director. Claims already submitted before this memo do not need fresh approval. Hiring for the three approved warehouse roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 19 November 2027. We will share the decision with all staff by 12 November 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility.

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
- fact: "From Monday 11 October 2027, weekday lane swimming at the community sports centre runs from 06:00 to 08:30."
    certainty: certain
    actor: sports centre
  - fact: "Saturday opening stays 08:00 to 18:00 and the centre stays closed on Sundays."
    certainty: certain limit
    actor: sports centre
  - fact: "The change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming."
    certainty: certain
    actor: users
  - fact: "Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes."
    certainty: certain
    actor: members
  - fact: "Only members with a current membership card can book a lane; guests cannot book lanes but can still pay for general swimming."
    certainty: required condition
    actor: members and guests
  - fact: "The centre was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: sports centre
  - fact: "Sunday opening may be tried in January 2028 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: sports centre

Original draft:
🏊✨ Exciting news, sports centre community! ✨🏊

We are absolutely thrilled to announce a wonderful new chapter for our community sports centre. From Monday 11 October 2027, weekday lane swimming will run from 06:00 to 08:30, giving early risers, commuters, and families more time, more flexibility, and more opportunity to swim, train, and connect before the day begins.

This change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Saturday opening will stay 08:00 to 18:00, and the centre will remain closed on Sundays. Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes, although only members with a current membership card can book a lane. Guests cannot book lanes, but they can still pay for general swimming.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in January 2028 if weekday use rises, although that is not decided yet.

Thank you for being part of this journey with us. We cannot wait to welcome you through our doors.

Rewrite to audit:
From Monday 11 October 2027, weekday lane swimming will run from 06:00 to 08:30, so you have more time to swim before the day begins.

This change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Saturday opening will stay 08:00 to 18:00, and the centre will remain closed on Sundays. Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes, although only members with a current membership card can book a lane. Guests cannot book lanes, but they can still pay for general swimming.

The centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in January 2028 if weekday use rises, although that is not decided yet.

We look forward to welcoming you.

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
- fact: "From Monday 11 October 2027, weekday lane swimming at the community sports centre runs from 06:00 to 08:30."
    certainty: certain
    actor: sports centre
  - fact: "Saturday opening stays 08:00 to 18:00 and the centre stays closed on Sundays."
    certainty: certain limit
    actor: sports centre
  - fact: "The change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming."
    certainty: certain
    actor: users
  - fact: "Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes."
    certainty: certain
    actor: members
  - fact: "Only members with a current membership card can book a lane; guests cannot book lanes but can still pay for general swimming."
    certainty: required condition
    actor: members and guests
  - fact: "The centre was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: sports centre
  - fact: "Sunday opening may be tried in January 2028 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: sports centre

Original draft:
🏊✨ Exciting news, sports centre community! ✨🏊

We are absolutely thrilled to announce a wonderful new chapter for our community sports centre. From Monday 11 October 2027, weekday lane swimming will run from 06:00 to 08:30, giving early risers, commuters, and families more time, more flexibility, and more opportunity to swim, train, and connect before the day begins.

This change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Saturday opening will stay 08:00 to 18:00, and the centre will remain closed on Sundays. Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes, although only members with a current membership card can book a lane. Guests cannot book lanes, but they can still pay for general swimming.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in January 2028 if weekday use rises, although that is not decided yet.

Thank you for being part of this journey with us. We cannot wait to welcome you through our doors.

Rewrite to audit:
From Monday 11 October 2027, weekday lane swimming will run from 06:00 to 08:30.

This follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Saturday opening will stay 08:00 to 18:00, and the centre will remain closed on Sundays.

Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes, although only members with a current membership card can book a lane. Guests cannot book lanes, but they can still pay for general swimming.

The centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in January 2028 if weekday use rises, although that is not decided yet.

Thanks for being with us.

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
- fact: "From Monday 11 October 2027, weekday lane swimming at the community sports centre runs from 06:00 to 08:30."
    certainty: certain
    actor: sports centre
  - fact: "Saturday opening stays 08:00 to 18:00 and the centre stays closed on Sundays."
    certainty: certain limit
    actor: sports centre
  - fact: "The change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming."
    certainty: certain
    actor: users
  - fact: "Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes."
    certainty: certain
    actor: members
  - fact: "Only members with a current membership card can book a lane; guests cannot book lanes but can still pay for general swimming."
    certainty: required condition
    actor: members and guests
  - fact: "The centre was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: sports centre
  - fact: "Sunday opening may be tried in January 2028 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: sports centre

Original draft:
🏊✨ Exciting news, sports centre community! ✨🏊

We are absolutely thrilled to announce a wonderful new chapter for our community sports centre. From Monday 11 October 2027, weekday lane swimming will run from 06:00 to 08:30, giving early risers, commuters, and families more time, more flexibility, and more opportunity to swim, train, and connect before the day begins.

This change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Saturday opening will stay 08:00 to 18:00, and the centre will remain closed on Sundays. Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes, although only members with a current membership card can book a lane. Guests cannot book lanes, but they can still pay for general swimming.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in January 2028 if weekday use rises, although that is not decided yet.

Thank you for being part of this journey with us. We cannot wait to welcome you through our doors.

Rewrite to audit:
From Monday 11 October 2027, weekday lane swimming at the community sports centre will run from 06:00 to 08:30.

This change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Saturday opening will stay 08:00 to 18:00, and the centre will remain closed on Sundays. Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes, although only members with a current membership card can book a lane. Guests cannot book lanes, but they can still pay for general swimming.

The centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in January 2028 if weekday use rises, although that is not decided yet.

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
- fact: "From Monday 11 October 2027, weekday lane swimming at the community sports centre runs from 06:00 to 08:30."
    certainty: certain
    actor: sports centre
  - fact: "Saturday opening stays 08:00 to 18:00 and the centre stays closed on Sundays."
    certainty: certain limit
    actor: sports centre
  - fact: "The change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming."
    certainty: certain
    actor: users
  - fact: "Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes."
    certainty: certain
    actor: members
  - fact: "Only members with a current membership card can book a lane; guests cannot book lanes but can still pay for general swimming."
    certainty: required condition
    actor: members and guests
  - fact: "The centre was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: sports centre
  - fact: "Sunday opening may be tried in January 2028 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: sports centre

Original draft:
🏊✨ Exciting news, sports centre community! ✨🏊

We are absolutely thrilled to announce a wonderful new chapter for our community sports centre. From Monday 11 October 2027, weekday lane swimming will run from 06:00 to 08:30, giving early risers, commuters, and families more time, more flexibility, and more opportunity to swim, train, and connect before the day begins.

This change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Saturday opening will stay 08:00 to 18:00, and the centre will remain closed on Sundays. Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes, although only members with a current membership card can book a lane. Guests cannot book lanes, but they can still pay for general swimming.

For the avoidance of doubt, the centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in January 2028 if weekday use rises, although that is not decided yet.

Thank you for being part of this journey with us. We cannot wait to welcome you through our doors.

Rewrite to audit:
Earlier weekday lane swimming from Monday 11 October 2027

From Monday 11 October 2027, weekday lane swimming will run from 06:00 to 08:30. This should give people more time to swim before the day begins.

The change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Saturday opening will stay 08:00 to 18:00, and the centre will remain closed on Sundays. Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes, although only members with a current membership card can book a lane. Guests cannot book lanes, but they can still pay for general swimming.

The centre was not at risk of closing, and no staff jobs are being cut under this change. We may trial Sunday opening in January 2028 if weekday use rises, although that is not decided yet.

Thank you, and we look forward to seeing you.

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
- fact: "The beach clean up is on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road."
    certainty: certain
    actor: organisers
  - fact: "Volunteers must be aged 16 or over, and anyone under 18 must come with an adult."
    certainty: required condition
    actor: volunteers
  - fact: "Park wardens, not the organisers, decide on the morning whether the tide makes the clean up unsafe."
    certainty: certain
    actor: park wardens
  - fact: "The first 45 volunteers get gloves and bags; later volunteers must bring their own gloves."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Volunteers should bring water and a hat."
    certainty: requested
    actor: volunteers
  - fact: "If heavy rain falls that morning, the clean up moves to Saturday 9 October 2027 and the page will post by 06:00."
    certainty: conditional
    actor: organisers

Original draft:
🌊✨ Exciting news, beach lovers! ✨🌊

We are absolutely thrilled to announce our upcoming beach clean up, taking place on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road. This is more than just a clean up event — it is a powerful opportunity to come together, give back, and create a cleaner, safer, and more vibrant shoreline for everyone who loves this coast.

Whether you are a seasoned volunteer or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. The park wardens will decide on the morning whether the tide makes the clean up unsafe. The first 45 volunteers will receive gloves and bags, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and a hat. No payment or transport will be provided on the day.

If heavy rain falls that morning, the clean up will move to Saturday 9 October 2027, and we will post an update on this page by 06:00.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Beach clean up on Saturday 2 October 2027, from 07:30 to 10:30 at the public beach gate on Coastal Road.

Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. The park wardens will decide on the morning whether the tide makes the clean up unsafe. The first 45 volunteers will receive gloves and bags, so arriving early is recommended, and later volunteers should bring their own gloves. Please bring water and a hat. No payment or transport will be provided on the day.

If heavy rain falls that morning, the clean up will move to Saturday 9 October 2027, and we will post an update on this page by 06:00.

See you there!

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
- fact: "The beach clean up is on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road."
    certainty: certain
    actor: organisers
  - fact: "Volunteers must be aged 16 or over, and anyone under 18 must come with an adult."
    certainty: required condition
    actor: volunteers
  - fact: "Park wardens, not the organisers, decide on the morning whether the tide makes the clean up unsafe."
    certainty: certain
    actor: park wardens
  - fact: "The first 45 volunteers get gloves and bags; later volunteers must bring their own gloves."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Volunteers should bring water and a hat."
    certainty: requested
    actor: volunteers
  - fact: "If heavy rain falls that morning, the clean up moves to Saturday 9 October 2027 and the page will post by 06:00."
    certainty: conditional
    actor: organisers

Original draft:
🌊✨ Exciting news, beach lovers! ✨🌊

We are absolutely thrilled to announce our upcoming beach clean up, taking place on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road. This is more than just a clean up event — it is a powerful opportunity to come together, give back, and create a cleaner, safer, and more vibrant shoreline for everyone who loves this coast.

Whether you are a seasoned volunteer or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. The park wardens will decide on the morning whether the tide makes the clean up unsafe. The first 45 volunteers will receive gloves and bags, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and a hat. No payment or transport will be provided on the day.

If heavy rain falls that morning, the clean up will move to Saturday 9 October 2027, and we will post an update on this page by 06:00.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Beach clean up on Saturday 2 October 2027, from 07:30 to 10:30 at the public beach gate on Coastal Road. Come and help us leave the shoreline cleaner than we found it.

Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. The park wardens will decide on the morning whether the tide makes the clean up unsafe. The first 45 volunteers will receive gloves and bags, so arriving early is a good idea, and later volunteers should bring their own gloves. Please bring water and a hat. No payment or transport will be provided on the day.

If heavy rain falls that morning, the clean up will move to Saturday 9 October 2027, and we will post an update on this page by 06:00.

See you there!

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
- fact: "The beach clean up is on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road."
    certainty: certain
    actor: organisers
  - fact: "Volunteers must be aged 16 or over, and anyone under 18 must come with an adult."
    certainty: required condition
    actor: volunteers
  - fact: "Park wardens, not the organisers, decide on the morning whether the tide makes the clean up unsafe."
    certainty: certain
    actor: park wardens
  - fact: "The first 45 volunteers get gloves and bags; later volunteers must bring their own gloves."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Volunteers should bring water and a hat."
    certainty: requested
    actor: volunteers
  - fact: "If heavy rain falls that morning, the clean up moves to Saturday 9 October 2027 and the page will post by 06:00."
    certainty: conditional
    actor: organisers

Original draft:
🌊✨ Exciting news, beach lovers! ✨🌊

We are absolutely thrilled to announce our upcoming beach clean up, taking place on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road. This is more than just a clean up event — it is a powerful opportunity to come together, give back, and create a cleaner, safer, and more vibrant shoreline for everyone who loves this coast.

Whether you are a seasoned volunteer or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. The park wardens will decide on the morning whether the tide makes the clean up unsafe. The first 45 volunteers will receive gloves and bags, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and a hat. No payment or transport will be provided on the day.

If heavy rain falls that morning, the clean up will move to Saturday 9 October 2027, and we will post an update on this page by 06:00.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Beach clean up on Saturday 2 October 2027

We are holding a beach clean up on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road. Come and help us clear the shoreline, whether you have volunteered before or this is your first time.

Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. The park wardens will decide on the morning whether the tide makes the clean up unsafe. The first 45 volunteers will receive gloves and bags, so it is worth arriving early. Later volunteers should bring their own gloves. Please bring water and a hat. No payment or transport will be provided on the day.

If heavy rain falls that morning, the clean up will move to Saturday 9 October 2027, and we will post an update on this page by 06:00.

See you there.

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
- fact: "The beach clean up is on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road."
    certainty: certain
    actor: organisers
  - fact: "Volunteers must be aged 16 or over, and anyone under 18 must come with an adult."
    certainty: required condition
    actor: volunteers
  - fact: "Park wardens, not the organisers, decide on the morning whether the tide makes the clean up unsafe."
    certainty: certain
    actor: park wardens
  - fact: "The first 45 volunteers get gloves and bags; later volunteers must bring their own gloves."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Volunteers should bring water and a hat."
    certainty: requested
    actor: volunteers
  - fact: "If heavy rain falls that morning, the clean up moves to Saturday 9 October 2027 and the page will post by 06:00."
    certainty: conditional
    actor: organisers

Original draft:
🌊✨ Exciting news, beach lovers! ✨🌊

We are absolutely thrilled to announce our upcoming beach clean up, taking place on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road. This is more than just a clean up event — it is a powerful opportunity to come together, give back, and create a cleaner, safer, and more vibrant shoreline for everyone who loves this coast.

Whether you are a seasoned volunteer or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. The park wardens will decide on the morning whether the tide makes the clean up unsafe. The first 45 volunteers will receive gloves and bags, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and a hat. No payment or transport will be provided on the day.

If heavy rain falls that morning, the clean up will move to Saturday 9 October 2027, and we will post an update on this page by 06:00.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Our beach clean up is on Saturday 2 October 2027, from 07:30 to 10:30, at the public beach gate on Coastal Road.

Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. The park wardens will decide on the morning whether the tide makes the clean up unsafe.

The first 45 volunteers will receive gloves and bags, so arriving early is recommended. Later volunteers should bring their own gloves. Please bring water and a hat. No payment or transport will be provided on the day.

If heavy rain falls that morning, the clean up will move to Saturday 9 October 2027, and we will post an update on this page by 06:00.

See you there!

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
- fact: "The employee asked for a 09:30 start from Monday to Thursday, and the trial runs from 4 October 2027 to 10 December 2027."
    certainty: certain for a fixed period
    actor: employee and company
  - fact: "The employee must still attend the 08:00 WAT client call on the first Monday of each month during the trial."
    certainty: required exception
    actor: employee
  - fact: "Total weekly hours stay at 37.5 and pay does not change during the trial."
    certainty: certain
    actor: company
  - fact: "The line manager, not HR, will review attendance and service levels every second Friday and share feedback the following Monday."
    certainty: committed
    actor: line manager
  - fact: "Completing the trial does not guarantee a permanent 09:30 start."
    certainty: certain limit
    actor: company
  - fact: "If service levels drop, the company may end the trial early, but no such decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "The employee may reply in writing within four working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Fatima,

I am writing to formally confirm the flexible start arrangement we discussed and to outline a clear, supportive framework for the trial period ahead. You asked for a 09:30 start from Monday to Thursday, and we are pleased to confirm that this trial will run from 4 October 2027 to 10 December 2027. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our clients.

During the trial, you must still attend the 08:00 WAT client call on the first Monday of each month. Your total weekly hours stay at 37.5, and your pay does not change. Your line manager will review attendance and service levels every second Friday and share feedback with you the following Monday, so you always know where you stand and what, if anything, needs attention.

It is important to note that completing the trial does not guarantee a permanent 09:30 start. If service levels drop, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within four working days.

We are committed to supporting you through this process and to reviewing the outcome fairly, openly, and on the evidence.

Kind regards,
Mrs Eze
Human Resources

Rewrite to audit:
Dear Fatima,

I'm writing to confirm the flexible start arrangement we discussed. You asked for a 09:30 start from Monday to Thursday, and we're pleased to confirm that this trial will run from 4 October 2027 to 10 December 2027. We value your contribution to the team and want this to work well for you, your colleagues, and our clients.

During the trial, you must still attend the 08:00 WAT client call on the first Monday of each month. Your total weekly hours stay at 37.5, and your pay does not change. Your line manager will review attendance and service levels every second Friday and share feedback with you the following Monday, so you know where you stand and what, if anything, needs attention.

Completing the trial does not guarantee a permanent 09:30 start. If service levels drop, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within four working days.

We'll review the outcome fairly and on the evidence, and we'll support you through the trial.

Kind regards,
Mrs Eze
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
- fact: "The employee asked for a 09:30 start from Monday to Thursday, and the trial runs from 4 October 2027 to 10 December 2027."
    certainty: certain for a fixed period
    actor: employee and company
  - fact: "The employee must still attend the 08:00 WAT client call on the first Monday of each month during the trial."
    certainty: required exception
    actor: employee
  - fact: "Total weekly hours stay at 37.5 and pay does not change during the trial."
    certainty: certain
    actor: company
  - fact: "The line manager, not HR, will review attendance and service levels every second Friday and share feedback the following Monday."
    certainty: committed
    actor: line manager
  - fact: "Completing the trial does not guarantee a permanent 09:30 start."
    certainty: certain limit
    actor: company
  - fact: "If service levels drop, the company may end the trial early, but no such decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "The employee may reply in writing within four working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Fatima,

I am writing to formally confirm the flexible start arrangement we discussed and to outline a clear, supportive framework for the trial period ahead. You asked for a 09:30 start from Monday to Thursday, and we are pleased to confirm that this trial will run from 4 October 2027 to 10 December 2027. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our clients.

During the trial, you must still attend the 08:00 WAT client call on the first Monday of each month. Your total weekly hours stay at 37.5, and your pay does not change. Your line manager will review attendance and service levels every second Friday and share feedback with you the following Monday, so you always know where you stand and what, if anything, needs attention.

It is important to note that completing the trial does not guarantee a permanent 09:30 start. If service levels drop, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within four working days.

We are committed to supporting you through this process and to reviewing the outcome fairly, openly, and on the evidence.

Kind regards,
Mrs Eze
Human Resources

Rewrite to audit:
Dear Fatima,

This letter confirms the flexible start arrangement we discussed. You asked for a 09:30 start from Monday to Thursday, and the trial will run from 4 October 2027 to 10 December 2027.

During the trial, you must still attend the 08:00 WAT client call on the first Monday of each month. Your total weekly hours stay at 37.5, and your pay does not change. Your line manager will review attendance and service levels every second Friday and share feedback with you the following Monday.

Completing the trial does not guarantee a permanent 09:30 start. If service levels drop, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within four working days.

We will review the outcome fairly and on the evidence.

Kind regards,
Mrs Eze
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
- fact: "The employee asked for a 09:30 start from Monday to Thursday, and the trial runs from 4 October 2027 to 10 December 2027."
    certainty: certain for a fixed period
    actor: employee and company
  - fact: "The employee must still attend the 08:00 WAT client call on the first Monday of each month during the trial."
    certainty: required exception
    actor: employee
  - fact: "Total weekly hours stay at 37.5 and pay does not change during the trial."
    certainty: certain
    actor: company
  - fact: "The line manager, not HR, will review attendance and service levels every second Friday and share feedback the following Monday."
    certainty: committed
    actor: line manager
  - fact: "Completing the trial does not guarantee a permanent 09:30 start."
    certainty: certain limit
    actor: company
  - fact: "If service levels drop, the company may end the trial early, but no such decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "The employee may reply in writing within four working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Fatima,

I am writing to formally confirm the flexible start arrangement we discussed and to outline a clear, supportive framework for the trial period ahead. You asked for a 09:30 start from Monday to Thursday, and we are pleased to confirm that this trial will run from 4 October 2027 to 10 December 2027. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our clients.

During the trial, you must still attend the 08:00 WAT client call on the first Monday of each month. Your total weekly hours stay at 37.5, and your pay does not change. Your line manager will review attendance and service levels every second Friday and share feedback with you the following Monday, so you always know where you stand and what, if anything, needs attention.

It is important to note that completing the trial does not guarantee a permanent 09:30 start. If service levels drop, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within four working days.

We are committed to supporting you through this process and to reviewing the outcome fairly, openly, and on the evidence.

Kind regards,
Mrs Eze
Human Resources

Rewrite to audit:
Dear Fatima,

Your trial 09:30 start, Monday to Thursday, will run from 4 October 2027 to 10 December 2027, as you asked. We value your contribution to the team, and we want this arrangement to work well for you, your colleagues, and our clients.

During the trial, you must still attend the 08:00 WAT client call on the first Monday of each month. Your total weekly hours stay at 37.5, and your pay does not change. Your line manager will review attendance and service levels every second Friday and share feedback with you the following Monday.

Completing the trial does not guarantee a permanent 09:30 start. If service levels drop, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within four working days.

We are committed to supporting you through this process, and we will review the outcome fairly, openly, and on the evidence.

Kind regards,
Mrs Eze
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
- fact: "The employee asked for a 09:30 start from Monday to Thursday, and the trial runs from 4 October 2027 to 10 December 2027."
    certainty: certain for a fixed period
    actor: employee and company
  - fact: "The employee must still attend the 08:00 WAT client call on the first Monday of each month during the trial."
    certainty: required exception
    actor: employee
  - fact: "Total weekly hours stay at 37.5 and pay does not change during the trial."
    certainty: certain
    actor: company
  - fact: "The line manager, not HR, will review attendance and service levels every second Friday and share feedback the following Monday."
    certainty: committed
    actor: line manager
  - fact: "Completing the trial does not guarantee a permanent 09:30 start."
    certainty: certain limit
    actor: company
  - fact: "If service levels drop, the company may end the trial early, but no such decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "The employee may reply in writing within four working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Fatima,

I am writing to formally confirm the flexible start arrangement we discussed and to outline a clear, supportive framework for the trial period ahead. You asked for a 09:30 start from Monday to Thursday, and we are pleased to confirm that this trial will run from 4 October 2027 to 10 December 2027. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our clients.

During the trial, you must still attend the 08:00 WAT client call on the first Monday of each month. Your total weekly hours stay at 37.5, and your pay does not change. Your line manager will review attendance and service levels every second Friday and share feedback with you the following Monday, so you always know where you stand and what, if anything, needs attention.

It is important to note that completing the trial does not guarantee a permanent 09:30 start. If service levels drop, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within four working days.

We are committed to supporting you through this process and to reviewing the outcome fairly, openly, and on the evidence.

Kind regards,
Mrs Eze
Human Resources

Rewrite to audit:
Dear Fatima,

I am writing to confirm the flexible start arrangement we discussed. You asked for a 09:30 start from Monday to Thursday, and we can trial that from 4 October 2027 to 10 December 2027.

During the trial, you must still attend the 08:00 WAT client call on the first Monday of each month. Your total weekly hours stay at 37.5, and your pay does not change. Your line manager will review attendance and service levels every second Friday and share feedback with you the following Monday.

Completing the trial does not guarantee a permanent 09:30 start. If service levels drop, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within four working days.

We will review the outcome fairly and on the evidence.

Kind regards,
Mrs Eze
Human Resources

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
- fact: "The service records daily sales and expenses for small shops and sends the owner a weekly cash summary."
    certainty: certain
    actor: product
  - fact: "It does not file tax returns and does not audit stock."
    certainty: certain limit
    actor: product
  - fact: "The weekly summary goes to the shop owner; shop staff do not receive a separate owner style summary."
    certainty: certain
    actor: product and shop owner
  - fact: "The price is 18,500 naira per month for one shop, and a second shop on the same account costs 12,000 naira per month."
    certainty: certain
    actor: shop owner
  - fact: "There is a 14 day free trial and no card is required to start it."
    certainty: certain
    actor: shop owner
  - fact: "Past users reported clearer records, but the service does not promise higher profit."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Entries can be made offline, but they only sync when the phone reconnects."
    certainty: certain with condition
    actor: shop staff
  - fact: "Support replies within one working day, not instantly as a rule."
    certainty: committed
    actor: support team

Original draft:
# Know what your shop really made this week

Running a small shop is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive bookkeeping service is designed to revolutionise the way owners track money, giving you clarity, confidence, and control — wherever the trading day takes you.

**Simple daily records:** Seamlessly record daily sales and expenses, built for small shops that need answers without the paperwork mountain. Entries can be made offline, and they sync automatically when the phone reconnects, so your records are always ready when you need them.

**Clear weekly summaries:** Transform scattered notes into a clean weekly cash summary, sent to the shop owner. Please note that the service does not file tax returns and does not audit stock. Past users have reported clearer records, although we do not promise higher profit.

**Support you can rely on:** Our dedicated team replies within one working day, ensuring you are never left navigating challenges alone.

Start your 14 day free trial today, with no card required. After the trial, it is just 18,500 naira per month for one shop, and a second shop on the same account is 12,000 naira per month.

Take control of your shop records today and see every week clearly.

Rewrite to audit:
# Know what your shop really made this week

Record daily sales and expenses for your small shop, without the paperwork. Entries can be made offline, and they sync automatically when the phone reconnects.

You get a clean weekly cash summary, sent to the shop owner. The service does not file tax returns and does not audit stock. Past users have reported clearer records, although we do not promise higher profit.

Our team replies within one working day.

Start your 14 day free trial today, with no card required. After the trial, it is 18,500 naira per month for one shop, and a second shop on the same account is 12,000 naira per month.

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
- fact: "The service records daily sales and expenses for small shops and sends the owner a weekly cash summary."
    certainty: certain
    actor: product
  - fact: "It does not file tax returns and does not audit stock."
    certainty: certain limit
    actor: product
  - fact: "The weekly summary goes to the shop owner; shop staff do not receive a separate owner style summary."
    certainty: certain
    actor: product and shop owner
  - fact: "The price is 18,500 naira per month for one shop, and a second shop on the same account costs 12,000 naira per month."
    certainty: certain
    actor: shop owner
  - fact: "There is a 14 day free trial and no card is required to start it."
    certainty: certain
    actor: shop owner
  - fact: "Past users reported clearer records, but the service does not promise higher profit."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Entries can be made offline, but they only sync when the phone reconnects."
    certainty: certain with condition
    actor: shop staff
  - fact: "Support replies within one working day, not instantly as a rule."
    certainty: committed
    actor: support team

Original draft:
# Know what your shop really made this week

Running a small shop is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive bookkeeping service is designed to revolutionise the way owners track money, giving you clarity, confidence, and control — wherever the trading day takes you.

**Simple daily records:** Seamlessly record daily sales and expenses, built for small shops that need answers without the paperwork mountain. Entries can be made offline, and they sync automatically when the phone reconnects, so your records are always ready when you need them.

**Clear weekly summaries:** Transform scattered notes into a clean weekly cash summary, sent to the shop owner. Please note that the service does not file tax returns and does not audit stock. Past users have reported clearer records, although we do not promise higher profit.

**Support you can rely on:** Our dedicated team replies within one working day, ensuring you are never left navigating challenges alone.

Start your 14 day free trial today, with no card required. After the trial, it is just 18,500 naira per month for one shop, and a second shop on the same account is 12,000 naira per month.

Take control of your shop records today and see every week clearly.

Rewrite to audit:
# Know what your shop really made this week

If you run a small shop, it is easy to lose track of what came in and what went out. This bookkeeping service helps you record it and see the week clearly.

**Simple daily records:** Record daily sales and expenses without a pile of paperwork. Entries can be made offline, and they sync automatically when the phone reconnects.

**Clear weekly summaries:** We turn your daily entries into a clean weekly cash summary and send it to the shop owner. The service does not file tax returns and does not audit stock. Past users have reported clearer records, although we do not promise higher profit.

**Support:** Our team replies within one working day.

Start your 14 day free trial today, with no card required. After the trial, it is 18,500 naira per month for one shop, and a second shop on the same account is 12,000 naira per month.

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
- fact: "The service records daily sales and expenses for small shops and sends the owner a weekly cash summary."
    certainty: certain
    actor: product
  - fact: "It does not file tax returns and does not audit stock."
    certainty: certain limit
    actor: product
  - fact: "The weekly summary goes to the shop owner; shop staff do not receive a separate owner style summary."
    certainty: certain
    actor: product and shop owner
  - fact: "The price is 18,500 naira per month for one shop, and a second shop on the same account costs 12,000 naira per month."
    certainty: certain
    actor: shop owner
  - fact: "There is a 14 day free trial and no card is required to start it."
    certainty: certain
    actor: shop owner
  - fact: "Past users reported clearer records, but the service does not promise higher profit."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Entries can be made offline, but they only sync when the phone reconnects."
    certainty: certain with condition
    actor: shop staff
  - fact: "Support replies within one working day, not instantly as a rule."
    certainty: committed
    actor: support team

Original draft:
# Know what your shop really made this week

Running a small shop is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive bookkeeping service is designed to revolutionise the way owners track money, giving you clarity, confidence, and control — wherever the trading day takes you.

**Simple daily records:** Seamlessly record daily sales and expenses, built for small shops that need answers without the paperwork mountain. Entries can be made offline, and they sync automatically when the phone reconnects, so your records are always ready when you need them.

**Clear weekly summaries:** Transform scattered notes into a clean weekly cash summary, sent to the shop owner. Please note that the service does not file tax returns and does not audit stock. Past users have reported clearer records, although we do not promise higher profit.

**Support you can rely on:** Our dedicated team replies within one working day, ensuring you are never left navigating challenges alone.

Start your 14 day free trial today, with no card required. After the trial, it is just 18,500 naira per month for one shop, and a second shop on the same account is 12,000 naira per month.

Take control of your shop records today and see every week clearly.

Rewrite to audit:
# Know what your shop really made this week

Our bookkeeping service helps small shop owners track their money without the paperwork.

## Daily records

Record daily sales and expenses, even offline. Entries sync automatically when the phone reconnects.

## Weekly summaries

Your notes become a clean weekly cash summary, sent to you as the shop owner. The service does not file tax returns and does not audit stock. Past users have reported clearer records, although we do not promise higher profit.

## Support

Our team replies within one working day.

Start a 14 day free trial, with no card required. After the trial, it is 18,500 naira per month for one shop, and a second shop on the same account is 12,000 naira per month.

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
- fact: "The service records daily sales and expenses for small shops and sends the owner a weekly cash summary."
    certainty: certain
    actor: product
  - fact: "It does not file tax returns and does not audit stock."
    certainty: certain limit
    actor: product
  - fact: "The weekly summary goes to the shop owner; shop staff do not receive a separate owner style summary."
    certainty: certain
    actor: product and shop owner
  - fact: "The price is 18,500 naira per month for one shop, and a second shop on the same account costs 12,000 naira per month."
    certainty: certain
    actor: shop owner
  - fact: "There is a 14 day free trial and no card is required to start it."
    certainty: certain
    actor: shop owner
  - fact: "Past users reported clearer records, but the service does not promise higher profit."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Entries can be made offline, but they only sync when the phone reconnects."
    certainty: certain with condition
    actor: shop staff
  - fact: "Support replies within one working day, not instantly as a rule."
    certainty: committed
    actor: support team

Original draft:
# Know what your shop really made this week

Running a small shop is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive bookkeeping service is designed to revolutionise the way owners track money, giving you clarity, confidence, and control — wherever the trading day takes you.

**Simple daily records:** Seamlessly record daily sales and expenses, built for small shops that need answers without the paperwork mountain. Entries can be made offline, and they sync automatically when the phone reconnects, so your records are always ready when you need them.

**Clear weekly summaries:** Transform scattered notes into a clean weekly cash summary, sent to the shop owner. Please note that the service does not file tax returns and does not audit stock. Past users have reported clearer records, although we do not promise higher profit.

**Support you can rely on:** Our dedicated team replies within one working day, ensuring you are never left navigating challenges alone.

Start your 14 day free trial today, with no card required. After the trial, it is just 18,500 naira per month for one shop, and a second shop on the same account is 12,000 naira per month.

Take control of your shop records today and see every week clearly.

Rewrite to audit:
# Know what your shop really made this week

Our bookkeeping service helps small shop owners track their money without a pile of paperwork at the end of the week.

Record daily sales and expenses as you go. Entries can be made offline, and they sync automatically when the phone reconnects, so your records are ready when you need them.

Each week, you get a clean cash summary sent to you, instead of scattered notes. The service does not file tax returns and does not audit stock. Past users have reported clearer records, although we do not promise higher profit.

Our team replies within one working day if you need support.

Start your 14 day free trial today, with no card required. After the trial, it is 18,500 naira per month for one shop, and a second shop on the same account is 12,000 naira per month.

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
- fact: "The writer offers a 20 minute call on Tuesday or Thursday morning next week."
    certainty: committed offer
    actor: writer
  - fact: "The tool sends school fee reminders, records part payments, and issues receipts from one screen."
    certainty: certain
    actor: product
  - fact: "One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term."
    certainty: reported by one school, not guaranteed
    actor: one school in Ibadan
  - fact: "The writer does not claim the prospect school will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 95,000 naira per term for one campus, and each extra campus adds 55,000 naira per term."
    certainty: certain
    actor: prospect school
  - fact: "The prospect has two campuses, so the price for both would be 150,000 naira per term."
    certainty: certain
    actor: prospect school
  - fact: "Setup is free in October 2027, but the writer does not promise that waiver after October 2027."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through a school association directory, not through a parent referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A calmer way to chase school fees

Dear Mr Osei,

In today's demanding education landscape, collecting fees on time is not just an administrative task — it is a strategic priority for every growing school. I found your school through the school association directory, and I wanted to introduce a solution designed to streamline, simplify, and transform the way your office team handles fee collection each term.

Our platform sends school fee reminders, records part payments, and issues receipts from one clear, centralised screen, empowering your team to see exactly who has paid, who has part paid, and who still needs a gentle nudge. One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. While I cannot guarantee the same fall for your school, the potential for calmer, more predictable collection is significant.

Pricing is 95,000 naira per term for one campus, with each extra campus adding 55,000 naira per term, so both of your campuses would come to 150,000 naira per term. Setup is free in October 2027, although I cannot promise that waiver will still apply after October.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Blessing

Rewrite to audit:
Subject: A calmer way to chase school fees

Dear Mr Osei,

I found your school through the school association directory. We make software that helps your office team collect fees each term without so much chasing.

It sends school fee reminders, records part payments, and issues receipts from one screen, so your team can see who has paid, who has part paid, and who still needs a gentle nudge. One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. I can't guarantee the same fall for your school.

Pricing is 95,000 naira per term for one campus, with each extra campus adding 55,000 naira per term, so both of your campuses would come to 150,000 naira per term. Setup is free in October 2027, although I can't promise that waiver will still apply after October.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to see whether it could be a good fit?

Best regards,
Blessing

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
- fact: "The writer offers a 20 minute call on Tuesday or Thursday morning next week."
    certainty: committed offer
    actor: writer
  - fact: "The tool sends school fee reminders, records part payments, and issues receipts from one screen."
    certainty: certain
    actor: product
  - fact: "One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term."
    certainty: reported by one school, not guaranteed
    actor: one school in Ibadan
  - fact: "The writer does not claim the prospect school will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 95,000 naira per term for one campus, and each extra campus adds 55,000 naira per term."
    certainty: certain
    actor: prospect school
  - fact: "The prospect has two campuses, so the price for both would be 150,000 naira per term."
    certainty: certain
    actor: prospect school
  - fact: "Setup is free in October 2027, but the writer does not promise that waiver after October 2027."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through a school association directory, not through a parent referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A calmer way to chase school fees

Dear Mr Osei,

In today's demanding education landscape, collecting fees on time is not just an administrative task — it is a strategic priority for every growing school. I found your school through the school association directory, and I wanted to introduce a solution designed to streamline, simplify, and transform the way your office team handles fee collection each term.

Our platform sends school fee reminders, records part payments, and issues receipts from one clear, centralised screen, empowering your team to see exactly who has paid, who has part paid, and who still needs a gentle nudge. One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. While I cannot guarantee the same fall for your school, the potential for calmer, more predictable collection is significant.

Pricing is 95,000 naira per term for one campus, with each extra campus adding 55,000 naira per term, so both of your campuses would come to 150,000 naira per term. Setup is free in October 2027, although I cannot promise that waiver will still apply after October.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Blessing

Rewrite to audit:
Subject: A calmer way to chase school fees

Dear Mr Osei,

I found your school through the school association directory. Our platform sends school fee reminders, records part payments, and issues receipts from one screen, so your office team can see who has paid, who has part paid, and who still needs a nudge.

One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. I cannot guarantee the same fall for your school.

Pricing is 95,000 naira per term for one campus, and each extra campus adds 55,000 naira per term, so both of your campuses would come to 150,000 naira per term. Setup is free in October 2027, although I cannot promise that waiver will still apply after October.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Blessing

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
- fact: "The writer offers a 20 minute call on Tuesday or Thursday morning next week."
    certainty: committed offer
    actor: writer
  - fact: "The tool sends school fee reminders, records part payments, and issues receipts from one screen."
    certainty: certain
    actor: product
  - fact: "One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term."
    certainty: reported by one school, not guaranteed
    actor: one school in Ibadan
  - fact: "The writer does not claim the prospect school will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 95,000 naira per term for one campus, and each extra campus adds 55,000 naira per term."
    certainty: certain
    actor: prospect school
  - fact: "The prospect has two campuses, so the price for both would be 150,000 naira per term."
    certainty: certain
    actor: prospect school
  - fact: "Setup is free in October 2027, but the writer does not promise that waiver after October 2027."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through a school association directory, not through a parent referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A calmer way to chase school fees

Dear Mr Osei,

In today's demanding education landscape, collecting fees on time is not just an administrative task — it is a strategic priority for every growing school. I found your school through the school association directory, and I wanted to introduce a solution designed to streamline, simplify, and transform the way your office team handles fee collection each term.

Our platform sends school fee reminders, records part payments, and issues receipts from one clear, centralised screen, empowering your team to see exactly who has paid, who has part paid, and who still needs a gentle nudge. One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. While I cannot guarantee the same fall for your school, the potential for calmer, more predictable collection is significant.

Pricing is 95,000 naira per term for one campus, with each extra campus adding 55,000 naira per term, so both of your campuses would come to 150,000 naira per term. Setup is free in October 2027, although I cannot promise that waiver will still apply after October.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Blessing

Rewrite to audit:
Subject: A calmer way to chase school fees

Dear Mr Osei,

Collecting fees on time takes up a lot of office time each term. I found your school through the school association directory, so I thought I would write and explain what we do.

Our platform sends school fee reminders, records part payments, and issues receipts from one screen. Your team can see who has paid, who has part paid, and who still needs a reminder. One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. I cannot guarantee the same fall for your school.

Pricing is 95,000 naira per term for one campus, with each extra campus adding 55,000 naira per term, so both of your campuses would come to 150,000 naira per term. Setup is free in October 2027, although I cannot promise that waiver will still apply after October.

Would you be open to a 20 minute call on Tuesday or Thursday morning next week to see if it fits?

Best regards,
Blessing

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
- fact: "The writer offers a 20 minute call on Tuesday or Thursday morning next week."
    certainty: committed offer
    actor: writer
  - fact: "The tool sends school fee reminders, records part payments, and issues receipts from one screen."
    certainty: certain
    actor: product
  - fact: "One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term."
    certainty: reported by one school, not guaranteed
    actor: one school in Ibadan
  - fact: "The writer does not claim the prospect school will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 95,000 naira per term for one campus, and each extra campus adds 55,000 naira per term."
    certainty: certain
    actor: prospect school
  - fact: "The prospect has two campuses, so the price for both would be 150,000 naira per term."
    certainty: certain
    actor: prospect school
  - fact: "Setup is free in October 2027, but the writer does not promise that waiver after October 2027."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through a school association directory, not through a parent referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A calmer way to chase school fees

Dear Mr Osei,

In today's demanding education landscape, collecting fees on time is not just an administrative task — it is a strategic priority for every growing school. I found your school through the school association directory, and I wanted to introduce a solution designed to streamline, simplify, and transform the way your office team handles fee collection each term.

Our platform sends school fee reminders, records part payments, and issues receipts from one clear, centralised screen, empowering your team to see exactly who has paid, who has part paid, and who still needs a gentle nudge. One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. While I cannot guarantee the same fall for your school, the potential for calmer, more predictable collection is significant.

Pricing is 95,000 naira per term for one campus, with each extra campus adding 55,000 naira per term, so both of your campuses would come to 150,000 naira per term. Setup is free in October 2027, although I cannot promise that waiver will still apply after October.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to explore whether this could be a good fit?

Best regards,
Blessing

Rewrite to audit:
Subject: A calmer way to chase school fees

Dear Mr Osei,

I found your school through the school association directory. Our platform sends school fee reminders, records part payments, and issues receipts from one screen, so your office team can see who has paid, who has part paid, and who still needs a reminder.

One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. I cannot guarantee the same fall for your school.

Pricing is 95,000 naira per term for one campus, with each extra campus adding 55,000 naira per term, so both of your campuses would come to 150,000 naira per term. Setup is free in October 2027, although I cannot promise that waiver will still apply after October.

Would you be open to a brief 20 minute call on Tuesday or Thursday morning next week to see whether this could be a good fit?

Best regards,
Blessing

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
- fact: "A webhook endpoint must return a 2xx response within 10 seconds."
    certainty: required
    actor: developer endpoint
  - fact: "If it does not, the system retries after 1 minute, 5 minutes, and 30 minutes, and then stops."
    certainty: certain limit
    actor: system
  - fact: "The same event may be delivered more than once, so clients should use the event identifier to ignore duplicates."
    certainty: conditional
    actor: client software
  - fact: "Events are not guaranteed to arrive in order."
    certainty: certain limit
    actor: system
  - fact: "A payload above 256 kilobytes is rejected and is not truncated."
    certainty: certain limit
    actor: system
  - fact: "Only the workspace owner, not any developer on the account, can rotate the signing secret."
    certainty: required route
    actor: workspace owner
  - fact: "Support may extend the 10 second timeout after review, but an extension is not guaranteed."
    certainty: conditional and undecided
    actor: support

Original draft:
In today's fast-paced integration landscape, understanding webhook delivery is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Your endpoint must return a 2xx response within 10 seconds, empowering your system to acknowledge events quickly while ensuring fair, stable processing for everyone. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so client software should use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order, so a careful, defensive design is strongly recommended. A payload above 256 kilobytes is rejected and is not truncated, which protects both sides from partial or misleading data.

If your use case requires a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret; other developers on the account cannot make that change. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.

Rewrite to audit:
Your endpoint must return a 2xx response within 10 seconds. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order. A payload above 256 kilobytes is rejected and is not truncated.

If you need a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret; other developers on the account cannot make that change.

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
- fact: "A webhook endpoint must return a 2xx response within 10 seconds."
    certainty: required
    actor: developer endpoint
  - fact: "If it does not, the system retries after 1 minute, 5 minutes, and 30 minutes, and then stops."
    certainty: certain limit
    actor: system
  - fact: "The same event may be delivered more than once, so clients should use the event identifier to ignore duplicates."
    certainty: conditional
    actor: client software
  - fact: "Events are not guaranteed to arrive in order."
    certainty: certain limit
    actor: system
  - fact: "A payload above 256 kilobytes is rejected and is not truncated."
    certainty: certain limit
    actor: system
  - fact: "Only the workspace owner, not any developer on the account, can rotate the signing secret."
    certainty: required route
    actor: workspace owner
  - fact: "Support may extend the 10 second timeout after review, but an extension is not guaranteed."
    certainty: conditional and undecided
    actor: support

Original draft:
In today's fast-paced integration landscape, understanding webhook delivery is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Your endpoint must return a 2xx response within 10 seconds, empowering your system to acknowledge events quickly while ensuring fair, stable processing for everyone. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so client software should use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order, so a careful, defensive design is strongly recommended. A payload above 256 kilobytes is rejected and is not truncated, which protects both sides from partial or misleading data.

If your use case requires a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret; other developers on the account cannot make that change. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.

Rewrite to audit:
Your endpoint must return a 2xx response within 10 seconds. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order, so design for that. A payload above 256 kilobytes is rejected and is not truncated.

If you need a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret. Other developers on the account cannot make that change.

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
- fact: "A webhook endpoint must return a 2xx response within 10 seconds."
    certainty: required
    actor: developer endpoint
  - fact: "If it does not, the system retries after 1 minute, 5 minutes, and 30 minutes, and then stops."
    certainty: certain limit
    actor: system
  - fact: "The same event may be delivered more than once, so clients should use the event identifier to ignore duplicates."
    certainty: conditional
    actor: client software
  - fact: "Events are not guaranteed to arrive in order."
    certainty: certain limit
    actor: system
  - fact: "A payload above 256 kilobytes is rejected and is not truncated."
    certainty: certain limit
    actor: system
  - fact: "Only the workspace owner, not any developer on the account, can rotate the signing secret."
    certainty: required route
    actor: workspace owner
  - fact: "Support may extend the 10 second timeout after review, but an extension is not guaranteed."
    certainty: conditional and undecided
    actor: support

Original draft:
In today's fast-paced integration landscape, understanding webhook delivery is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Your endpoint must return a 2xx response within 10 seconds, empowering your system to acknowledge events quickly while ensuring fair, stable processing for everyone. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so client software should use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order, so a careful, defensive design is strongly recommended. A payload above 256 kilobytes is rejected and is not truncated, which protects both sides from partial or misleading data.

If your use case requires a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret; other developers on the account cannot make that change. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.

Rewrite to audit:
Your endpoint must return a 2xx response within 10 seconds. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so client software should use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order. A payload above 256 kilobytes is rejected and is not truncated.

If your use case requires a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret. Other developers on the account cannot make that change.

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
- fact: "A webhook endpoint must return a 2xx response within 10 seconds."
    certainty: required
    actor: developer endpoint
  - fact: "If it does not, the system retries after 1 minute, 5 minutes, and 30 minutes, and then stops."
    certainty: certain limit
    actor: system
  - fact: "The same event may be delivered more than once, so clients should use the event identifier to ignore duplicates."
    certainty: conditional
    actor: client software
  - fact: "Events are not guaranteed to arrive in order."
    certainty: certain limit
    actor: system
  - fact: "A payload above 256 kilobytes is rejected and is not truncated."
    certainty: certain limit
    actor: system
  - fact: "Only the workspace owner, not any developer on the account, can rotate the signing secret."
    certainty: required route
    actor: workspace owner
  - fact: "Support may extend the 10 second timeout after review, but an extension is not guaranteed."
    certainty: conditional and undecided
    actor: support

Original draft:
In today's fast-paced integration landscape, understanding webhook delivery is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Your endpoint must return a 2xx response within 10 seconds, empowering your system to acknowledge events quickly while ensuring fair, stable processing for everyone. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so client software should use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order, so a careful, defensive design is strongly recommended. A payload above 256 kilobytes is rejected and is not truncated, which protects both sides from partial or misleading data.

If your use case requires a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret; other developers on the account cannot make that change. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.

Rewrite to audit:
Your endpoint must return a 2xx response within 10 seconds. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order, so design for that. A payload above 256 kilobytes is rejected and is not truncated.

If you need a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret; other developers on the account cannot make that change.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>
