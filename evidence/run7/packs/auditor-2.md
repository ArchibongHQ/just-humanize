# auditor-2: meaning audit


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
- fact: "The family portrait session booked for Saturday 18 March 2028 is cancelled by the studio."
    certainty: certain
    actor: studio
  - fact: "The venue manager closed the hall after a ceiling leak; the writer does not blame the venue manager."
    certainty: certain
    actor: venue manager
  - fact: "The customer paid a 60,000 naira deposit on a 150,000 naira session, and the deposit will be refunded in full."
    certainty: committed
    actor: studio and customer
  - fact: "The refund will be sent by Friday 10 March 2028 and may take up to three working days after that to reach the customer bank."
    certainty: committed with bank timing
    actor: studio and bank
  - fact: "The writer apologises for cancelling at short notice and for the disappointment, not for the ceiling leak itself."
    certainty: certain
    actor: writer
  - fact: "An April slot may open if the hall reopens, but that is not confirmed and the customer is not automatically booked into it."
    certainty: uncertain and conditional
    actor: studio and customer
  - fact: "The studio cannot pay the extra cost of a replacement photographer."
    certainty: certain limit
    actor: studio

Original draft:
Dear Mrs Okafor,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding your family portrait session, which was booked for Saturday 18 March 2028. After careful review, we have made the difficult decision to cancel the session, as the venue manager has closed the hall after a ceiling leak. This is not a reflection on the venue manager, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. You paid a 60,000 naira deposit on a 150,000 naira session, and that deposit will be refunded in full. The refund will be sent by Friday 10 March 2028, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement photographer.

An April slot may open if the hall reopens, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for understanding, and again, I am sorry for the short notice.

Warm regards,
Adaeze
Studio Owner

Rewrite to audit:
Dear Mrs Okafor,

I am sorry to tell you that we have to cancel your family portrait session, which was booked for Saturday 18 March 2028. The venue manager has closed the hall after a ceiling leak. That is not a criticism of the venue manager, who acted quickly and put safety first.

I am sorry for cancelling at short notice and for the disappointment this will cause. You paid a 60,000 naira deposit on a 150,000 naira session, and that deposit will be refunded in full. The refund will be sent by Friday 10 March 2028, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement photographer.

An April slot may open if the hall reopens, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for understanding, and again, I am sorry for the short notice.

Warm regards,
Adaeze
Studio Owner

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
- fact: "The family portrait session booked for Saturday 18 March 2028 is cancelled by the studio."
    certainty: certain
    actor: studio
  - fact: "The venue manager closed the hall after a ceiling leak; the writer does not blame the venue manager."
    certainty: certain
    actor: venue manager
  - fact: "The customer paid a 60,000 naira deposit on a 150,000 naira session, and the deposit will be refunded in full."
    certainty: committed
    actor: studio and customer
  - fact: "The refund will be sent by Friday 10 March 2028 and may take up to three working days after that to reach the customer bank."
    certainty: committed with bank timing
    actor: studio and bank
  - fact: "The writer apologises for cancelling at short notice and for the disappointment, not for the ceiling leak itself."
    certainty: certain
    actor: writer
  - fact: "An April slot may open if the hall reopens, but that is not confirmed and the customer is not automatically booked into it."
    certainty: uncertain and conditional
    actor: studio and customer
  - fact: "The studio cannot pay the extra cost of a replacement photographer."
    certainty: certain limit
    actor: studio

Original draft:
Dear Mrs Okafor,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding your family portrait session, which was booked for Saturday 18 March 2028. After careful review, we have made the difficult decision to cancel the session, as the venue manager has closed the hall after a ceiling leak. This is not a reflection on the venue manager, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. You paid a 60,000 naira deposit on a 150,000 naira session, and that deposit will be refunded in full. The refund will be sent by Friday 10 March 2028, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement photographer.

An April slot may open if the hall reopens, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for understanding, and again, I am sorry for the short notice.

Warm regards,
Adaeze
Studio Owner

Rewrite to audit:
Dear Mrs Okafor,

I'm writing to cancel your family portrait session, which was booked for Saturday 18 March 2028. The venue manager has closed the hall after a ceiling leak. This is not a reflection on the venue manager, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. You paid a 60,000 naira deposit on a 150,000 naira session, and that deposit will be refunded in full. The refund will be sent by Friday 10 March 2028, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement photographer.

An April slot may open if the hall reopens, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for understanding, and again, I am sorry for the short notice.

Warm regards,
Adaeze
Studio Owner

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
- fact: "The family portrait session booked for Saturday 18 March 2028 is cancelled by the studio."
    certainty: certain
    actor: studio
  - fact: "The venue manager closed the hall after a ceiling leak; the writer does not blame the venue manager."
    certainty: certain
    actor: venue manager
  - fact: "The customer paid a 60,000 naira deposit on a 150,000 naira session, and the deposit will be refunded in full."
    certainty: committed
    actor: studio and customer
  - fact: "The refund will be sent by Friday 10 March 2028 and may take up to three working days after that to reach the customer bank."
    certainty: committed with bank timing
    actor: studio and bank
  - fact: "The writer apologises for cancelling at short notice and for the disappointment, not for the ceiling leak itself."
    certainty: certain
    actor: writer
  - fact: "An April slot may open if the hall reopens, but that is not confirmed and the customer is not automatically booked into it."
    certainty: uncertain and conditional
    actor: studio and customer
  - fact: "The studio cannot pay the extra cost of a replacement photographer."
    certainty: certain limit
    actor: studio

Original draft:
Dear Mrs Okafor,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding your family portrait session, which was booked for Saturday 18 March 2028. After careful review, we have made the difficult decision to cancel the session, as the venue manager has closed the hall after a ceiling leak. This is not a reflection on the venue manager, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. You paid a 60,000 naira deposit on a 150,000 naira session, and that deposit will be refunded in full. The refund will be sent by Friday 10 March 2028, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement photographer.

An April slot may open if the hall reopens, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for understanding, and again, I am sorry for the short notice.

Warm regards,
Adaeze
Studio Owner

Rewrite to audit:
Dear Mrs Okafor,

I am very sorry, but we have to cancel your family portrait session on Saturday 18 March 2028. The venue manager has closed the hall after a ceiling leak. That was the right call for safety, and the manager acted promptly.

I apologise for cancelling at short notice and for the disappointment this will cause. You paid a 60,000 naira deposit on a 150,000 naira session. We will refund the deposit in full. The refund will be sent by Friday 10 March 2028 and may take up to three working days after that to reach your bank. I am sorry that we cannot pay the extra cost of a replacement photographer.

An April slot may open if the hall reopens, although nothing is confirmed yet. You will not be automatically booked into it. We will write again once we know more.

Thank you for understanding, and again, I am sorry for the short notice.

Warm regards,
Adaeze
Studio Owner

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
- fact: "The family portrait session booked for Saturday 18 March 2028 is cancelled by the studio."
    certainty: certain
    actor: studio
  - fact: "The venue manager closed the hall after a ceiling leak; the writer does not blame the venue manager."
    certainty: certain
    actor: venue manager
  - fact: "The customer paid a 60,000 naira deposit on a 150,000 naira session, and the deposit will be refunded in full."
    certainty: committed
    actor: studio and customer
  - fact: "The refund will be sent by Friday 10 March 2028 and may take up to three working days after that to reach the customer bank."
    certainty: committed with bank timing
    actor: studio and bank
  - fact: "The writer apologises for cancelling at short notice and for the disappointment, not for the ceiling leak itself."
    certainty: certain
    actor: writer
  - fact: "An April slot may open if the hall reopens, but that is not confirmed and the customer is not automatically booked into it."
    certainty: uncertain and conditional
    actor: studio and customer
  - fact: "The studio cannot pay the extra cost of a replacement photographer."
    certainty: certain limit
    actor: studio

Original draft:
Dear Mrs Okafor,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding your family portrait session, which was booked for Saturday 18 March 2028. After careful review, we have made the difficult decision to cancel the session, as the venue manager has closed the hall after a ceiling leak. This is not a reflection on the venue manager, who acted promptly, professionally, and entirely in the interests of safety.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. You paid a 60,000 naira deposit on a 150,000 naira session, and that deposit will be refunded in full. The refund will be sent by Friday 10 March 2028, and may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement photographer.

An April slot may open if the hall reopens, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for understanding, and again, I am sorry for the short notice.

Warm regards,
Adaeze
Studio Owner

Rewrite to audit:
Dear Mrs Okafor,

I am writing about your family portrait session, which was booked for Saturday 18 March 2028. We have had to cancel the session because the venue manager has closed the hall after a ceiling leak. This is not a reflection on the venue manager, who acted promptly and in the interests of safety.

I am sorry for cancelling at short notice and for the disappointment this will cause. You paid a 60,000 naira deposit on a 150,000 naira session, and that deposit will be refunded in full. The refund will be sent by Friday 10 March 2028, and it may take up to three working days after that to reach your bank. I am very sorry that we cannot pay the extra cost of a replacement photographer.

An April slot may open if the hall reopens, although nothing is confirmed yet, and you will not be automatically booked into it. We will write again once we know more.

Thank you for understanding, and again, I am sorry for the short notice.

Warm regards,
Adaeze
Studio Owner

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
- fact: "The service records salon bookings and sends the owner a daily appointment summary."
    certainty: certain
    actor: product
  - fact: "It does not take customer payments and does not run adverts for the salon."
    certainty: certain limit
    actor: product
  - fact: "The daily summary goes to the salon owner; stylists do not receive a separate owner style summary."
    certainty: certain
    actor: product and salon owner
  - fact: "The price is 14,000 naira per month for one salon, and a second salon on the same account costs 9,500 naira per month."
    certainty: certain
    actor: salon owner
  - fact: "There is a 21 day free trial and no card is required to start it."
    certainty: certain
    actor: salon owner
  - fact: "Past users reported fewer double bookings, but the service does not promise more customers."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Bookings can be made offline, but they only sync when the phone reconnects."
    certainty: certain with condition
    actor: salon staff
  - fact: "Support replies within one working day, not instantly as a rule."
    certainty: committed
    actor: support team

Original draft:
# Know who is in the chair tomorrow

Running a busy salon is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive booking service is designed to revolutionise the way owners plan the day, giving you clarity, confidence, and control — wherever the trading day takes you.

**Simple daily bookings:** Seamlessly record salon bookings, built for small salons that need answers without the notebook mountain. Bookings can be made offline, and they sync automatically when the phone reconnects, so your day list is always ready when you need it.

**Clear daily summaries:** Transform scattered notes into a clean daily appointment summary, sent to the salon owner. Please note that the service does not take customer payments and does not run adverts for the salon. Past users have reported fewer double bookings, although we do not promise more customers.

**Help when you need it:** Support answers within one working day, so questions do not sit unanswered for long.

Start your 21 day free trial today, with no card required. After the trial, it is just 14,000 naira per month for one salon, and a second salon on the same account is 9,500 naira per month.

Take control of your salon bookings today and see every day clearly.

Rewrite to audit:
# Know who is in the chair tomorrow

If you run a small salon, you need to know who is booked in without digging through a notebook. Our booking service keeps the day list in one place.

**Simple daily bookings:** Record salon bookings on your phone. Bookings can be made offline, and they sync automatically when the phone reconnects, so your day list is ready when you need it.

**Clear daily summaries:** You get a clean daily appointment summary sent to you as the salon owner. The service does not take customer payments and does not run adverts for the salon. Past users have reported fewer double bookings, though we do not promise more customers.

**Help when you need it:** Support answers within one working day.

Start your 21 day free trial today, with no card required. After the trial, it is 14,000 naira per month for one salon, and a second salon on the same account is 9,500 naira per month.

Try it and see every day clearly.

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
- fact: "The service records salon bookings and sends the owner a daily appointment summary."
    certainty: certain
    actor: product
  - fact: "It does not take customer payments and does not run adverts for the salon."
    certainty: certain limit
    actor: product
  - fact: "The daily summary goes to the salon owner; stylists do not receive a separate owner style summary."
    certainty: certain
    actor: product and salon owner
  - fact: "The price is 14,000 naira per month for one salon, and a second salon on the same account costs 9,500 naira per month."
    certainty: certain
    actor: salon owner
  - fact: "There is a 21 day free trial and no card is required to start it."
    certainty: certain
    actor: salon owner
  - fact: "Past users reported fewer double bookings, but the service does not promise more customers."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Bookings can be made offline, but they only sync when the phone reconnects."
    certainty: certain with condition
    actor: salon staff
  - fact: "Support replies within one working day, not instantly as a rule."
    certainty: committed
    actor: support team

Original draft:
# Know who is in the chair tomorrow

Running a busy salon is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive booking service is designed to revolutionise the way owners plan the day, giving you clarity, confidence, and control — wherever the trading day takes you.

**Simple daily bookings:** Seamlessly record salon bookings, built for small salons that need answers without the notebook mountain. Bookings can be made offline, and they sync automatically when the phone reconnects, so your day list is always ready when you need it.

**Clear daily summaries:** Transform scattered notes into a clean daily appointment summary, sent to the salon owner. Please note that the service does not take customer payments and does not run adverts for the salon. Past users have reported fewer double bookings, although we do not promise more customers.

**Help when you need it:** Support answers within one working day, so questions do not sit unanswered for long.

Start your 21 day free trial today, with no card required. After the trial, it is just 14,000 naira per month for one salon, and a second salon on the same account is 9,500 naira per month.

Take control of your salon bookings today and see every day clearly.

Rewrite to audit:
Know who is in the chair tomorrow

Our booking service is built for small salons that need answers without the notebook mountain. Record your bookings in one place and plan the day from there.

Daily bookings
Bookings can be made offline, and they sync automatically as soon as the phone reconnects, so your day list is ready when you need it, even after time offline.

Daily summaries
The service sends the salon owner a clean daily appointment summary instead of scattered notes. It does not take customer payments and does not run adverts for the salon. Past users have reported fewer double bookings, although we do not promise more customers.

Help when you need it
Support answers within one working day, so questions do not sit unanswered for long.

Start your 21 day free trial today. No card required. After the trial, it is 14,000 naira per month for one salon, and a second salon on the same account is 9,500 naira per month.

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
- fact: "The service records salon bookings and sends the owner a daily appointment summary."
    certainty: certain
    actor: product
  - fact: "It does not take customer payments and does not run adverts for the salon."
    certainty: certain limit
    actor: product
  - fact: "The daily summary goes to the salon owner; stylists do not receive a separate owner style summary."
    certainty: certain
    actor: product and salon owner
  - fact: "The price is 14,000 naira per month for one salon, and a second salon on the same account costs 9,500 naira per month."
    certainty: certain
    actor: salon owner
  - fact: "There is a 21 day free trial and no card is required to start it."
    certainty: certain
    actor: salon owner
  - fact: "Past users reported fewer double bookings, but the service does not promise more customers."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Bookings can be made offline, but they only sync when the phone reconnects."
    certainty: certain with condition
    actor: salon staff
  - fact: "Support replies within one working day, not instantly as a rule."
    certainty: committed
    actor: support team

Original draft:
# Know who is in the chair tomorrow

Running a busy salon is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive booking service is designed to revolutionise the way owners plan the day, giving you clarity, confidence, and control — wherever the trading day takes you.

**Simple daily bookings:** Seamlessly record salon bookings, built for small salons that need answers without the notebook mountain. Bookings can be made offline, and they sync automatically when the phone reconnects, so your day list is always ready when you need it.

**Clear daily summaries:** Transform scattered notes into a clean daily appointment summary, sent to the salon owner. Please note that the service does not take customer payments and does not run adverts for the salon. Past users have reported fewer double bookings, although we do not promise more customers.

**Help when you need it:** Support answers within one working day, so questions do not sit unanswered for long.

Start your 21 day free trial today, with no card required. After the trial, it is just 14,000 naira per month for one salon, and a second salon on the same account is 9,500 naira per month.

Take control of your salon bookings today and see every day clearly.

Rewrite to audit:
# Know who is in the chair tomorrow

Record your salon bookings in one place, without the notebook pile. Bookings can be made offline, and they sync automatically when the phone reconnects, so your day list is ready when you need it.

The owner gets a clear daily appointment summary. Past users have reported fewer double bookings, although we do not promise more customers. The service does not take customer payments and does not run adverts for the salon.

Support answers within one working day.

Start a 21 day free trial, with no card required. After the trial, it is 14,000 naira per month for one salon. A second salon on the same account is 9,500 naira per month.

Start your free trial today.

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
- fact: "The service records salon bookings and sends the owner a daily appointment summary."
    certainty: certain
    actor: product
  - fact: "It does not take customer payments and does not run adverts for the salon."
    certainty: certain limit
    actor: product
  - fact: "The daily summary goes to the salon owner; stylists do not receive a separate owner style summary."
    certainty: certain
    actor: product and salon owner
  - fact: "The price is 14,000 naira per month for one salon, and a second salon on the same account costs 9,500 naira per month."
    certainty: certain
    actor: salon owner
  - fact: "There is a 21 day free trial and no card is required to start it."
    certainty: certain
    actor: salon owner
  - fact: "Past users reported fewer double bookings, but the service does not promise more customers."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Bookings can be made offline, but they only sync when the phone reconnects."
    certainty: certain with condition
    actor: salon staff
  - fact: "Support replies within one working day, not instantly as a rule."
    certainty: committed
    actor: support team

Original draft:
# Know who is in the chair tomorrow

Running a busy salon is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive booking service is designed to revolutionise the way owners plan the day, giving you clarity, confidence, and control — wherever the trading day takes you.

**Simple daily bookings:** Seamlessly record salon bookings, built for small salons that need answers without the notebook mountain. Bookings can be made offline, and they sync automatically when the phone reconnects, so your day list is always ready when you need it.

**Clear daily summaries:** Transform scattered notes into a clean daily appointment summary, sent to the salon owner. Please note that the service does not take customer payments and does not run adverts for the salon. Past users have reported fewer double bookings, although we do not promise more customers.

**Help when you need it:** Support answers within one working day, so questions do not sit unanswered for long.

Start your 21 day free trial today, with no card required. After the trial, it is just 14,000 naira per month for one salon, and a second salon on the same account is 9,500 naira per month.

Take control of your salon bookings today and see every day clearly.

Rewrite to audit:
# Know who is in the chair tomorrow

A booking service for small salons that need answers without the notebook mountain.

Record salon bookings in one place. Bookings can be made offline, and they sync automatically when the phone reconnects, so your day list is ready when you need it.

You also get a clean daily appointment summary, sent to the salon owner. The service does not take customer payments and does not run adverts for the salon. Past users have reported fewer double bookings, although we do not promise more customers.

Support answers within one working day, so questions do not sit unanswered for long.

After the trial, it is 14,000 naira per month for one salon, and a second salon on the same account is 9,500 naira per month. Start your 21-day free trial today, with no card required.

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
- fact: "The riverbank planting is on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road."
    certainty: certain
    actor: organisers
  - fact: "Volunteers must be aged 15 or over, and anyone under 18 must come with an adult."
    certainty: required condition
    actor: volunteers
  - fact: "River wardens, not the organisers, decide on the morning whether high water makes planting unsafe."
    certainty: certain
    actor: river wardens
  - fact: "The first 60 volunteers get gloves and a spade; later volunteers must bring their own gloves."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Volunteers should bring water and boots."
    certainty: requested
    actor: volunteers
  - fact: "If heavy rain falls that morning, planting moves to Saturday 11 March 2028 and the page will post by 06:30."
    certainty: conditional
    actor: organisers

Original draft:
🌱✨ Exciting news, river lovers! ✨🌱

We are absolutely thrilled to announce our upcoming riverbank planting morning, taking place on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road. This is more than just a planting event — it is a powerful opportunity to come together, give back, and create a greener, safer, and more vibrant riverbank for everyone who loves this place.

New faces and regular helpers are both welcome, and every pair of hands will help the bank recover. Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. The river wardens will decide on the morning whether high water makes planting unsafe. The first 60 volunteers will receive gloves and a spade, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and boots. Please note that we cannot offer payment or transport for this morning.

If heavy rain falls that morning, planting will move to Saturday 11 March 2028, and we will post an update on this page by 06:30.

Bring your boots, bring a friend, and help us give the riverbank a fresh start. See you there!

Rewrite to audit:
Join us for a riverbank planting morning on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road.

New faces and regular helpers are both welcome, and every pair of hands will help the bank recover. Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. The river wardens will decide on the morning whether high water makes planting unsafe. The first 60 volunteers will receive gloves and a spade, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and boots. We cannot offer payment or transport for this morning.

If heavy rain falls that morning, planting will move to Saturday 11 March 2028, and we will post an update on this page by 06:30.

Bring a friend and help us give the riverbank a fresh start. See you there!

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
- fact: "The riverbank planting is on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road."
    certainty: certain
    actor: organisers
  - fact: "Volunteers must be aged 15 or over, and anyone under 18 must come with an adult."
    certainty: required condition
    actor: volunteers
  - fact: "River wardens, not the organisers, decide on the morning whether high water makes planting unsafe."
    certainty: certain
    actor: river wardens
  - fact: "The first 60 volunteers get gloves and a spade; later volunteers must bring their own gloves."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Volunteers should bring water and boots."
    certainty: requested
    actor: volunteers
  - fact: "If heavy rain falls that morning, planting moves to Saturday 11 March 2028 and the page will post by 06:30."
    certainty: conditional
    actor: organisers

Original draft:
🌱✨ Exciting news, river lovers! ✨🌱

We are absolutely thrilled to announce our upcoming riverbank planting morning, taking place on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road. This is more than just a planting event — it is a powerful opportunity to come together, give back, and create a greener, safer, and more vibrant riverbank for everyone who loves this place.

New faces and regular helpers are both welcome, and every pair of hands will help the bank recover. Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. The river wardens will decide on the morning whether high water makes planting unsafe. The first 60 volunteers will receive gloves and a spade, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and boots. Please note that we cannot offer payment or transport for this morning.

If heavy rain falls that morning, planting will move to Saturday 11 March 2028, and we will post an update on this page by 06:30.

Bring your boots, bring a friend, and help us give the riverbank a fresh start. See you there!

Rewrite to audit:
Riverbank planting morning, Saturday 4 March 2028

Join us from 08:00 to 11:00 at the footbridge entrance on Mill Road. New faces and regular helpers are both welcome, and every pair of hands will help the bank recover.

Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. The river wardens will decide on the morning whether high water makes planting unsafe. The first 60 volunteers will receive gloves and a spade, so it is worth arriving early. Later volunteers should bring their own gloves. Please bring water and boots. We cannot offer payment or transport for this morning.

If heavy rain falls that morning, planting will move to Saturday 11 March 2028. We will post an update on this page by 06:30.

Bring your boots and a friend, and help us give the riverbank a fresh start. See you there!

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
- fact: "The riverbank planting is on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road."
    certainty: certain
    actor: organisers
  - fact: "Volunteers must be aged 15 or over, and anyone under 18 must come with an adult."
    certainty: required condition
    actor: volunteers
  - fact: "River wardens, not the organisers, decide on the morning whether high water makes planting unsafe."
    certainty: certain
    actor: river wardens
  - fact: "The first 60 volunteers get gloves and a spade; later volunteers must bring their own gloves."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Volunteers should bring water and boots."
    certainty: requested
    actor: volunteers
  - fact: "If heavy rain falls that morning, planting moves to Saturday 11 March 2028 and the page will post by 06:30."
    certainty: conditional
    actor: organisers

Original draft:
🌱✨ Exciting news, river lovers! ✨🌱

We are absolutely thrilled to announce our upcoming riverbank planting morning, taking place on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road. This is more than just a planting event — it is a powerful opportunity to come together, give back, and create a greener, safer, and more vibrant riverbank for everyone who loves this place.

New faces and regular helpers are both welcome, and every pair of hands will help the bank recover. Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. The river wardens will decide on the morning whether high water makes planting unsafe. The first 60 volunteers will receive gloves and a spade, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and boots. Please note that we cannot offer payment or transport for this morning.

If heavy rain falls that morning, planting will move to Saturday 11 March 2028, and we will post an update on this page by 06:30.

Bring your boots, bring a friend, and help us give the riverbank a fresh start. See you there!

Rewrite to audit:
Riverbank planting morning: Saturday 4 March 2028

Join us from 08:00 to 11:00 at the footbridge entrance on Mill Road to help the riverbank recover. New faces and regular helpers are both welcome.

Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. The river wardens will decide on the morning whether high water makes planting unsafe. The first 60 volunteers will receive gloves and a spade, so it is worth arriving early. Later volunteers should bring their own gloves. Please bring water and boots. We cannot offer payment or transport for this morning.

If heavy rain falls that morning, planting will move to Saturday 11 March 2028. We will post an update on this page by 06:30.

Bring your boots and a friend. See you there.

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
- fact: "The riverbank planting is on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road."
    certainty: certain
    actor: organisers
  - fact: "Volunteers must be aged 15 or over, and anyone under 18 must come with an adult."
    certainty: required condition
    actor: volunteers
  - fact: "River wardens, not the organisers, decide on the morning whether high water makes planting unsafe."
    certainty: certain
    actor: river wardens
  - fact: "The first 60 volunteers get gloves and a spade; later volunteers must bring their own gloves."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Volunteers should bring water and boots."
    certainty: requested
    actor: volunteers
  - fact: "If heavy rain falls that morning, planting moves to Saturday 11 March 2028 and the page will post by 06:30."
    certainty: conditional
    actor: organisers

Original draft:
🌱✨ Exciting news, river lovers! ✨🌱

We are absolutely thrilled to announce our upcoming riverbank planting morning, taking place on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road. This is more than just a planting event — it is a powerful opportunity to come together, give back, and create a greener, safer, and more vibrant riverbank for everyone who loves this place.

New faces and regular helpers are both welcome, and every pair of hands will help the bank recover. Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. The river wardens will decide on the morning whether high water makes planting unsafe. The first 60 volunteers will receive gloves and a spade, so arriving early is highly recommended, and later volunteers should bring their own gloves. Please bring water and boots. Please note that we cannot offer payment or transport for this morning.

If heavy rain falls that morning, planting will move to Saturday 11 March 2028, and we will post an update on this page by 06:30.

Bring your boots, bring a friend, and help us give the riverbank a fresh start. See you there!

Rewrite to audit:
Riverbank planting morning

We are holding a riverbank planting morning on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road. Come and help us give the bank a fresh start.

New faces and regular helpers are both welcome. Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. The river wardens will decide on the morning whether high water makes planting unsafe. The first 60 volunteers will get gloves and a spade, so it is worth arriving early. Later volunteers should bring their own gloves. Please bring water and boots. We cannot offer payment or transport for this morning.

If heavy rain falls that morning, planting will move to Saturday 11 March 2028, and we will post an update on this page by 06:30.

Bring your boots, bring a friend. See you there.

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
- fact: "The fitting plan for the hotel laundry machines was due on Wednesday 12 January 2028."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028."
    certainty: committed
    actor: writer
  - fact: "The council building inspector, not the writer, decides when the drainage work may proceed."
    certainty: certain
    actor: council building inspector
  - fact: "The writer chased the permit office on Friday 7 January 2028 but cannot promise an approval date."
    certainty: conditional
    actor: writer and permit office
  - fact: "The project budget of 8.7 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the inspection requirement itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, the writer can brief housekeeping leads on it on Friday 14 January 2028."
    certainty: conditional
    actor: writer and client
  - fact: "No fitting date is committed in this email; fitting depends on inspector approval and on client access to the laundry room."
    certainty: certain limit
    actor: council building inspector and client

Original draft:
Subject: Revised timeline for the laundry machines

Dear Mr Bello,

I hope you are well. I am writing to provide a comprehensive update on the fitting plan for the hotel laundry machines, which was originally scheduled for delivery on Wednesday 12 January 2028. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your hotel operation deserves.

The drainage work cannot proceed until the council building inspector approves it. The inspector, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the permit office on Friday 7 January 2028, but I cannot promise an approval date at this stage. Please be assured that the project budget of 8.7 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. If you approve a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, I can brief housekeeping leads on it on Friday 14 January 2028. I am not committing to a fitting date here, as that depends on inspector approval and on access to the laundry room.

Thank you for bearing with us while this next step is settled.

Warm regards,
Segun

Rewrite to audit:
Subject: Revised timeline for the laundry machines

Dear Mr Bello,

I hope you are well. I am writing with an update on the fitting plan for the hotel laundry machines, which were due to be delivered on Wednesday 12 January 2028. One thing has to happen first before we can go ahead.

The drainage work cannot start until the council building inspector approves it. The inspector decides when that approval comes, not our team, so the timing is out of my hands. I chased the permit office on Friday 7 January 2028, but I cannot promise an approval date yet. The project budget is still 8.7 million naira, and I am sorry for the late warning about this change.

Here is what I can commit to: I will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. If you approve a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, I can brief the housekeeping leads on it on Friday 14 January 2028. I am not committing to a fitting date here, because that depends on the inspector's approval and on access to the laundry room.

Thank you for bearing with us while this is sorted out.

Warm regards,
Segun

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
- fact: "The fitting plan for the hotel laundry machines was due on Wednesday 12 January 2028."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028."
    certainty: committed
    actor: writer
  - fact: "The council building inspector, not the writer, decides when the drainage work may proceed."
    certainty: certain
    actor: council building inspector
  - fact: "The writer chased the permit office on Friday 7 January 2028 but cannot promise an approval date."
    certainty: conditional
    actor: writer and permit office
  - fact: "The project budget of 8.7 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the inspection requirement itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, the writer can brief housekeeping leads on it on Friday 14 January 2028."
    certainty: conditional
    actor: writer and client
  - fact: "No fitting date is committed in this email; fitting depends on inspector approval and on client access to the laundry room."
    certainty: certain limit
    actor: council building inspector and client

Original draft:
Subject: Revised timeline for the laundry machines

Dear Mr Bello,

I hope you are well. I am writing to provide a comprehensive update on the fitting plan for the hotel laundry machines, which was originally scheduled for delivery on Wednesday 12 January 2028. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your hotel operation deserves.

The drainage work cannot proceed until the council building inspector approves it. The inspector, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the permit office on Friday 7 January 2028, but I cannot promise an approval date at this stage. Please be assured that the project budget of 8.7 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. If you approve a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, I can brief housekeeping leads on it on Friday 14 January 2028. I am not committing to a fitting date here, as that depends on inspector approval and on access to the laundry room.

Thank you for bearing with us while this next step is settled.

Warm regards,
Segun

Rewrite to audit:
Subject: Revised timeline for the laundry machines

Dear Mr Bello,

The fitting plan for the hotel laundry machines, originally scheduled for delivery on Wednesday 12 January 2028, now depends on a checkpoint we have to clear first.

The drainage work cannot proceed until the council building inspector approves it. The inspector, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the permit office on Friday 7 January 2028, but I cannot promise an approval date at this stage. The project budget of 8.7 million naira has not changed. I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. If you approve a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, I can brief housekeeping leads on it on Friday 14 January 2028. I am not committing to a fitting date here, as that depends on inspector approval and on access to the laundry room.

Thank you for bearing with us while this next step is settled.

Warm regards,
Segun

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
- fact: "The fitting plan for the hotel laundry machines was due on Wednesday 12 January 2028."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028."
    certainty: committed
    actor: writer
  - fact: "The council building inspector, not the writer, decides when the drainage work may proceed."
    certainty: certain
    actor: council building inspector
  - fact: "The writer chased the permit office on Friday 7 January 2028 but cannot promise an approval date."
    certainty: conditional
    actor: writer and permit office
  - fact: "The project budget of 8.7 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the inspection requirement itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, the writer can brief housekeeping leads on it on Friday 14 January 2028."
    certainty: conditional
    actor: writer and client
  - fact: "No fitting date is committed in this email; fitting depends on inspector approval and on client access to the laundry room."
    certainty: certain limit
    actor: council building inspector and client

Original draft:
Subject: Revised timeline for the laundry machines

Dear Mr Bello,

I hope you are well. I am writing to provide a comprehensive update on the fitting plan for the hotel laundry machines, which was originally scheduled for delivery on Wednesday 12 January 2028. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your hotel operation deserves.

The drainage work cannot proceed until the council building inspector approves it. The inspector, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the permit office on Friday 7 January 2028, but I cannot promise an approval date at this stage. Please be assured that the project budget of 8.7 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. If you approve a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, I can brief housekeeping leads on it on Friday 14 January 2028. I am not committing to a fitting date here, as that depends on inspector approval and on access to the laundry room.

Thank you for bearing with us while this next step is settled.

Warm regards,
Segun

Rewrite to audit:
Subject: Revised timeline for the laundry machines

Dear Mr Bello,

I need to update you on the fitting plan for the hotel laundry machines. Delivery was originally scheduled for Wednesday 12 January 2028, but the drainage work cannot go ahead until the council building inspector approves it.

The inspector decides when that approval is given, not our team, so the timing is outside my direct control. I chased the permit office on Friday 7 January 2028, but I can't promise an approval date yet. The project budget of 8.7 million naira has not changed. I'm sorry for the late warning about this shift.

What I can commit to is sending you the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. If you approve a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, I can brief the housekeeping leads on it on Friday 14 January 2028. I'm not committing to a fitting date here, because that depends on the inspector's approval and on access to the laundry room.

Thank you for bearing with us while this is settled.

Warm regards,
Segun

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
- fact: "The fitting plan for the hotel laundry machines was due on Wednesday 12 January 2028."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028."
    certainty: committed
    actor: writer
  - fact: "The council building inspector, not the writer, decides when the drainage work may proceed."
    certainty: certain
    actor: council building inspector
  - fact: "The writer chased the permit office on Friday 7 January 2028 but cannot promise an approval date."
    certainty: conditional
    actor: writer and permit office
  - fact: "The project budget of 8.7 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the late warning, not for the inspection requirement itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, the writer can brief housekeeping leads on it on Friday 14 January 2028."
    certainty: conditional
    actor: writer and client
  - fact: "No fitting date is committed in this email; fitting depends on inspector approval and on client access to the laundry room."
    certainty: certain limit
    actor: council building inspector and client

Original draft:
Subject: Revised timeline for the laundry machines

Dear Mr Bello,

I hope you are well. I am writing to provide a comprehensive update on the fitting plan for the hotel laundry machines, which was originally scheduled for delivery on Wednesday 12 January 2028. Following a careful review of the remaining dependencies, it has become clear that one pivotal checkpoint must be navigated before we can move forward with the confidence, precision, and reliability your hotel operation deserves.

The drainage work cannot proceed until the council building inspector approves it. The inspector, not our team, decides when that approval is given, and that timing sits entirely outside my direct control. I chased the permit office on Friday 7 January 2028, but I cannot promise an approval date at this stage. Please be assured that the project budget of 8.7 million naira has not changed, and I sincerely apologise for the late warning on this shift.

What I can commit to is this: I will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. If you approve a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, I can brief housekeeping leads on it on Friday 14 January 2028. I am not committing to a fitting date here, as that depends on inspector approval and on access to the laundry room.

Thank you for bearing with us while this next step is settled.

Warm regards,
Segun

Rewrite to audit:
Subject: Revised timeline for the laundry machines

Dear Mr Bello,

I am sorry to give you late warning on this. The hotel laundry machines were due to be fitted on Wednesday 12 January 2028, but the drainage work cannot start until the council building inspector approves it.

That approval is the inspector's decision, not ours, and I do not control when it comes. I chased the permit office on Friday 7 January 2028, but I cannot promise you an approval date yet. The project budget is still 8.7 million naira.

Here is what I can commit to: I will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. If you approve a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, I can brief the housekeeping leads on it on Friday 14 January 2028.

I am not committing to a fitting date in this email. That depends on the inspector's approval and on access to the laundry room.

Thank you for bearing with us.

Warm regards,
Segun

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
- fact: "The customer ordered a replacement router on 22 January 2028 for 36,750 naira and the tracking has not moved since 25 January 2028."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the parcel is lost or delayed at the sorting depot."
    certainty: uncertain
    actor: support team
  - fact: "The courier, not support, decides when a delayed parcel leaves the sorting depot."
    certainty: certain
    actor: courier
  - fact: "Support has asked the courier to trace the parcel and expects an answer within two working days, but cannot promise the courier timing."
    certainty: conditional
    actor: support team and courier
  - fact: "If the courier confirms the parcel is lost, support will offer a replacement or a refund of 36,750 naira to the original card."
    certainty: conditional
    actor: support team
  - fact: "No replacement and no refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the wait and the poor tracking updates, not for losing the parcel."
    certainty: certain
    actor: writer
  - fact: "The customer should reply on this thread confirming the delivery address, without sending any card details."
    certainty: requested
    actor: customer

Original draft:
Hello Ms Onyema,

Thank you for reaching out, and please accept my sincere apologies for the wait and the poor tracking updates this has caused. I completely understand how frustrating it is to watch a parcel sit still for days, and I appreciate you bringing this important issue to our attention so promptly.

After carefully reviewing your order, I can confirm that you ordered a replacement router on 22 January 2028 for 36,750 naira, and that the tracking has not moved since 25 January 2028. At this stage, we have not yet confirmed whether the parcel is lost or only delayed at the sorting depot. The difference between those two outcomes matters, so I would rather check properly than guess.

We have asked the courier to trace the parcel and expect an answer within two working days. If the parcel is only delayed, the courier, not our team, decides when it leaves the depot, so I cannot promise that timing. If the courier confirms the parcel is lost, we will offer you a replacement or a refund of 36,750 naira to the original card. Neither has been approved yet, as that step depends on the trace.

Please reply on this thread confirming the delivery address, without sending any card details. I will update you as soon as the courier responds.

Kind regards,
Funmi
Customer Support

Rewrite to audit:
Hello Ms Onyema,

Thank you for getting in touch, and I am sorry for the wait and for the poor tracking updates. I know how frustrating it is to watch a parcel sit still for days.

I have checked your order. You ordered a replacement router on 22 January 2028 for 36,750 naira, and the tracking has not moved since 25 January 2028. We do not yet know whether the parcel is lost or just delayed at the sorting depot. That difference matters, so I would rather check properly than guess.

We have asked the courier to trace the parcel and expect an answer within two working days. If it is only delayed, the courier decides when it leaves the depot, not us, so I cannot promise that timing. If the courier confirms it is lost, we will offer you a replacement or a refund of 36,750 naira to the original card. Neither has been approved yet, because that depends on the trace.

Please reply on this thread confirming the delivery address, and please do not send any card details. I will update you as soon as the courier responds.

Kind regards,
Funmi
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
- fact: "The customer ordered a replacement router on 22 January 2028 for 36,750 naira and the tracking has not moved since 25 January 2028."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the parcel is lost or delayed at the sorting depot."
    certainty: uncertain
    actor: support team
  - fact: "The courier, not support, decides when a delayed parcel leaves the sorting depot."
    certainty: certain
    actor: courier
  - fact: "Support has asked the courier to trace the parcel and expects an answer within two working days, but cannot promise the courier timing."
    certainty: conditional
    actor: support team and courier
  - fact: "If the courier confirms the parcel is lost, support will offer a replacement or a refund of 36,750 naira to the original card."
    certainty: conditional
    actor: support team
  - fact: "No replacement and no refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the wait and the poor tracking updates, not for losing the parcel."
    certainty: certain
    actor: writer
  - fact: "The customer should reply on this thread confirming the delivery address, without sending any card details."
    certainty: requested
    actor: customer

Original draft:
Hello Ms Onyema,

Thank you for reaching out, and please accept my sincere apologies for the wait and the poor tracking updates this has caused. I completely understand how frustrating it is to watch a parcel sit still for days, and I appreciate you bringing this important issue to our attention so promptly.

After carefully reviewing your order, I can confirm that you ordered a replacement router on 22 January 2028 for 36,750 naira, and that the tracking has not moved since 25 January 2028. At this stage, we have not yet confirmed whether the parcel is lost or only delayed at the sorting depot. The difference between those two outcomes matters, so I would rather check properly than guess.

We have asked the courier to trace the parcel and expect an answer within two working days. If the parcel is only delayed, the courier, not our team, decides when it leaves the depot, so I cannot promise that timing. If the courier confirms the parcel is lost, we will offer you a replacement or a refund of 36,750 naira to the original card. Neither has been approved yet, as that step depends on the trace.

Please reply on this thread confirming the delivery address, without sending any card details. I will update you as soon as the courier responds.

Kind regards,
Funmi
Customer Support

Rewrite to audit:
Hello Ms Onyema,

I'm sorry for the wait and for the poor tracking updates. Watching a parcel sit still for days is frustrating, and I understand why you wrote in.

I've checked your order. You ordered a replacement router on 22 January 2028 for 36,750 naira, and the tracking has not moved since 25 January 2028. We have not yet confirmed whether the parcel is lost or only delayed at the sorting depot. That difference matters, so I'd rather check properly than guess.

We've asked the courier to trace the parcel and expect an answer within two working days. If it is only delayed, the courier decides when it leaves the depot, not our team, so I can't promise that timing. If the courier confirms it is lost, we'll offer you a replacement or a refund of 36,750 naira to the original card. Neither has been approved yet, because that step depends on the trace.

Please reply on this thread to confirm the delivery address. Please don't send any card details. I'll update you as soon as the courier responds.

Kind regards,
Funmi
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
- fact: "The customer ordered a replacement router on 22 January 2028 for 36,750 naira and the tracking has not moved since 25 January 2028."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the parcel is lost or delayed at the sorting depot."
    certainty: uncertain
    actor: support team
  - fact: "The courier, not support, decides when a delayed parcel leaves the sorting depot."
    certainty: certain
    actor: courier
  - fact: "Support has asked the courier to trace the parcel and expects an answer within two working days, but cannot promise the courier timing."
    certainty: conditional
    actor: support team and courier
  - fact: "If the courier confirms the parcel is lost, support will offer a replacement or a refund of 36,750 naira to the original card."
    certainty: conditional
    actor: support team
  - fact: "No replacement and no refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the wait and the poor tracking updates, not for losing the parcel."
    certainty: certain
    actor: writer
  - fact: "The customer should reply on this thread confirming the delivery address, without sending any card details."
    certainty: requested
    actor: customer

Original draft:
Hello Ms Onyema,

Thank you for reaching out, and please accept my sincere apologies for the wait and the poor tracking updates this has caused. I completely understand how frustrating it is to watch a parcel sit still for days, and I appreciate you bringing this important issue to our attention so promptly.

After carefully reviewing your order, I can confirm that you ordered a replacement router on 22 January 2028 for 36,750 naira, and that the tracking has not moved since 25 January 2028. At this stage, we have not yet confirmed whether the parcel is lost or only delayed at the sorting depot. The difference between those two outcomes matters, so I would rather check properly than guess.

We have asked the courier to trace the parcel and expect an answer within two working days. If the parcel is only delayed, the courier, not our team, decides when it leaves the depot, so I cannot promise that timing. If the courier confirms the parcel is lost, we will offer you a replacement or a refund of 36,750 naira to the original card. Neither has been approved yet, as that step depends on the trace.

Please reply on this thread confirming the delivery address, without sending any card details. I will update you as soon as the courier responds.

Kind regards,
Funmi
Customer Support

Rewrite to audit:
Hello Ms Onyema,

Thank you for reaching out, and please accept my sincere apologies for the wait and the poor tracking updates. I understand how frustrating it is to watch a parcel sit still for days, and I appreciate you bringing this to our attention so promptly.

You ordered a replacement router on 22 January 2028 for 36,750 naira, and the tracking has not moved since 25 January 2028. We have not yet confirmed whether the parcel is lost or only delayed at the sorting depot. That difference matters, so I would rather check properly than guess.

We've asked the courier to trace the parcel and expect an answer within two working days. If the parcel is only delayed, the courier, not our team, decides when it leaves the depot, so I cannot promise that timing. If the courier confirms the parcel is lost, we will offer you a replacement or a refund of 36,750 naira to the original card. Neither has been approved yet, as that step depends on the trace.

Please reply on this thread confirming the delivery address, without sending any card details. I'll update you as soon as the courier responds.

Kind regards,
Funmi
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
- fact: "The customer ordered a replacement router on 22 January 2028 for 36,750 naira and the tracking has not moved since 25 January 2028."
    certainty: certain
    actor: customer
  - fact: "Support has not yet confirmed whether the parcel is lost or delayed at the sorting depot."
    certainty: uncertain
    actor: support team
  - fact: "The courier, not support, decides when a delayed parcel leaves the sorting depot."
    certainty: certain
    actor: courier
  - fact: "Support has asked the courier to trace the parcel and expects an answer within two working days, but cannot promise the courier timing."
    certainty: conditional
    actor: support team and courier
  - fact: "If the courier confirms the parcel is lost, support will offer a replacement or a refund of 36,750 naira to the original card."
    certainty: conditional
    actor: support team
  - fact: "No replacement and no refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the wait and the poor tracking updates, not for losing the parcel."
    certainty: certain
    actor: writer
  - fact: "The customer should reply on this thread confirming the delivery address, without sending any card details."
    certainty: requested
    actor: customer

Original draft:
Hello Ms Onyema,

Thank you for reaching out, and please accept my sincere apologies for the wait and the poor tracking updates this has caused. I completely understand how frustrating it is to watch a parcel sit still for days, and I appreciate you bringing this important issue to our attention so promptly.

After carefully reviewing your order, I can confirm that you ordered a replacement router on 22 January 2028 for 36,750 naira, and that the tracking has not moved since 25 January 2028. At this stage, we have not yet confirmed whether the parcel is lost or only delayed at the sorting depot. The difference between those two outcomes matters, so I would rather check properly than guess.

We have asked the courier to trace the parcel and expect an answer within two working days. If the parcel is only delayed, the courier, not our team, decides when it leaves the depot, so I cannot promise that timing. If the courier confirms the parcel is lost, we will offer you a replacement or a refund of 36,750 naira to the original card. Neither has been approved yet, as that step depends on the trace.

Please reply on this thread confirming the delivery address, without sending any card details. I will update you as soon as the courier responds.

Kind regards,
Funmi
Customer Support

Rewrite to audit:
Hello Ms Onyema,

I am sorry for the wait and for the poor tracking updates. It is frustrating to watch a parcel sit still for days, and I understand why you wrote in.

You ordered a replacement router on 22 January 2028 for 36,750 naira. The tracking has not moved since 25 January 2028. We still do not know whether the parcel is lost or only delayed at the sorting depot, and I would rather check properly than guess.

We have asked the courier to trace it and expect an answer within two working days. If it is only delayed, the courier decides when it leaves the depot, so I cannot promise that timing. If the courier confirms it is lost, we will offer you a replacement or a refund of 36,750 naira to the original card. Neither has been approved yet, because that depends on the trace.

Please reply on this thread to confirm the delivery address. Please do not send any card details. I will update you as soon as the courier responds.

Kind regards,
Funmi
Customer Support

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
- fact: "The employee asked to work from home on Fridays, and the trial runs from 7 February 2028 to 28 April 2028."
    certainty: certain for a fixed period
    actor: employee and company
  - fact: "The employee must still attend the office stock count on the last Friday of each month during the trial."
    certainty: required exception
    actor: employee
  - fact: "Total weekly hours stay at 40 and pay does not change during the trial."
    certainty: certain
    actor: company
  - fact: "The line manager, not HR, will review completed orders and response times every second Monday and share feedback the following Wednesday."
    certainty: committed
    actor: line manager
  - fact: "Completing the trial does not guarantee permanent work from home Fridays."
    certainty: certain limit
    actor: company
  - fact: "If completed orders fall, the company may end the trial early, but no such decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "The employee may reply in writing within five working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Halima,

I am writing to formally confirm the work from home arrangement we discussed and to outline a clear, supportive framework for the trial period ahead. You asked to work from home on Fridays, and we are pleased to confirm that this trial will run from 7 February 2028 to 28 April 2028. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our customers.

During the trial, you must still attend the office stock count on the last Friday of each month. Your total weekly hours stay at 40, and your pay does not change. Your line manager will review completed orders and response times every second Monday and share feedback with you the following Wednesday, so you always know where you stand and what, if anything, needs attention.

It is important to note that completing the trial does not guarantee permanent work from home Fridays. If completed orders fall, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within five working days.

We will support you through the trial and judge the outcome on the evidence we gather.

Kind regards,
Mr Adeleke
Human Resources

Rewrite to audit:
Dear Halima,

I am writing to confirm the work from home arrangement we discussed. You asked to work from home on Fridays, and we have agreed to a trial from 7 February 2028 to 28 April 2028.

During the trial, you must still come in for the office stock count on the last Friday of each month. Your weekly hours stay at 40, and your pay does not change. Your line manager will review completed orders and response times every second Monday and share feedback with you the following Wednesday.

Completing the trial does not guarantee permanent work from home Fridays. If completed orders fall, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, please reply in writing within five working days.

We will judge the trial on the evidence we gather, and we want it to work well for you and the team.

Kind regards,
Mr Adeleke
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
- fact: "The employee asked to work from home on Fridays, and the trial runs from 7 February 2028 to 28 April 2028."
    certainty: certain for a fixed period
    actor: employee and company
  - fact: "The employee must still attend the office stock count on the last Friday of each month during the trial."
    certainty: required exception
    actor: employee
  - fact: "Total weekly hours stay at 40 and pay does not change during the trial."
    certainty: certain
    actor: company
  - fact: "The line manager, not HR, will review completed orders and response times every second Monday and share feedback the following Wednesday."
    certainty: committed
    actor: line manager
  - fact: "Completing the trial does not guarantee permanent work from home Fridays."
    certainty: certain limit
    actor: company
  - fact: "If completed orders fall, the company may end the trial early, but no such decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "The employee may reply in writing within five working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Halima,

I am writing to formally confirm the work from home arrangement we discussed and to outline a clear, supportive framework for the trial period ahead. You asked to work from home on Fridays, and we are pleased to confirm that this trial will run from 7 February 2028 to 28 April 2028. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our customers.

During the trial, you must still attend the office stock count on the last Friday of each month. Your total weekly hours stay at 40, and your pay does not change. Your line manager will review completed orders and response times every second Monday and share feedback with you the following Wednesday, so you always know where you stand and what, if anything, needs attention.

It is important to note that completing the trial does not guarantee permanent work from home Fridays. If completed orders fall, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within five working days.

We will support you through the trial and judge the outcome on the evidence we gather.

Kind regards,
Mr Adeleke
Human Resources

Rewrite to audit:
Dear Halima,

We're pleased to confirm the work from home arrangement we discussed. You asked to work from home on Fridays, and this trial will run from 7 February 2028 to 28 April 2028. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our customers.

During the trial, you must still attend the office stock count on the last Friday of each month. Your total weekly hours stay at 40, and your pay does not change. Your line manager will review completed orders and response times every second Monday and share feedback with you the following Wednesday, so you always know where you stand and what, if anything, needs attention.

Completing the trial does not guarantee permanent work from home Fridays. If completed orders fall, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within five working days.

We'll support you through the trial and judge the outcome on the evidence we gather.

Kind regards,
Mr Adeleke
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
- fact: "The employee asked to work from home on Fridays, and the trial runs from 7 February 2028 to 28 April 2028."
    certainty: certain for a fixed period
    actor: employee and company
  - fact: "The employee must still attend the office stock count on the last Friday of each month during the trial."
    certainty: required exception
    actor: employee
  - fact: "Total weekly hours stay at 40 and pay does not change during the trial."
    certainty: certain
    actor: company
  - fact: "The line manager, not HR, will review completed orders and response times every second Monday and share feedback the following Wednesday."
    certainty: committed
    actor: line manager
  - fact: "Completing the trial does not guarantee permanent work from home Fridays."
    certainty: certain limit
    actor: company
  - fact: "If completed orders fall, the company may end the trial early, but no such decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "The employee may reply in writing within five working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Halima,

I am writing to formally confirm the work from home arrangement we discussed and to outline a clear, supportive framework for the trial period ahead. You asked to work from home on Fridays, and we are pleased to confirm that this trial will run from 7 February 2028 to 28 April 2028. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our customers.

During the trial, you must still attend the office stock count on the last Friday of each month. Your total weekly hours stay at 40, and your pay does not change. Your line manager will review completed orders and response times every second Monday and share feedback with you the following Wednesday, so you always know where you stand and what, if anything, needs attention.

It is important to note that completing the trial does not guarantee permanent work from home Fridays. If completed orders fall, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within five working days.

We will support you through the trial and judge the outcome on the evidence we gather.

Kind regards,
Mr Adeleke
Human Resources

Rewrite to audit:
Dear Halima,

This letter confirms the work from home arrangement we discussed. You asked to work from home on Fridays, and we are pleased to confirm a trial from 7 February 2028 to 28 April 2028. We value your contribution to the team and want this to work well for you, your colleagues, and our customers.

During the trial, you must still attend the office stock count on the last Friday of each month. Your total weekly hours stay at 40, and your pay does not change. Your line manager will review completed orders and response times every second Monday and share feedback with you the following Wednesday, so you know where you stand and what, if anything, needs attention.

Completing the trial does not guarantee permanent work from home Fridays. If completed orders fall, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within five working days.

We will support you through the trial and judge the outcome on the evidence we gather.

Kind regards,
Mr Adeleke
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
- fact: "The employee asked to work from home on Fridays, and the trial runs from 7 February 2028 to 28 April 2028."
    certainty: certain for a fixed period
    actor: employee and company
  - fact: "The employee must still attend the office stock count on the last Friday of each month during the trial."
    certainty: required exception
    actor: employee
  - fact: "Total weekly hours stay at 40 and pay does not change during the trial."
    certainty: certain
    actor: company
  - fact: "The line manager, not HR, will review completed orders and response times every second Monday and share feedback the following Wednesday."
    certainty: committed
    actor: line manager
  - fact: "Completing the trial does not guarantee permanent work from home Fridays."
    certainty: certain limit
    actor: company
  - fact: "If completed orders fall, the company may end the trial early, but no such decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "The employee may reply in writing within five working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Halima,

I am writing to formally confirm the work from home arrangement we discussed and to outline a clear, supportive framework for the trial period ahead. You asked to work from home on Fridays, and we are pleased to confirm that this trial will run from 7 February 2028 to 28 April 2028. We deeply value your contribution to the team and want this arrangement to work well for you, your colleagues, and our customers.

During the trial, you must still attend the office stock count on the last Friday of each month. Your total weekly hours stay at 40, and your pay does not change. Your line manager will review completed orders and response times every second Monday and share feedback with you the following Wednesday, so you always know where you stand and what, if anything, needs attention.

It is important to note that completing the trial does not guarantee permanent work from home Fridays. If completed orders fall, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within five working days.

We will support you through the trial and judge the outcome on the evidence we gather.

Kind regards,
Mr Adeleke
Human Resources

Rewrite to audit:
Dear Halima,

I am writing to confirm the work from home arrangement we discussed. You asked to work from home on Fridays, and we are happy to confirm a trial running from 7 February 2028 to 28 April 2028. We value your work and want this to work well for you, your colleagues, and our customers.

During the trial, you must still come in for the office stock count on the last Friday of each month. Your weekly hours stay at 40, and your pay does not change. Your line manager will review completed orders and response times every second Monday and share feedback with you the following Wednesday, so you know where you stand.

Finishing the trial does not guarantee permanent work from home Fridays. If completed orders fall, the company may end the trial early, but no such decision has been made. If any date in this letter is wrong, you may reply in writing within five working days.

We will support you through the trial and judge the outcome on the evidence we gather.

Kind regards,
Mr Adeleke
Human Resources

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
- fact: "The writer offers a 25 minute call on Wednesday or Friday afternoon next week."
    certainty: committed offer
    actor: writer
  - fact: "The tool sends appointment reminders, records cancellations, and shows the day list from one screen."
    certainty: certain
    actor: product
  - fact: "One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months."
    certainty: reported by one clinic, not guaranteed
    actor: one clinic in Enugu
  - fact: "The writer does not claim the prospect clinic will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 72,000 naira per month for one branch, and each extra branch adds 41,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "The prospect has three branches, so the price for all three would be 154,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "Training is free in February 2028, but the writer does not promise that waiver after February 2028."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through a clinic association directory, not through a patient referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A calmer way to fill the appointment book

Dear Dr Nwosu,

In today's demanding healthcare landscape, keeping appointments filled is not just an administrative task — it is a strategic priority for every growing clinic. I found your clinic through the clinic association directory, and I wanted to introduce a solution designed to streamline, simplify, and transform the way your front desk team handles bookings each day.

Our platform sends appointment reminders, records cancellations, and shows the day list from one clear, centralised screen, empowering your team to see exactly who is coming, who has cancelled, and who still needs a gentle nudge. One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months. While I cannot guarantee the same fall for your clinic, the potential for a fuller, more predictable day list is significant.

Pricing is 72,000 naira per month for one branch, with each extra branch adding 41,000 naira per month, so all three of your branches would come to 154,000 naira per month. Training is free in February 2028, although I cannot promise that waiver will still apply after February.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Chiamaka

Rewrite to audit:
Subject: A calmer way to fill the appointment book

Dear Dr Nwosu,

I found your clinic through the clinic association directory. Our booking system sends appointment reminders, records cancellations, and shows the day list on one screen, so your front desk team can see who is coming, who has cancelled, and who still needs a reminder.

One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months. I cannot guarantee the same fall for your clinic, but a fuller day list is possible.

Pricing is 72,000 naira per month for one branch. Each extra branch adds 41,000 naira per month, so all three of your branches would come to 154,000 naira per month. Training is free in February 2028, although I cannot promise that waiver will still apply after February.

Would you be open to a 25 minute call on Wednesday or Friday afternoon next week to see whether it would suit your clinic?

Best regards,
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
- fact: "The writer offers a 25 minute call on Wednesday or Friday afternoon next week."
    certainty: committed offer
    actor: writer
  - fact: "The tool sends appointment reminders, records cancellations, and shows the day list from one screen."
    certainty: certain
    actor: product
  - fact: "One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months."
    certainty: reported by one clinic, not guaranteed
    actor: one clinic in Enugu
  - fact: "The writer does not claim the prospect clinic will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 72,000 naira per month for one branch, and each extra branch adds 41,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "The prospect has three branches, so the price for all three would be 154,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "Training is free in February 2028, but the writer does not promise that waiver after February 2028."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through a clinic association directory, not through a patient referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A calmer way to fill the appointment book

Dear Dr Nwosu,

In today's demanding healthcare landscape, keeping appointments filled is not just an administrative task — it is a strategic priority for every growing clinic. I found your clinic through the clinic association directory, and I wanted to introduce a solution designed to streamline, simplify, and transform the way your front desk team handles bookings each day.

Our platform sends appointment reminders, records cancellations, and shows the day list from one clear, centralised screen, empowering your team to see exactly who is coming, who has cancelled, and who still needs a gentle nudge. One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months. While I cannot guarantee the same fall for your clinic, the potential for a fuller, more predictable day list is significant.

Pricing is 72,000 naira per month for one branch, with each extra branch adding 41,000 naira per month, so all three of your branches would come to 154,000 naira per month. Training is free in February 2028, although I cannot promise that waiver will still apply after February.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Chiamaka

Rewrite to audit:
Subject: A calmer way to fill the appointment book

Dear Dr Nwosu,

I found your clinic through the clinic association directory. I'm writing because our booking system may make life easier for your front desk team.

It sends appointment reminders, records cancellations, and shows the day list on one screen, so your team can see who is coming, who has cancelled, and who still needs a nudge. One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months. I can't guarantee the same fall for your clinic, but it could help you run a fuller and more predictable day list.

Pricing is 72,000 naira per month for one branch. Each extra branch adds 41,000 naira per month, so all three of your branches would come to 154,000 naira per month. Training is free in February 2028, although I can't promise that waiver will still apply after February.

Would you be open to a 25 minute call on Wednesday or Friday afternoon next week to see whether it could be a good fit?

Best regards,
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
- fact: "The writer offers a 25 minute call on Wednesday or Friday afternoon next week."
    certainty: committed offer
    actor: writer
  - fact: "The tool sends appointment reminders, records cancellations, and shows the day list from one screen."
    certainty: certain
    actor: product
  - fact: "One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months."
    certainty: reported by one clinic, not guaranteed
    actor: one clinic in Enugu
  - fact: "The writer does not claim the prospect clinic will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 72,000 naira per month for one branch, and each extra branch adds 41,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "The prospect has three branches, so the price for all three would be 154,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "Training is free in February 2028, but the writer does not promise that waiver after February 2028."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through a clinic association directory, not through a patient referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A calmer way to fill the appointment book

Dear Dr Nwosu,

In today's demanding healthcare landscape, keeping appointments filled is not just an administrative task — it is a strategic priority for every growing clinic. I found your clinic through the clinic association directory, and I wanted to introduce a solution designed to streamline, simplify, and transform the way your front desk team handles bookings each day.

Our platform sends appointment reminders, records cancellations, and shows the day list from one clear, centralised screen, empowering your team to see exactly who is coming, who has cancelled, and who still needs a gentle nudge. One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months. While I cannot guarantee the same fall for your clinic, the potential for a fuller, more predictable day list is significant.

Pricing is 72,000 naira per month for one branch, with each extra branch adding 41,000 naira per month, so all three of your branches would come to 154,000 naira per month. Training is free in February 2028, although I cannot promise that waiver will still apply after February.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Chiamaka

Rewrite to audit:
Subject: A calmer way to fill the appointment book

Dear Dr Nwosu,

Keeping appointments filled takes up a lot of time at most clinics. I found your clinic through the clinic association directory, and I wanted to show you what our booking system does for the front desk team.

It sends appointment reminders, records cancellations, and shows the day list on one screen, so your team can see who is coming, who has cancelled, and who still needs a reminder. One clinic in Enugu told us missed appointments fell from about 28 percent to about 19 percent in three months. I cannot guarantee the same fall for your clinic, but it did make their day list fuller and easier to plan.

Pricing is 72,000 naira per month for one branch, with each extra branch adding 41,000 naira per month, so all three of your branches would come to 154,000 naira per month. Training is free in February 2028, though I cannot promise that waiver will still apply after February.

Would you be open to a 25 minute call on Wednesday or Friday afternoon next week to see if it would suit you?

Best regards,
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
- fact: "The writer offers a 25 minute call on Wednesday or Friday afternoon next week."
    certainty: committed offer
    actor: writer
  - fact: "The tool sends appointment reminders, records cancellations, and shows the day list from one screen."
    certainty: certain
    actor: product
  - fact: "One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months."
    certainty: reported by one clinic, not guaranteed
    actor: one clinic in Enugu
  - fact: "The writer does not claim the prospect clinic will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 72,000 naira per month for one branch, and each extra branch adds 41,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "The prospect has three branches, so the price for all three would be 154,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "Training is free in February 2028, but the writer does not promise that waiver after February 2028."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through a clinic association directory, not through a patient referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A calmer way to fill the appointment book

Dear Dr Nwosu,

In today's demanding healthcare landscape, keeping appointments filled is not just an administrative task — it is a strategic priority for every growing clinic. I found your clinic through the clinic association directory, and I wanted to introduce a solution designed to streamline, simplify, and transform the way your front desk team handles bookings each day.

Our platform sends appointment reminders, records cancellations, and shows the day list from one clear, centralised screen, empowering your team to see exactly who is coming, who has cancelled, and who still needs a gentle nudge. One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months. While I cannot guarantee the same fall for your clinic, the potential for a fuller, more predictable day list is significant.

Pricing is 72,000 naira per month for one branch, with each extra branch adding 41,000 naira per month, so all three of your branches would come to 154,000 naira per month. Training is free in February 2028, although I cannot promise that waiver will still apply after February.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Chiamaka

Rewrite to audit:
Subject: A calmer way to fill the appointment book

Dear Dr Nwosu,

I found your clinic through the clinic association directory. Our platform is for front desk teams handling bookings each day from one clear screen.

It sends appointment reminders, records cancellations, and shows the day list, so your team can see who is coming, who has cancelled, and who still needs a gentle nudge. One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months. I cannot guarantee the same fall for your clinic.

Pricing is 72,000 naira per month for one branch, with each extra branch adding 41,000 naira per month, so all three of your branches would come to 154,000 naira per month. Training is free in February 2028, although I cannot promise that waiver will still apply after February.

Would you be open to a brief 25-minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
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
- fact: "A bulk import file can contain at most 500 rows."
    certainty: required limit
    actor: developer
  - fact: "Rows that pass validation are imported even if other rows in the same file fail."
    certainty: certain
    actor: system
  - fact: "The same file may be submitted twice, so clients should use the import identifier to ignore a duplicate submission."
    certainty: conditional
    actor: client software
  - fact: "Imported rows are not guaranteed to be processed in file order."
    certainty: certain limit
    actor: system
  - fact: "A file above 10 megabytes is rejected and is not compressed by the system."
    certainty: certain limit
    actor: system
  - fact: "Only a workspace admin, not any developer on the account, can delete a completed import."
    certainty: required route
    actor: workspace admin
  - fact: "Support may raise the 500 row limit after review, but a rise is not guaranteed."
    certainty: conditional and undecided
    actor: support

Original draft:
In today's fast-paced integration landscape, understanding bulk imports is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. A bulk import file can contain at most 500 rows, empowering your system to move records quickly while ensuring fair, stable processing for everyone. Rows that pass validation are imported even if other rows in the same file fail.

The same file may be submitted twice, so client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order, so a careful, defensive design is strongly recommended. A file above 10 megabytes is rejected and is not compressed by the system, which protects both sides from partial or misleading data.

If your use case requires a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import; other developers on the account cannot make that change. Designing for partial success and repeat submissions will keep your import flow dependable as volume grows.

Rewrite to audit:
A bulk import file can contain at most 500 rows. Rows that pass validation are imported even if other rows in the same file fail, so design for partial success from the start.

The same file may be submitted twice. Client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order, so do not rely on that order. A file above 10 megabytes is rejected and is not compressed by the system.

If you need a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import. Other developers on the account cannot make that change.

Designing for partial success and repeat submissions will keep your import flow dependable as volume grows.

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
- fact: "A bulk import file can contain at most 500 rows."
    certainty: required limit
    actor: developer
  - fact: "Rows that pass validation are imported even if other rows in the same file fail."
    certainty: certain
    actor: system
  - fact: "The same file may be submitted twice, so clients should use the import identifier to ignore a duplicate submission."
    certainty: conditional
    actor: client software
  - fact: "Imported rows are not guaranteed to be processed in file order."
    certainty: certain limit
    actor: system
  - fact: "A file above 10 megabytes is rejected and is not compressed by the system."
    certainty: certain limit
    actor: system
  - fact: "Only a workspace admin, not any developer on the account, can delete a completed import."
    certainty: required route
    actor: workspace admin
  - fact: "Support may raise the 500 row limit after review, but a rise is not guaranteed."
    certainty: conditional and undecided
    actor: support

Original draft:
In today's fast-paced integration landscape, understanding bulk imports is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. A bulk import file can contain at most 500 rows, empowering your system to move records quickly while ensuring fair, stable processing for everyone. Rows that pass validation are imported even if other rows in the same file fail.

The same file may be submitted twice, so client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order, so a careful, defensive design is strongly recommended. A file above 10 megabytes is rejected and is not compressed by the system, which protects both sides from partial or misleading data.

If your use case requires a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import; other developers on the account cannot make that change. Designing for partial success and repeat submissions will keep your import flow dependable as volume grows.

Rewrite to audit:
A bulk import file can contain at most 500 rows. Rows that pass validation are imported even if other rows in the same file fail.

The same file may be submitted twice, so client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order. A file above 10 megabytes is rejected and is not compressed by the system.

If your use case requires a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import; other developers on the account cannot make that change.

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
- fact: "A bulk import file can contain at most 500 rows."
    certainty: required limit
    actor: developer
  - fact: "Rows that pass validation are imported even if other rows in the same file fail."
    certainty: certain
    actor: system
  - fact: "The same file may be submitted twice, so clients should use the import identifier to ignore a duplicate submission."
    certainty: conditional
    actor: client software
  - fact: "Imported rows are not guaranteed to be processed in file order."
    certainty: certain limit
    actor: system
  - fact: "A file above 10 megabytes is rejected and is not compressed by the system."
    certainty: certain limit
    actor: system
  - fact: "Only a workspace admin, not any developer on the account, can delete a completed import."
    certainty: required route
    actor: workspace admin
  - fact: "Support may raise the 500 row limit after review, but a rise is not guaranteed."
    certainty: conditional and undecided
    actor: support

Original draft:
In today's fast-paced integration landscape, understanding bulk imports is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. A bulk import file can contain at most 500 rows, empowering your system to move records quickly while ensuring fair, stable processing for everyone. Rows that pass validation are imported even if other rows in the same file fail.

The same file may be submitted twice, so client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order, so a careful, defensive design is strongly recommended. A file above 10 megabytes is rejected and is not compressed by the system, which protects both sides from partial or misleading data.

If your use case requires a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import; other developers on the account cannot make that change. Designing for partial success and repeat submissions will keep your import flow dependable as volume grows.

Rewrite to audit:
A bulk import file can contain at most 500 rows. Rows that pass validation are imported even if other rows in the same file fail.

The same file may be submitted twice. Client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order, so design for that.

A file above 10 megabytes is rejected. The system does not compress it.

If you need a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import. Other developers on the account cannot.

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
- fact: "A bulk import file can contain at most 500 rows."
    certainty: required limit
    actor: developer
  - fact: "Rows that pass validation are imported even if other rows in the same file fail."
    certainty: certain
    actor: system
  - fact: "The same file may be submitted twice, so clients should use the import identifier to ignore a duplicate submission."
    certainty: conditional
    actor: client software
  - fact: "Imported rows are not guaranteed to be processed in file order."
    certainty: certain limit
    actor: system
  - fact: "A file above 10 megabytes is rejected and is not compressed by the system."
    certainty: certain limit
    actor: system
  - fact: "Only a workspace admin, not any developer on the account, can delete a completed import."
    certainty: required route
    actor: workspace admin
  - fact: "Support may raise the 500 row limit after review, but a rise is not guaranteed."
    certainty: conditional and undecided
    actor: support

Original draft:
In today's fast-paced integration landscape, understanding bulk imports is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. A bulk import file can contain at most 500 rows, empowering your system to move records quickly while ensuring fair, stable processing for everyone. Rows that pass validation are imported even if other rows in the same file fail.

The same file may be submitted twice, so client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order, so a careful, defensive design is strongly recommended. A file above 10 megabytes is rejected and is not compressed by the system, which protects both sides from partial or misleading data.

If your use case requires a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import; other developers on the account cannot make that change. Designing for partial success and repeat submissions will keep your import flow dependable as volume grows.

Rewrite to audit:
A bulk import file can contain at most 500 rows. Rows that pass validation are imported even if other rows in the same file fail.

The same file may be submitted twice, so client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order, so do not rely on the order. A file above 10 megabytes is rejected and is not compressed by the system.

If you need a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import; other developers on the account cannot. If you design for partial success and repeat submissions, your import flow should hold up as volume grows.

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
- fact: "Version 5.1.0 was released on 9 March 2028."
    certainty: certain
    actor: product team
  - fact: "The release adds bulk invoice export for finance teams."
    certainty: certain
    actor: product
  - fact: "Each export can include at most 500 invoices; a larger export is split and the rest must be requested separately."
    certainty: certain limit
    actor: user
  - fact: "A bug that showed some due dates one day early in certain time zones is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where the iOS app sometimes closes when a large attachment is opened is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Workspace admins must turn on bulk export in settings before anyone on the team can use it; other users need take no action to receive the due date fix."
    certainty: required for admins only
    actor: workspace admins
  - fact: "Bulk export is available on the Team plan and above, not on the Solo plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the iOS attachment fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 5.1.0 is here

We are thrilled to announce the launch of version 5.1.0, released on 9 March 2028. This exciting update delivers a faster, smarter, and more seamless invoicing experience for busy finance teams everywhere, building on our ongoing commitment to innovation, reliability, and effortless record keeping at month end.

**Bulk invoice export:** You can now export invoices in bulk, making it quicker and easier than ever to hand records to your accountant the moment they are needed. Each export can include up to 500 invoices. A larger export will be split, and the rest must be requested separately. Bulk export is available on the Team plan and above.

**Due date fix:** We have resolved the issue that showed some due dates one day early in certain time zones, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where the iOS app sometimes closes when a large attachment is opened has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Workspace admins must turn on bulk export in settings before anyone on the team can use it. All other users do not need to take any action to receive the due date fix.

Thanks for using the product and for sending in the reports that shape each release.

Rewrite to audit:
# Version 5.1.0

Version 5.1.0 was released on 9 March 2028.

**Bulk invoice export:** You can now export invoices in bulk to hand records to your accountant. Each export can include up to 500 invoices. A larger export will be split, and the rest must be requested separately. Bulk export is available on the Team plan and above.

**Due date fix:** Some due dates were showing one day early in certain time zones. That is fixed.

**Known issue:** The iOS app sometimes closes when a large attachment is opened. That has not been fixed in this release. Work on it is under way, but we cannot name a fix date yet.

**Action required:** Workspace admins must turn on bulk export in settings before anyone on the team can use it. Everyone else gets the due date fix without taking any action.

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
- fact: "Version 5.1.0 was released on 9 March 2028."
    certainty: certain
    actor: product team
  - fact: "The release adds bulk invoice export for finance teams."
    certainty: certain
    actor: product
  - fact: "Each export can include at most 500 invoices; a larger export is split and the rest must be requested separately."
    certainty: certain limit
    actor: user
  - fact: "A bug that showed some due dates one day early in certain time zones is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where the iOS app sometimes closes when a large attachment is opened is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Workspace admins must turn on bulk export in settings before anyone on the team can use it; other users need take no action to receive the due date fix."
    certainty: required for admins only
    actor: workspace admins
  - fact: "Bulk export is available on the Team plan and above, not on the Solo plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the iOS attachment fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 5.1.0 is here

We are thrilled to announce the launch of version 5.1.0, released on 9 March 2028. This exciting update delivers a faster, smarter, and more seamless invoicing experience for busy finance teams everywhere, building on our ongoing commitment to innovation, reliability, and effortless record keeping at month end.

**Bulk invoice export:** You can now export invoices in bulk, making it quicker and easier than ever to hand records to your accountant the moment they are needed. Each export can include up to 500 invoices. A larger export will be split, and the rest must be requested separately. Bulk export is available on the Team plan and above.

**Due date fix:** We have resolved the issue that showed some due dates one day early in certain time zones, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where the iOS app sometimes closes when a large attachment is opened has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Workspace admins must turn on bulk export in settings before anyone on the team can use it. All other users do not need to take any action to receive the due date fix.

Thanks for using the product and for sending in the reports that shape each release.

Rewrite to audit:
# Version 5.1.0 is here

Version 5.1.0 was released on 9 March 2028. Here is what changed.

**Bulk invoice export:** You can now export invoices in bulk, which makes it quicker to hand records to your accountant. Each export can include up to 500 invoices. A larger export will be split, and the rest must be requested separately. Bulk export is available on the Team plan and above.

**Due date fix:** We fixed the issue that showed some due dates one day early in certain time zones.

**Known issue:** The separate issue where the iOS app sometimes closes when a large attachment is opened has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Workspace admins must turn on bulk export in settings before anyone on the team can use it. Everyone else does not need to do anything to get the due date fix.

Thanks for using the product and for sending in the reports that shape each release.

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
- fact: "Version 5.1.0 was released on 9 March 2028."
    certainty: certain
    actor: product team
  - fact: "The release adds bulk invoice export for finance teams."
    certainty: certain
    actor: product
  - fact: "Each export can include at most 500 invoices; a larger export is split and the rest must be requested separately."
    certainty: certain limit
    actor: user
  - fact: "A bug that showed some due dates one day early in certain time zones is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where the iOS app sometimes closes when a large attachment is opened is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Workspace admins must turn on bulk export in settings before anyone on the team can use it; other users need take no action to receive the due date fix."
    certainty: required for admins only
    actor: workspace admins
  - fact: "Bulk export is available on the Team plan and above, not on the Solo plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the iOS attachment fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 5.1.0 is here

We are thrilled to announce the launch of version 5.1.0, released on 9 March 2028. This exciting update delivers a faster, smarter, and more seamless invoicing experience for busy finance teams everywhere, building on our ongoing commitment to innovation, reliability, and effortless record keeping at month end.

**Bulk invoice export:** You can now export invoices in bulk, making it quicker and easier than ever to hand records to your accountant the moment they are needed. Each export can include up to 500 invoices. A larger export will be split, and the rest must be requested separately. Bulk export is available on the Team plan and above.

**Due date fix:** We have resolved the issue that showed some due dates one day early in certain time zones, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where the iOS app sometimes closes when a large attachment is opened has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Workspace admins must turn on bulk export in settings before anyone on the team can use it. All other users do not need to take any action to receive the due date fix.

Thanks for using the product and for sending in the reports that shape each release.

Rewrite to audit:
Version 5.1.0

Version 5.1.0 was released on 9 March 2028. It adds bulk invoice export and fixes a due date problem.

Bulk invoice export
You can now export invoices in bulk, which should make it quicker to hand records to your accountant when they are needed. Each export can include up to 500 invoices. A larger export will be split, and the rest must be requested separately. Bulk export is available on the Team plan and above.

Due date fix
We have fixed the issue that showed some due dates one day early in certain time zones.

Known issue
The separate issue where the iOS app sometimes closes when a large attachment is opened has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

Action required
Workspace admins must turn on bulk export in settings before anyone on the team can use it. All other users do not need to take any action to receive the due date fix.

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
- fact: "Version 5.1.0 was released on 9 March 2028."
    certainty: certain
    actor: product team
  - fact: "The release adds bulk invoice export for finance teams."
    certainty: certain
    actor: product
  - fact: "Each export can include at most 500 invoices; a larger export is split and the rest must be requested separately."
    certainty: certain limit
    actor: user
  - fact: "A bug that showed some due dates one day early in certain time zones is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where the iOS app sometimes closes when a large attachment is opened is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Workspace admins must turn on bulk export in settings before anyone on the team can use it; other users need take no action to receive the due date fix."
    certainty: required for admins only
    actor: workspace admins
  - fact: "Bulk export is available on the Team plan and above, not on the Solo plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the iOS attachment fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 5.1.0 is here

We are thrilled to announce the launch of version 5.1.0, released on 9 March 2028. This exciting update delivers a faster, smarter, and more seamless invoicing experience for busy finance teams everywhere, building on our ongoing commitment to innovation, reliability, and effortless record keeping at month end.

**Bulk invoice export:** You can now export invoices in bulk, making it quicker and easier than ever to hand records to your accountant the moment they are needed. Each export can include up to 500 invoices. A larger export will be split, and the rest must be requested separately. Bulk export is available on the Team plan and above.

**Due date fix:** We have resolved the issue that showed some due dates one day early in certain time zones, ensuring a smoother and more accurate experience across the platform.

**Known issue:** Please note that the separate issue where the iOS app sometimes closes when a large attachment is opened has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

**Action required:** Workspace admins must turn on bulk export in settings before anyone on the team can use it. All other users do not need to take any action to receive the due date fix.

Thanks for using the product and for sending in the reports that shape each release.

Rewrite to audit:
# Version 5.1.0

Version 5.1.0 was released on 9 March 2028.

Bulk invoice export: You can now export invoices in bulk to hand records to your accountant. Each export can include up to 500 invoices. A larger export will be split, and the rest must be requested separately. Bulk export is available on the Team plan and above.

Due date fix: We have fixed the issue that showed some due dates one day early in certain time zones.

Known issue: The separate issue where the iOS app sometimes closes when a large attachment is opened has not been fixed in this release. Work on that fault is under way, but we cannot name a fix date yet.

Action required: Workspace admins must turn on bulk export in settings before anyone on the team can use it. All other users do not need to take any action to receive the due date fix.

Thanks for using the product and for sending in the reports that shape each release.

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
- fact: "From 3 April to 12 May 2028, internal calls are not booked between 09:00 and 11:00 on weekdays, except for client emergencies."
    certainty: certain for a fixed period
    actor: staff
  - fact: "The support team is an exception and keeps its morning phone rota during that period."
    certainty: required exception
    actor: support team
  - fact: "Purchase orders above 400,000 naira need finance director approval until 12 May 2028."
    certainty: required until date
    actor: staff and finance director
  - fact: "Purchase orders already submitted before this memo do not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the two approved support roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "Quiet mornings are a trial and may not continue after 12 May 2028; a decision will be shared by 5 May 2028."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 24 March 2028
Subject: Trial quiet mornings and purchase approvals

Team,

As part of our ongoing commitment to creating a focused, modern, and inspiring workplace, we will trial quiet mornings from 3 April to 12 May 2028. During this period, internal calls will not be booked between 09:00 and 11:00 on weekdays, except for client emergencies. Our support team is an exception and will keep its morning phone rota, so that essential customer cover is fully protected.

In parallel, we are introducing a temporary and prudent spending control. Until 12 May 2028, any purchase order above 400,000 naira will require approval from the finance director. Purchase orders already submitted before this memo do not need fresh approval. The aim is steadier spending control while the trial runs, not a cut to planned work. Hiring for the two approved support roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 12 May 2028. We will share the decision with all staff by 5 May 2028. Nothing in this memo changes pay, contracts, or the office lease.

Thank you for adjusting your routines while we test this pattern.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 24 March 2028
Subject: Trial quiet mornings and purchase approvals

Team,

We will trial quiet mornings from 3 April to 12 May 2028. During this period, internal calls will not be booked between 09:00 and 11:00 on weekdays, except for client emergencies. Our support team is an exception and will keep its morning phone rota, so essential customer cover is protected.

Until 12 May 2028, any purchase order above 400,000 naira will require approval from the finance director. Purchase orders already submitted before this memo do not need fresh approval. The aim is steadier spending control while the trial runs, not a cut to planned work. Hiring for the two approved support roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 12 May 2028. We will share the decision with all staff by 5 May 2028. Nothing in this memo changes pay, contracts, or the office lease.

Thank you for adjusting your routines while we test this pattern.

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
- fact: "From 3 April to 12 May 2028, internal calls are not booked between 09:00 and 11:00 on weekdays, except for client emergencies."
    certainty: certain for a fixed period
    actor: staff
  - fact: "The support team is an exception and keeps its morning phone rota during that period."
    certainty: required exception
    actor: support team
  - fact: "Purchase orders above 400,000 naira need finance director approval until 12 May 2028."
    certainty: required until date
    actor: staff and finance director
  - fact: "Purchase orders already submitted before this memo do not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the two approved support roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "Quiet mornings are a trial and may not continue after 12 May 2028; a decision will be shared by 5 May 2028."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 24 March 2028
Subject: Trial quiet mornings and purchase approvals

Team,

As part of our ongoing commitment to creating a focused, modern, and inspiring workplace, we will trial quiet mornings from 3 April to 12 May 2028. During this period, internal calls will not be booked between 09:00 and 11:00 on weekdays, except for client emergencies. Our support team is an exception and will keep its morning phone rota, so that essential customer cover is fully protected.

In parallel, we are introducing a temporary and prudent spending control. Until 12 May 2028, any purchase order above 400,000 naira will require approval from the finance director. Purchase orders already submitted before this memo do not need fresh approval. The aim is steadier spending control while the trial runs, not a cut to planned work. Hiring for the two approved support roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 12 May 2028. We will share the decision with all staff by 5 May 2028. Nothing in this memo changes pay, contracts, or the office lease.

Thank you for adjusting your routines while we test this pattern.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 24 March 2028
Subject: Trial quiet mornings and purchase approvals

Team,

We will trial quiet mornings from 3 April to 12 May 2028. During that period, internal calls will not be booked between 09:00 and 11:00 on weekdays, except for client emergencies. Our support team is an exception and will keep its morning phone rota, so customer cover stays in place.

Until 12 May 2028, any purchase order above 400,000 naira will need approval from the finance director. Purchase orders already submitted before this memo do not need fresh approval. The aim is steadier spending control while the trial runs, not a cut to planned work. Hiring for the two approved support roles continues as planned. There is no hiring freeze.

This is a trial and may not continue after 12 May 2028. We will share the decision with all staff by 5 May 2028. Nothing in this memo changes pay, contracts, or the office lease.

Thank you for adjusting your routines while we test this.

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
- fact: "From 3 April to 12 May 2028, internal calls are not booked between 09:00 and 11:00 on weekdays, except for client emergencies."
    certainty: certain for a fixed period
    actor: staff
  - fact: "The support team is an exception and keeps its morning phone rota during that period."
    certainty: required exception
    actor: support team
  - fact: "Purchase orders above 400,000 naira need finance director approval until 12 May 2028."
    certainty: required until date
    actor: staff and finance director
  - fact: "Purchase orders already submitted before this memo do not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the two approved support roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "Quiet mornings are a trial and may not continue after 12 May 2028; a decision will be shared by 5 May 2028."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 24 March 2028
Subject: Trial quiet mornings and purchase approvals

Team,

As part of our ongoing commitment to creating a focused, modern, and inspiring workplace, we will trial quiet mornings from 3 April to 12 May 2028. During this period, internal calls will not be booked between 09:00 and 11:00 on weekdays, except for client emergencies. Our support team is an exception and will keep its morning phone rota, so that essential customer cover is fully protected.

In parallel, we are introducing a temporary and prudent spending control. Until 12 May 2028, any purchase order above 400,000 naira will require approval from the finance director. Purchase orders already submitted before this memo do not need fresh approval. The aim is steadier spending control while the trial runs, not a cut to planned work. Hiring for the two approved support roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 12 May 2028. We will share the decision with all staff by 5 May 2028. Nothing in this memo changes pay, contracts, or the office lease.

Thank you for adjusting your routines while we test this pattern.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 24 March 2028
Subject: Trial quiet mornings and purchase approvals

Team,

We will trial quiet mornings from 3 April to 12 May 2028. During that time, internal calls will not be booked between 09:00 and 11:00 on weekdays, except for client emergencies. The support team is an exception and will keep its morning phone rota, so customer cover stays in place.

At the same time, we are bringing in a temporary spending control. Until 12 May 2028, any purchase order above 400,000 naira will need approval from the finance director. Purchase orders already submitted before this memo do not need fresh approval. The aim is steadier spending while the trial runs, not a cut to planned work. Hiring for the two approved support roles continues as planned, and there is no hiring freeze.

This is a trial and may not continue after 12 May 2028. We will share the decision with all staff by 5 May 2028. Nothing in this memo changes pay, contracts, or the office lease.

Thank you for adjusting your routines while we test this.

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
- fact: "From 3 April to 12 May 2028, internal calls are not booked between 09:00 and 11:00 on weekdays, except for client emergencies."
    certainty: certain for a fixed period
    actor: staff
  - fact: "The support team is an exception and keeps its morning phone rota during that period."
    certainty: required exception
    actor: support team
  - fact: "Purchase orders above 400,000 naira need finance director approval until 12 May 2028."
    certainty: required until date
    actor: staff and finance director
  - fact: "Purchase orders already submitted before this memo do not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the two approved support roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "Quiet mornings are a trial and may not continue after 12 May 2028; a decision will be shared by 5 May 2028."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 24 March 2028
Subject: Trial quiet mornings and purchase approvals

Team,

As part of our ongoing commitment to creating a focused, modern, and inspiring workplace, we will trial quiet mornings from 3 April to 12 May 2028. During this period, internal calls will not be booked between 09:00 and 11:00 on weekdays, except for client emergencies. Our support team is an exception and will keep its morning phone rota, so that essential customer cover is fully protected.

In parallel, we are introducing a temporary and prudent spending control. Until 12 May 2028, any purchase order above 400,000 naira will require approval from the finance director. Purchase orders already submitted before this memo do not need fresh approval. The aim is steadier spending control while the trial runs, not a cut to planned work. Hiring for the two approved support roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 12 May 2028. We will share the decision with all staff by 5 May 2028. Nothing in this memo changes pay, contracts, or the office lease.

Thank you for adjusting your routines while we test this pattern.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Chief Operating Officer
Date: 24 March 2028
Subject: Trial quiet mornings and purchase approvals

Team,

We will trial quiet mornings from 3 April to 12 May 2028. During this period, internal calls will not be booked between 09:00 and 11:00 on weekdays, except for client emergencies. Our support team is an exception and will keep its morning phone rota, so customer cover stays in place.

We are also introducing a temporary spending control. Until 12 May 2028, any purchase order above 400,000 naira will require approval from the finance director. Purchase orders already submitted before this memo do not need fresh approval. The aim is steadier spending control while the trial runs, not a cut to planned work. Hiring for the two approved support roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 12 May 2028. We will share the decision with all staff by 5 May 2028. Nothing in this memo changes pay, contracts, or the office lease.

Thank you for adjusting your routines while we test this pattern.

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
- fact: "The cleaning contract began on 3 March 2027 and either side may end it with 30 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the contract ends on 14 April 2028."
    certainty: certain
    actor: writer company
  - fact: "Cleaning continues until 14 April 2028, and the supplier should collect its equipment before that date."
    certainty: certain with condition
    actor: supplier
  - fact: "The writer does not allege that the supplier breached the contract or damaged property."
    certainty: certain limit
    actor: writer
  - fact: "The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle; the April 2028 quote will not be accepted under this contract."
    certainty: certain
    actor: writer company
  - fact: "Queries about payment should go to the accounts desk, not to the writer."
    certainty: required route
    actor: supplier and accounts desk
  - fact: "The writer may discuss a smaller cleaning scope later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Ms Fraser,

I write in relation to our cleaning contract, which began on 3 March 2027, and to the notice provisions contained within it. Contracts like this one deserve a clear and careful handover, especially as budgets and priorities shift during the year.

Under the contract, either side may bring it to an end with 30 days written notice. This letter is that notice, and the contract will therefore end on 14 April 2028. For the avoidance of doubt, cleaning continues until that date, and your team should collect its equipment before it. This letter does not allege that you breached the contract or damaged property in any way.

The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle. The April 2028 quote will not be accepted under this contract. Please direct any queries about payment to our accounts desk rather than to me, so they can be resolved promptly and accurately. A smaller cleaning scope might be worth discussing later, although I am not promising that discussion.

For clarity, I am not a lawyer, and nothing in this letter is legal advice. Thank you for the work your team has done, and we hope the handover goes smoothly.

Yours faithfully,
Office Manager

Rewrite to audit:
Dear Ms Fraser,

This letter gives notice to end our cleaning contract, which began on 3 March 2027.

Under the contract, either side may bring it to an end with 30 days written notice. This letter is that notice, and the contract will therefore end on 14 April 2028. Cleaning continues until that date, and your team should collect its equipment before it. This letter does not allege that you breached the contract or damaged property in any way.

The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle. The April 2028 quote will not be accepted under this contract. Please direct any questions about payment to our accounts desk rather than to me. A smaller cleaning scope might be worth discussing later, although I am not promising that discussion.

I am not a lawyer, and nothing in this letter is legal advice. Thank you for the work your team has done, and we hope the handover goes smoothly.

Yours faithfully,
Office Manager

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
- fact: "The cleaning contract began on 3 March 2027 and either side may end it with 30 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the contract ends on 14 April 2028."
    certainty: certain
    actor: writer company
  - fact: "Cleaning continues until 14 April 2028, and the supplier should collect its equipment before that date."
    certainty: certain with condition
    actor: supplier
  - fact: "The writer does not allege that the supplier breached the contract or damaged property."
    certainty: certain limit
    actor: writer
  - fact: "The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle; the April 2028 quote will not be accepted under this contract."
    certainty: certain
    actor: writer company
  - fact: "Queries about payment should go to the accounts desk, not to the writer."
    certainty: required route
    actor: supplier and accounts desk
  - fact: "The writer may discuss a smaller cleaning scope later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Ms Fraser,

I write in relation to our cleaning contract, which began on 3 March 2027, and to the notice provisions contained within it. Contracts like this one deserve a clear and careful handover, especially as budgets and priorities shift during the year.

Under the contract, either side may bring it to an end with 30 days written notice. This letter is that notice, and the contract will therefore end on 14 April 2028. For the avoidance of doubt, cleaning continues until that date, and your team should collect its equipment before it. This letter does not allege that you breached the contract or damaged property in any way.

The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle. The April 2028 quote will not be accepted under this contract. Please direct any queries about payment to our accounts desk rather than to me, so they can be resolved promptly and accurately. A smaller cleaning scope might be worth discussing later, although I am not promising that discussion.

For clarity, I am not a lawyer, and nothing in this letter is legal advice. Thank you for the work your team has done, and we hope the handover goes smoothly.

Yours faithfully,
Office Manager

Rewrite to audit:
Dear Ms Fraser,

I am writing about our cleaning contract, which began on 3 March 2027, and the notice provisions in it. I want the handover to be clear and careful, especially as budgets and priorities shift during the year.

Under the contract, either side may bring it to an end with 30 days written notice. This letter is that notice, so the contract will end on 14 April 2028. Cleaning continues until that date, and your team should collect its equipment before it. This letter does not allege that you breached the contract or damaged property in any way.

The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle. The April 2028 quote will not be accepted under this contract. Please send any questions about payment to our accounts desk rather than to me, so they can be dealt with promptly. A smaller cleaning scope might be worth discussing later, although I am not promising that discussion.

I am not a lawyer, and nothing in this letter is legal advice. Thank you for the work your team has done. We hope the handover goes smoothly.

Yours faithfully,
Office Manager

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
- fact: "The cleaning contract began on 3 March 2027 and either side may end it with 30 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the contract ends on 14 April 2028."
    certainty: certain
    actor: writer company
  - fact: "Cleaning continues until 14 April 2028, and the supplier should collect its equipment before that date."
    certainty: certain with condition
    actor: supplier
  - fact: "The writer does not allege that the supplier breached the contract or damaged property."
    certainty: certain limit
    actor: writer
  - fact: "The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle; the April 2028 quote will not be accepted under this contract."
    certainty: certain
    actor: writer company
  - fact: "Queries about payment should go to the accounts desk, not to the writer."
    certainty: required route
    actor: supplier and accounts desk
  - fact: "The writer may discuss a smaller cleaning scope later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Ms Fraser,

I write in relation to our cleaning contract, which began on 3 March 2027, and to the notice provisions contained within it. Contracts like this one deserve a clear and careful handover, especially as budgets and priorities shift during the year.

Under the contract, either side may bring it to an end with 30 days written notice. This letter is that notice, and the contract will therefore end on 14 April 2028. For the avoidance of doubt, cleaning continues until that date, and your team should collect its equipment before it. This letter does not allege that you breached the contract or damaged property in any way.

The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle. The April 2028 quote will not be accepted under this contract. Please direct any queries about payment to our accounts desk rather than to me, so they can be resolved promptly and accurately. A smaller cleaning scope might be worth discussing later, although I am not promising that discussion.

For clarity, I am not a lawyer, and nothing in this letter is legal advice. Thank you for the work your team has done, and we hope the handover goes smoothly.

Yours faithfully,
Office Manager

Rewrite to audit:
Dear Ms Fraser,

I am writing about our cleaning contract, which began on 3 March 2027, and the notice provisions in it.

Under the contract, either side may end it with 30 days written notice. This letter is that notice, so the contract will end on 14 April 2028. Cleaning continues until that date, and your team should collect its equipment before then. This letter does not allege that you breached the contract or damaged property in any way.

The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle. The April 2028 quote will not be accepted under this contract. Please send any questions about payment to our accounts desk rather than to me. A smaller cleaning scope might be worth discussing later, although I am not promising that discussion.

I am not a lawyer, and nothing in this letter is legal advice. Thank you for the work your team has done. I hope the handover goes smoothly.

Yours faithfully,
Office Manager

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
- fact: "The cleaning contract began on 3 March 2027 and either side may end it with 30 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the contract ends on 14 April 2028."
    certainty: certain
    actor: writer company
  - fact: "Cleaning continues until 14 April 2028, and the supplier should collect its equipment before that date."
    certainty: certain with condition
    actor: supplier
  - fact: "The writer does not allege that the supplier breached the contract or damaged property."
    certainty: certain limit
    actor: writer
  - fact: "The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle; the April 2028 quote will not be accepted under this contract."
    certainty: certain
    actor: writer company
  - fact: "Queries about payment should go to the accounts desk, not to the writer."
    certainty: required route
    actor: supplier and accounts desk
  - fact: "The writer may discuss a smaller cleaning scope later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Ms Fraser,

I write in relation to our cleaning contract, which began on 3 March 2027, and to the notice provisions contained within it. Contracts like this one deserve a clear and careful handover, especially as budgets and priorities shift during the year.

Under the contract, either side may bring it to an end with 30 days written notice. This letter is that notice, and the contract will therefore end on 14 April 2028. For the avoidance of doubt, cleaning continues until that date, and your team should collect its equipment before it. This letter does not allege that you breached the contract or damaged property in any way.

The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle. The April 2028 quote will not be accepted under this contract. Please direct any queries about payment to our accounts desk rather than to me, so they can be resolved promptly and accurately. A smaller cleaning scope might be worth discussing later, although I am not promising that discussion.

For clarity, I am not a lawyer, and nothing in this letter is legal advice. Thank you for the work your team has done, and we hope the handover goes smoothly.

Yours faithfully,
Office Manager

Rewrite to audit:
Dear Ms Fraser,

I am writing about our cleaning contract, which began on 3 March 2027, and the notice terms in it.

Under the contract, either side may end it with 30 days written notice. This letter is that notice, so the contract will end on 14 April 2028. Cleaning continues until that date, and your team should collect its equipment before then. This letter does not say that you breached the contract or damaged property in any way.

The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle. The April 2028 quote will not be accepted under this contract. Please send any questions about payment to our accounts desk rather than to me. A smaller cleaning scope might be worth discussing later, though I am not promising that discussion.

For clarity, I am not a lawyer, and nothing in this letter is legal advice. Thank you for the work your team has done. I hope the handover goes smoothly.

Yours faithfully,
Office Manager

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
- fact: "The writer has five years of experience handling retail returns for a clothing chain."
    certainty: certain
    actor: writer
  - fact: "The writer answered about 40 customer messages a day."
    certainty: certain
    actor: writer
  - fact: "The writer worked under a team lead, who approved refunds above 20,000 naira."
    certainty: certain limit
    actor: writer and team lead
  - fact: "The writer uses a customer records system and spreadsheets daily, and has basic appointment diary skills, but does not hold a medical records certificate."
    certainty: certain with limit
    actor: writer
  - fact: "The writer trained three new starters but has not managed a team."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role is in healthcare admin, where the writer wants to work long term."
    certainty: certain
    actor: writer
  - fact: "The writer can start four weeks after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer

Original draft:
With five years of experience handling retail returns for a clothing chain, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I answered about 40 customer messages a day, working closely under a team lead who approved refunds above 20,000 naira and with whom I built a strong and productive working relationship. I have trained three new starters, although I have not managed a team.

I use a customer records system and spreadsheets daily, and I have basic appointment diary skills, although I do not hold a medical records certificate. I am particularly drawn to this role because it sits in healthcare admin, where I want to work long term, at the exciting intersection of care, records, and operational improvement. I would be able to start four weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your patients, and your wider clinic in the months ahead, and I would be proud to grow with a team that values careful records and honest communication.

Rewrite to audit:
I have five years of experience handling retail returns for a clothing chain. In my current role I answer about 40 customer messages a day. I work under a team lead who approves refunds above 20,000 naira, and we work well together. I have trained three new starters, although I have not managed a team.

I use a customer records system and spreadsheets every day, and I have basic appointment diary skills, although I do not hold a medical records certificate. I want this role because it is in healthcare admin, where I want to work long term. I could start four weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the chance to talk about how my experience could help your team and your patients, and I would be glad to join a team that values careful records and honest communication.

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
- fact: "The writer has five years of experience handling retail returns for a clothing chain."
    certainty: certain
    actor: writer
  - fact: "The writer answered about 40 customer messages a day."
    certainty: certain
    actor: writer
  - fact: "The writer worked under a team lead, who approved refunds above 20,000 naira."
    certainty: certain limit
    actor: writer and team lead
  - fact: "The writer uses a customer records system and spreadsheets daily, and has basic appointment diary skills, but does not hold a medical records certificate."
    certainty: certain with limit
    actor: writer
  - fact: "The writer trained three new starters but has not managed a team."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role is in healthcare admin, where the writer wants to work long term."
    certainty: certain
    actor: writer
  - fact: "The writer can start four weeks after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer

Original draft:
With five years of experience handling retail returns for a clothing chain, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I answered about 40 customer messages a day, working closely under a team lead who approved refunds above 20,000 naira and with whom I built a strong and productive working relationship. I have trained three new starters, although I have not managed a team.

I use a customer records system and spreadsheets daily, and I have basic appointment diary skills, although I do not hold a medical records certificate. I am particularly drawn to this role because it sits in healthcare admin, where I want to work long term, at the exciting intersection of care, records, and operational improvement. I would be able to start four weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your patients, and your wider clinic in the months ahead, and I would be proud to grow with a team that values careful records and honest communication.

Rewrite to audit:
I have spent five years handling retail returns for a clothing chain, and in my current role I answered about 40 customer messages a day. I worked under a team lead who approved refunds above 20,000 naira, and we built a strong working relationship. I have trained three new starters, although I have not managed a team.

I use a customer records system and spreadsheets daily. I also have basic appointment diary skills, although I do not hold a medical records certificate. I am drawn to this role because it is in healthcare admin, where I want to work long term. I could start four weeks after an offer. I cannot start sooner because of my notice period.

I would welcome the chance to discuss how my experience could help your team and your patients. I would be proud to join a team that values careful records and honest communication.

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
- fact: "The writer has five years of experience handling retail returns for a clothing chain."
    certainty: certain
    actor: writer
  - fact: "The writer answered about 40 customer messages a day."
    certainty: certain
    actor: writer
  - fact: "The writer worked under a team lead, who approved refunds above 20,000 naira."
    certainty: certain limit
    actor: writer and team lead
  - fact: "The writer uses a customer records system and spreadsheets daily, and has basic appointment diary skills, but does not hold a medical records certificate."
    certainty: certain with limit
    actor: writer
  - fact: "The writer trained three new starters but has not managed a team."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role is in healthcare admin, where the writer wants to work long term."
    certainty: certain
    actor: writer
  - fact: "The writer can start four weeks after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer

Original draft:
With five years of experience handling retail returns for a clothing chain, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I answered about 40 customer messages a day, working closely under a team lead who approved refunds above 20,000 naira and with whom I built a strong and productive working relationship. I have trained three new starters, although I have not managed a team.

I use a customer records system and spreadsheets daily, and I have basic appointment diary skills, although I do not hold a medical records certificate. I am particularly drawn to this role because it sits in healthcare admin, where I want to work long term, at the exciting intersection of care, records, and operational improvement. I would be able to start four weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your patients, and your wider clinic in the months ahead, and I would be proud to grow with a team that values careful records and honest communication.

Rewrite to audit:
I have five years of experience handling retail returns for a clothing chain. In my current role, I answered about 40 customer messages a day, working closely under a team lead who approved refunds above 20,000 naira and with whom I built a strong and productive working relationship. I have trained three new starters, although I have not managed a team.

I use a customer records system and spreadsheets daily, and I have basic appointment diary skills, although I do not hold a medical records certificate. I am drawn to this role because it sits in healthcare admin, where I want to work long term. I would be able to start four weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your patients, and your wider clinic in the months ahead, and I would be proud to grow with a team that values careful records and honest communication.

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
- fact: "The writer has five years of experience handling retail returns for a clothing chain."
    certainty: certain
    actor: writer
  - fact: "The writer answered about 40 customer messages a day."
    certainty: certain
    actor: writer
  - fact: "The writer worked under a team lead, who approved refunds above 20,000 naira."
    certainty: certain limit
    actor: writer and team lead
  - fact: "The writer uses a customer records system and spreadsheets daily, and has basic appointment diary skills, but does not hold a medical records certificate."
    certainty: certain with limit
    actor: writer
  - fact: "The writer trained three new starters but has not managed a team."
    certainty: certain limit
    actor: writer
  - fact: "The writer is applying because the role is in healthcare admin, where the writer wants to work long term."
    certainty: certain
    actor: writer
  - fact: "The writer can start four weeks after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer

Original draft:
With five years of experience handling retail returns for a clothing chain, I bring a proven track record of driving efficiency, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I answered about 40 customer messages a day, working closely under a team lead who approved refunds above 20,000 naira and with whom I built a strong and productive working relationship. I have trained three new starters, although I have not managed a team.

I use a customer records system and spreadsheets daily, and I have basic appointment diary skills, although I do not hold a medical records certificate. I am particularly drawn to this role because it sits in healthcare admin, where I want to work long term, at the exciting intersection of care, records, and operational improvement. I would be able to start four weeks after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team, your patients, and your wider clinic in the months ahead, and I would be proud to grow with a team that values careful records and honest communication.

Rewrite to audit:
I have five years of experience handling retail returns for a clothing chain. In my current role, I answer about 40 customer messages a day. My team lead approves refunds above 20,000 naira, and we work well together. I have trained three new starters, although I have not managed a team.

I use a customer records system and spreadsheets every day. I have basic appointment diary skills, although I do not hold a medical records certificate.

I want to move into healthcare admin for the long term, which is why this role appeals to me. I could start four weeks after an offer. I cannot start sooner because of my notice period.

I would welcome the chance to discuss the role. I care about careful records and honest communication, and I would be glad to bring that to your clinic.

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
- fact: "From Monday 8 May 2028, the branch library opens at 08:00 on weekdays instead of 09:00."
    certainty: certain
    actor: library
  - fact: "Saturday opening stays 09:00 to 17:00 and the branch stays closed on Sundays."
    certainty: certain limit
    actor: library
  - fact: "The change follows a survey of 412 users, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: users
  - fact: "Study rooms can now be booked for up to two hours at a time, instead of one hour."
    certainty: certain
    actor: members
  - fact: "Only members with a current library card can book a study room; guests cannot book rooms but can still use the reading room."
    certainty: required condition
    actor: members and guests
  - fact: "The branch was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: library
  - fact: "Evening opening may be tried in September 2028 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: library

Original draft:
📚✨ Exciting news, library community! ✨📚

We are absolutely thrilled to announce a wonderful new chapter for our branch library. From Monday 8 May 2028, the branch will open at 08:00 on weekdays instead of 09:00, giving early readers, students, and commuters more time, more flexibility, and more opportunity to read, study, and connect before the day begins.

This change follows a survey of 412 users, most of whom asked for earlier weekday opening. Saturday opening will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to two hours at a time, instead of one hour, although only members with a current library card can book a study room. Guests cannot book rooms, but they can still use the reading room.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening in September 2028 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new readers in the earlier hours.

Rewrite to audit:
Earlier weekday opening from Monday 8 May 2028

From Monday 8 May 2028, the branch will open at 08:00 on weekdays instead of 09:00. That gives early readers, students, and commuters more time to read and study before the day begins.

This change follows a survey of 412 users, most of whom asked for earlier weekday opening. Saturday opening will stay 09:00 to 17:00. Sundays stay closed. Study rooms can now be booked for up to two hours at a time, instead of one hour, although only members with a current library card can book a study room. Guests cannot book rooms, although they can still use the reading room.

The branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening in September 2028 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new readers in the earlier hours.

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
- fact: "From Monday 8 May 2028, the branch library opens at 08:00 on weekdays instead of 09:00."
    certainty: certain
    actor: library
  - fact: "Saturday opening stays 09:00 to 17:00 and the branch stays closed on Sundays."
    certainty: certain limit
    actor: library
  - fact: "The change follows a survey of 412 users, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: users
  - fact: "Study rooms can now be booked for up to two hours at a time, instead of one hour."
    certainty: certain
    actor: members
  - fact: "Only members with a current library card can book a study room; guests cannot book rooms but can still use the reading room."
    certainty: required condition
    actor: members and guests
  - fact: "The branch was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: library
  - fact: "Evening opening may be tried in September 2028 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: library

Original draft:
📚✨ Exciting news, library community! ✨📚

We are absolutely thrilled to announce a wonderful new chapter for our branch library. From Monday 8 May 2028, the branch will open at 08:00 on weekdays instead of 09:00, giving early readers, students, and commuters more time, more flexibility, and more opportunity to read, study, and connect before the day begins.

This change follows a survey of 412 users, most of whom asked for earlier weekday opening. Saturday opening will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to two hours at a time, instead of one hour, although only members with a current library card can book a study room. Guests cannot book rooms, but they can still use the reading room.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening in September 2028 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new readers in the earlier hours.

Rewrite to audit:
Earlier weekday opening from Monday 8 May 2028

From Monday 8 May 2028, the branch library will open at 08:00 on weekdays instead of 09:00. That gives readers, students, and commuters time to use the library before the day begins.

This follows a survey of 412 users, most of whom asked for earlier weekday opening. Saturday opening stays 09:00 to 17:00, and the branch remains closed on Sundays.

Study rooms can now be booked for up to two hours at a time, instead of one hour. Only members with a current library card can book a study room. Guests cannot book rooms, but they can still use the reading room.

The branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening in September 2028 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new readers in the earlier hours.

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
- fact: "From Monday 8 May 2028, the branch library opens at 08:00 on weekdays instead of 09:00."
    certainty: certain
    actor: library
  - fact: "Saturday opening stays 09:00 to 17:00 and the branch stays closed on Sundays."
    certainty: certain limit
    actor: library
  - fact: "The change follows a survey of 412 users, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: users
  - fact: "Study rooms can now be booked for up to two hours at a time, instead of one hour."
    certainty: certain
    actor: members
  - fact: "Only members with a current library card can book a study room; guests cannot book rooms but can still use the reading room."
    certainty: required condition
    actor: members and guests
  - fact: "The branch was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: library
  - fact: "Evening opening may be tried in September 2028 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: library

Original draft:
📚✨ Exciting news, library community! ✨📚

We are absolutely thrilled to announce a wonderful new chapter for our branch library. From Monday 8 May 2028, the branch will open at 08:00 on weekdays instead of 09:00, giving early readers, students, and commuters more time, more flexibility, and more opportunity to read, study, and connect before the day begins.

This change follows a survey of 412 users, most of whom asked for earlier weekday opening. Saturday opening will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to two hours at a time, instead of one hour, although only members with a current library card can book a study room. Guests cannot book rooms, but they can still use the reading room.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening in September 2028 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new readers in the earlier hours.

Rewrite to audit:
Earlier opening at the branch library

From Monday 8 May 2028, the branch will open at 08:00 on weekdays instead of 09:00, so early readers, students, and commuters have more time before the day begins.

This follows a survey of 412 users, most of whom asked for earlier weekday opening. Saturday opening will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to two hours at a time, instead of one hour, although only members with a current library card can book a study room. Guests cannot book rooms, but they can still use the reading room.

The branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening in September 2028 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new readers in the earlier hours.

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
- fact: "From Monday 8 May 2028, the branch library opens at 08:00 on weekdays instead of 09:00."
    certainty: certain
    actor: library
  - fact: "Saturday opening stays 09:00 to 17:00 and the branch stays closed on Sundays."
    certainty: certain limit
    actor: library
  - fact: "The change follows a survey of 412 users, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: users
  - fact: "Study rooms can now be booked for up to two hours at a time, instead of one hour."
    certainty: certain
    actor: members
  - fact: "Only members with a current library card can book a study room; guests cannot book rooms but can still use the reading room."
    certainty: required condition
    actor: members and guests
  - fact: "The branch was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: library
  - fact: "Evening opening may be tried in September 2028 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: library

Original draft:
📚✨ Exciting news, library community! ✨📚

We are absolutely thrilled to announce a wonderful new chapter for our branch library. From Monday 8 May 2028, the branch will open at 08:00 on weekdays instead of 09:00, giving early readers, students, and commuters more time, more flexibility, and more opportunity to read, study, and connect before the day begins.

This change follows a survey of 412 users, most of whom asked for earlier weekday opening. Saturday opening will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to two hours at a time, instead of one hour, although only members with a current library card can book a study room. Guests cannot book rooms, but they can still use the reading room.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening in September 2028 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new readers in the earlier hours.

Rewrite to audit:
From Monday 8 May 2028, the branch library will open at 08:00 on weekdays instead of 09:00, giving readers more time before the day begins.

This change follows a survey of 412 users, most of whom asked for earlier weekday opening. Saturday opening will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to two hours at a time, instead of one hour, although only members with a current library card can book a study room. Guests cannot book rooms, but they can still use the reading room.

The branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening in September 2028 if weekday use rises, although that is not decided yet.

We look forward to seeing familiar faces and new readers in the earlier hours.

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>
