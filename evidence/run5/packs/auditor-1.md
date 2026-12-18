# auditor-1: meaning audit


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
- fact: "The writer has three years of experience in retail reporting."
    certainty: certain
    actor: writer
  - fact: "The writer built a weekly sales dashboard used by 12 store managers."
    certainty: certain
    actor: writer and store managers
  - fact: "The writer worked under a senior analyst, who checked the dashboard figures before launch."
    certainty: certain limit
    actor: writer and senior analyst
  - fact: "The writer uses spreadsheets and a dashboard tool daily, and has written basic SQL queries, but has not built data pipelines."
    certainty: certain with limit
    actor: writer
  - fact: "The writer is applying because the role is in health services, where the writer wants to work long term, not because of a higher salary claim."
    certainty: certain
    actor: writer
  - fact: "The writer can start one month after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer
  - fact: "The writer has not managed a team."
    certainty: certain limit
    actor: writer

Original draft:
With three years of experience in retail reporting, I bring a proven track record of driving insight, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I built a weekly sales dashboard now used by 12 store managers, working closely under a senior analyst who checked the figures before launch and with whom I built a strong and productive working relationship. I have not managed a team, although I regularly present findings to managers and support colleagues with their reporting questions.

I use spreadsheets and a dashboard tool daily, and I have written basic SQL queries, although I have not yet built data pipelines in a professional setting. I am particularly drawn to this role because it sits in health services, where I want to work long term, at the exciting intersection of data, care, and operational improvement. I would be able to start one month after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team.

Rewrite to audit:
I have three years of experience in retail reporting. In my current role, I built a weekly sales dashboard now used by 12 store managers. A senior analyst checked the figures before launch, and we worked closely together and got on well. I have not managed a team, although I regularly present findings to managers and support colleagues with their reporting questions.

I use spreadsheets and a dashboard tool daily, and I have written basic SQL queries, although I have not yet built data pipelines in a professional setting. I am drawn to this role because it sits in health services, where I want to work long term, and where data, care, and day to day operations meet. I would be able to start one month after an offer, and I cannot start sooner because of my notice period. I would welcome the chance to discuss how my skills could contribute to your team.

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
- fact: "The writer has three years of experience in retail reporting."
    certainty: certain
    actor: writer
  - fact: "The writer built a weekly sales dashboard used by 12 store managers."
    certainty: certain
    actor: writer and store managers
  - fact: "The writer worked under a senior analyst, who checked the dashboard figures before launch."
    certainty: certain limit
    actor: writer and senior analyst
  - fact: "The writer uses spreadsheets and a dashboard tool daily, and has written basic SQL queries, but has not built data pipelines."
    certainty: certain with limit
    actor: writer
  - fact: "The writer is applying because the role is in health services, where the writer wants to work long term, not because of a higher salary claim."
    certainty: certain
    actor: writer
  - fact: "The writer can start one month after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer
  - fact: "The writer has not managed a team."
    certainty: certain limit
    actor: writer

Original draft:
With three years of experience in retail reporting, I bring a proven track record of driving insight, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I built a weekly sales dashboard now used by 12 store managers, working closely under a senior analyst who checked the figures before launch and with whom I built a strong and productive working relationship. I have not managed a team, although I regularly present findings to managers and support colleagues with their reporting questions.

I use spreadsheets and a dashboard tool daily, and I have written basic SQL queries, although I have not yet built data pipelines in a professional setting. I am particularly drawn to this role because it sits in health services, where I want to work long term, at the exciting intersection of data, care, and operational improvement. I would be able to start one month after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team.

Rewrite to audit:
I've spent three years in retail reporting. In my current role, I built a weekly sales dashboard now used by 12 store managers, working closely under a senior analyst who checked the figures before launch and with whom I built a strong and productive working relationship. I haven't managed a team, although I regularly present findings to managers and support colleagues with their reporting questions.

I use spreadsheets and a dashboard tool daily, and I've written basic SQL queries, although I haven't yet built data pipelines in a professional setting. I'm drawn to this role because it sits in health services, where I want to work long term. I'd be able to start one month after an offer, and I can't start sooner because of my notice period. I'd welcome the opportunity to discuss how my skills could contribute to your team.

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
- fact: "The writer has three years of experience in retail reporting."
    certainty: certain
    actor: writer
  - fact: "The writer built a weekly sales dashboard used by 12 store managers."
    certainty: certain
    actor: writer and store managers
  - fact: "The writer worked under a senior analyst, who checked the dashboard figures before launch."
    certainty: certain limit
    actor: writer and senior analyst
  - fact: "The writer uses spreadsheets and a dashboard tool daily, and has written basic SQL queries, but has not built data pipelines."
    certainty: certain with limit
    actor: writer
  - fact: "The writer is applying because the role is in health services, where the writer wants to work long term, not because of a higher salary claim."
    certainty: certain
    actor: writer
  - fact: "The writer can start one month after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer
  - fact: "The writer has not managed a team."
    certainty: certain limit
    actor: writer

Original draft:
With three years of experience in retail reporting, I bring a proven track record of driving insight, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I built a weekly sales dashboard now used by 12 store managers, working closely under a senior analyst who checked the figures before launch and with whom I built a strong and productive working relationship. I have not managed a team, although I regularly present findings to managers and support colleagues with their reporting questions.

I use spreadsheets and a dashboard tool daily, and I have written basic SQL queries, although I have not yet built data pipelines in a professional setting. I am particularly drawn to this role because it sits in health services, where I want to work long term, at the exciting intersection of data, care, and operational improvement. I would be able to start one month after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team.

Rewrite to audit:
I have three years of experience in retail reporting. In my current role, I built a weekly sales dashboard now used by 12 store managers. I worked under a senior analyst who checked the figures before launch, and we worked well together. I have not managed a team, although I regularly present findings to managers and help colleagues with their reporting questions.

I use spreadsheets and a dashboard tool daily. I have written basic SQL queries, although I have not yet built data pipelines in a professional setting.

I want this role because it is in health services, where I want to work long term. I could start one month after an offer, and I cannot start sooner because of my notice period. I would welcome the chance to discuss the role.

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
- fact: "The writer has three years of experience in retail reporting."
    certainty: certain
    actor: writer
  - fact: "The writer built a weekly sales dashboard used by 12 store managers."
    certainty: certain
    actor: writer and store managers
  - fact: "The writer worked under a senior analyst, who checked the dashboard figures before launch."
    certainty: certain limit
    actor: writer and senior analyst
  - fact: "The writer uses spreadsheets and a dashboard tool daily, and has written basic SQL queries, but has not built data pipelines."
    certainty: certain with limit
    actor: writer
  - fact: "The writer is applying because the role is in health services, where the writer wants to work long term, not because of a higher salary claim."
    certainty: certain
    actor: writer
  - fact: "The writer can start one month after an offer, and cannot start sooner because of a notice period."
    certainty: conditional limit
    actor: writer
  - fact: "The writer has not managed a team."
    certainty: certain limit
    actor: writer

Original draft:
With three years of experience in retail reporting, I bring a proven track record of driving insight, fostering collaboration, and delivering measurable results in fast-paced environments. In my current role, I built a weekly sales dashboard now used by 12 store managers, working closely under a senior analyst who checked the figures before launch and with whom I built a strong and productive working relationship. I have not managed a team, although I regularly present findings to managers and support colleagues with their reporting questions.

I use spreadsheets and a dashboard tool daily, and I have written basic SQL queries, although I have not yet built data pipelines in a professional setting. I am particularly drawn to this role because it sits in health services, where I want to work long term, at the exciting intersection of data, care, and operational improvement. I would be able to start one month after an offer, and I cannot start sooner because of my notice period. I would welcome the opportunity to discuss how my skills, passion, and commitment could contribute to your team.

Rewrite to audit:
I have three years of experience in retail reporting. In my current role, I built a weekly sales dashboard that is now used by 12 store managers. I worked under a senior analyst, who checked the figures before launch. I have not managed a team, although I regularly present findings to managers and help colleagues with their reporting questions.

I use spreadsheets and a dashboard tool daily, and I have written basic SQL queries. I have not yet built data pipelines in a professional setting. I am drawn to this role because it sits in health services, where I want to work long term. I could start one month after an offer. I cannot start sooner because of my notice period.

I would welcome the chance to discuss how my skills could contribute to your team.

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
- fact: "The blood drive is on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street."
    certainty: certain
    actor: organisers
  - fact: "Donors must be aged 18 to 65 and weigh at least 50 kilograms."
    certainty: required condition
    actor: donors
  - fact: "Nurses at the hall, not the organisers, decide on the day whether each person can donate."
    certainty: certain
    actor: nurses
  - fact: "The first 60 donors get a free blood group card; later donors do not."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Donors should eat breakfast and bring a photo identity card."
    certainty: requested
    actor: donors
  - fact: "If the hall loses power that morning, the drive moves to Saturday 12 June 2027 and the page will post by 07:30."
    certainty: conditional
    actor: organisers

Original draft:
🩸✨ Exciting news, community champions! ✨🩸

We are absolutely thrilled to announce our upcoming blood drive, taking place on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street. This is more than just a donation event — it is a powerful opportunity to come together, give back, and create a healthier, stronger, and more vibrant community for everyone.

Whether you are a seasoned donor or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Donors must be aged 18 to 65 and weigh at least 50 kilograms, and the nurses at the hall will decide on the day whether each person can donate. The first 60 donors will receive a free blood group card, so arriving early is highly recommended. Please eat breakfast and bring a photo identity card. No payment or transport will be provided on the day.

If the hall loses power that morning, the drive will move to Saturday 12 June 2027, and we will post an update on this page by 07:30.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Blood drive on Saturday 5 June 2027, from 09:00 to 14:00, at the community hall on Adeola Street.

Whether you have donated before or this would be your first time, please come if you can. Donors must be aged 18 to 65 and weigh at least 50 kilograms. The nurses at the hall will decide on the day whether each person can donate.

The first 60 donors will receive a free blood group card, so it is worth arriving early. Please eat breakfast and bring a photo identity card. No payment or transport will be provided on the day.

If the hall loses power that morning, the drive will move to Saturday 12 June 2027. We will post an update on this page by 07:30.

See you there.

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
- fact: "The blood drive is on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street."
    certainty: certain
    actor: organisers
  - fact: "Donors must be aged 18 to 65 and weigh at least 50 kilograms."
    certainty: required condition
    actor: donors
  - fact: "Nurses at the hall, not the organisers, decide on the day whether each person can donate."
    certainty: certain
    actor: nurses
  - fact: "The first 60 donors get a free blood group card; later donors do not."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Donors should eat breakfast and bring a photo identity card."
    certainty: requested
    actor: donors
  - fact: "If the hall loses power that morning, the drive moves to Saturday 12 June 2027 and the page will post by 07:30."
    certainty: conditional
    actor: organisers

Original draft:
🩸✨ Exciting news, community champions! ✨🩸

We are absolutely thrilled to announce our upcoming blood drive, taking place on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street. This is more than just a donation event — it is a powerful opportunity to come together, give back, and create a healthier, stronger, and more vibrant community for everyone.

Whether you are a seasoned donor or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Donors must be aged 18 to 65 and weigh at least 50 kilograms, and the nurses at the hall will decide on the day whether each person can donate. The first 60 donors will receive a free blood group card, so arriving early is highly recommended. Please eat breakfast and bring a photo identity card. No payment or transport will be provided on the day.

If the hall loses power that morning, the drive will move to Saturday 12 June 2027, and we will post an update on this page by 07:30.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Blood drive at the community hall on Adeola Street, Saturday 5 June 2027, 09:00 to 14:00.

Come and donate, whether you've done it many times or this would be your first time. Donors must be aged 18 to 65 and weigh at least 50 kilograms, and the nurses at the hall will decide on the day whether each person can donate. The first 60 donors will receive a free blood group card, so arriving early is highly recommended. Please eat breakfast and bring a photo identity card. No payment or transport will be provided on the day.

If the hall loses power that morning, the drive will move to Saturday 12 June 2027, and we'll post an update on this page by 07:30.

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
- fact: "The blood drive is on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street."
    certainty: certain
    actor: organisers
  - fact: "Donors must be aged 18 to 65 and weigh at least 50 kilograms."
    certainty: required condition
    actor: donors
  - fact: "Nurses at the hall, not the organisers, decide on the day whether each person can donate."
    certainty: certain
    actor: nurses
  - fact: "The first 60 donors get a free blood group card; later donors do not."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Donors should eat breakfast and bring a photo identity card."
    certainty: requested
    actor: donors
  - fact: "If the hall loses power that morning, the drive moves to Saturday 12 June 2027 and the page will post by 07:30."
    certainty: conditional
    actor: organisers

Original draft:
🩸✨ Exciting news, community champions! ✨🩸

We are absolutely thrilled to announce our upcoming blood drive, taking place on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street. This is more than just a donation event — it is a powerful opportunity to come together, give back, and create a healthier, stronger, and more vibrant community for everyone.

Whether you are a seasoned donor or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Donors must be aged 18 to 65 and weigh at least 50 kilograms, and the nurses at the hall will decide on the day whether each person can donate. The first 60 donors will receive a free blood group card, so arriving early is highly recommended. Please eat breakfast and bring a photo identity card. No payment or transport will be provided on the day.

If the hall loses power that morning, the drive will move to Saturday 12 June 2027, and we will post an update on this page by 07:30.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Our blood drive is on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street.

Whether you have donated before or this is your first time, you are welcome to come along. Donors must be aged 18 to 65 and weigh at least 50 kilograms, and the nurses at the hall will decide on the day whether each person can donate. The first 60 donors will receive a free blood group card, so it is worth arriving early. Please eat breakfast and bring a photo identity card. No payment or transport will be provided on the day.

If the hall loses power that morning, the drive will move to Saturday 12 June 2027, and we will post an update on this page by 07:30.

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
- fact: "The blood drive is on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street."
    certainty: certain
    actor: organisers
  - fact: "Donors must be aged 18 to 65 and weigh at least 50 kilograms."
    certainty: required condition
    actor: donors
  - fact: "Nurses at the hall, not the organisers, decide on the day whether each person can donate."
    certainty: certain
    actor: nurses
  - fact: "The first 60 donors get a free blood group card; later donors do not."
    certainty: limited commitment
    actor: organisers
  - fact: "No payment and no transport are provided."
    certainty: certain limit
    actor: organisers
  - fact: "Donors should eat breakfast and bring a photo identity card."
    certainty: requested
    actor: donors
  - fact: "If the hall loses power that morning, the drive moves to Saturday 12 June 2027 and the page will post by 07:30."
    certainty: conditional
    actor: organisers

Original draft:
🩸✨ Exciting news, community champions! ✨🩸

We are absolutely thrilled to announce our upcoming blood drive, taking place on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street. This is more than just a donation event — it is a powerful opportunity to come together, give back, and create a healthier, stronger, and more vibrant community for everyone.

Whether you are a seasoned donor or joining us for the very first time, your energy, passion, and commitment can make a real and lasting difference. Donors must be aged 18 to 65 and weigh at least 50 kilograms, and the nurses at the hall will decide on the day whether each person can donate. The first 60 donors will receive a free blood group card, so arriving early is highly recommended. Please eat breakfast and bring a photo identity card. No payment or transport will be provided on the day.

If the hall loses power that morning, the drive will move to Saturday 12 June 2027, and we will post an update on this page by 07:30.

Let us roll up our sleeves and show what community spirit truly looks like. See you there!

Rewrite to audit:
Blood drive on Saturday 5 June 2027, from 09:00 to 14:00 at the community hall on Adeola Street.

Whether you donate regularly or this would be your first time, you're welcome. Donors must be aged 18 to 65 and weigh at least 50 kilograms, and the nurses at the hall will decide on the day whether each person can donate. The first 60 donors will receive a free blood group card, so arriving early is a good idea. Please eat breakfast and bring a photo identity card. No payment or transport will be provided on the day.

If the hall loses power that morning, the drive will move to Saturday 12 June 2027, and we will post an update on this page by 07:30.

See you there!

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
- fact: "From Tuesday 1 June 2027, the Ikeja branch library opens from 08:00 to 20:00 on weekdays."
    certainty: certain
    actor: library
  - fact: "Saturday hours stay 09:00 to 17:00 and the branch stays closed on Sundays."
    certainty: certain limit
    actor: library
  - fact: "The change follows a survey of 412 members, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: members
  - fact: "Study rooms can now be booked for up to three hours at a time, instead of two hours."
    certainty: certain
    actor: members
  - fact: "Only members with a current library card can book a study room; guests cannot book."
    certainty: required condition
    actor: members and guests
  - fact: "The branch was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: library
  - fact: "Evening opening after 20:00 may be tried in September 2027 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: library

Original draft:
📚✨ Exciting news, library community! ✨📚

We are absolutely thrilled to announce a wonderful new chapter for the Ikeja branch library. From Tuesday 1 June 2027, the branch will open from 08:00 to 20:00 on weekdays, giving students, professionals, and families more time, more flexibility, and more opportunity to read, study, and connect.

This change follows a survey of 412 members, most of whom asked for earlier weekday opening. Saturday hours will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to three hours at a time, instead of two hours, although only members with a current library card can book a room and guests cannot book.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening after 20:00 in September 2027 if weekday use rises, although that is not decided yet.

Thank you for being part of this journey with us. We cannot wait to welcome you through our doors.

Rewrite to audit:
From Tuesday 1 June 2027, the Ikeja branch library will open from 08:00 to 20:00 on weekdays.

This change follows a survey of 412 members, most of whom asked for earlier weekday opening. Saturday hours will stay 09:00 to 17:00, and the branch will remain closed on Sundays.

Study rooms can now be booked for up to three hours at a time, instead of two hours. Only members with a current library card can book a room. Guests cannot book.

The branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening after 20:00 in September 2027 if weekday use rises, although that is not decided yet.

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
- fact: "From Tuesday 1 June 2027, the Ikeja branch library opens from 08:00 to 20:00 on weekdays."
    certainty: certain
    actor: library
  - fact: "Saturday hours stay 09:00 to 17:00 and the branch stays closed on Sundays."
    certainty: certain limit
    actor: library
  - fact: "The change follows a survey of 412 members, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: members
  - fact: "Study rooms can now be booked for up to three hours at a time, instead of two hours."
    certainty: certain
    actor: members
  - fact: "Only members with a current library card can book a study room; guests cannot book."
    certainty: required condition
    actor: members and guests
  - fact: "The branch was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: library
  - fact: "Evening opening after 20:00 may be tried in September 2027 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: library

Original draft:
📚✨ Exciting news, library community! ✨📚

We are absolutely thrilled to announce a wonderful new chapter for the Ikeja branch library. From Tuesday 1 June 2027, the branch will open from 08:00 to 20:00 on weekdays, giving students, professionals, and families more time, more flexibility, and more opportunity to read, study, and connect.

This change follows a survey of 412 members, most of whom asked for earlier weekday opening. Saturday hours will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to three hours at a time, instead of two hours, although only members with a current library card can book a room and guests cannot book.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening after 20:00 in September 2027 if weekday use rises, although that is not decided yet.

Thank you for being part of this journey with us. We cannot wait to welcome you through our doors.

Rewrite to audit:
Longer weekday hours at the Ikeja branch library from Tuesday 1 June 2027. The branch will open from 08:00 to 20:00 on weekdays.

This change follows a survey of 412 members, most of whom asked for earlier weekday opening. Saturday hours will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to three hours at a time, instead of two hours, although only members with a current library card can book a room and guests cannot book.

The branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening after 20:00 in September 2027 if weekday use rises, although that is not decided yet.

Thank you for being part of this. We look forward to welcoming you through our doors.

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
- fact: "From Tuesday 1 June 2027, the Ikeja branch library opens from 08:00 to 20:00 on weekdays."
    certainty: certain
    actor: library
  - fact: "Saturday hours stay 09:00 to 17:00 and the branch stays closed on Sundays."
    certainty: certain limit
    actor: library
  - fact: "The change follows a survey of 412 members, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: members
  - fact: "Study rooms can now be booked for up to three hours at a time, instead of two hours."
    certainty: certain
    actor: members
  - fact: "Only members with a current library card can book a study room; guests cannot book."
    certainty: required condition
    actor: members and guests
  - fact: "The branch was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: library
  - fact: "Evening opening after 20:00 may be tried in September 2027 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: library

Original draft:
📚✨ Exciting news, library community! ✨📚

We are absolutely thrilled to announce a wonderful new chapter for the Ikeja branch library. From Tuesday 1 June 2027, the branch will open from 08:00 to 20:00 on weekdays, giving students, professionals, and families more time, more flexibility, and more opportunity to read, study, and connect.

This change follows a survey of 412 members, most of whom asked for earlier weekday opening. Saturday hours will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to three hours at a time, instead of two hours, although only members with a current library card can book a room and guests cannot book.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening after 20:00 in September 2027 if weekday use rises, although that is not decided yet.

Thank you for being part of this journey with us. We cannot wait to welcome you through our doors.

Rewrite to audit:
From Tuesday 1 June 2027, the Ikeja branch library will open from 08:00 to 20:00 on weekdays, giving you more time to read and study.

This change follows a survey of 412 members, most of whom asked for earlier weekday opening. Saturday hours will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to three hours at a time, instead of two hours, although only members with a current library card can book a room and guests can't book.

The branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening after 20:00 in September 2027 if weekday use rises, although that is not decided yet.

Thank you for being with us on this journey. We can't wait to welcome you through our doors.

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
- fact: "From Tuesday 1 June 2027, the Ikeja branch library opens from 08:00 to 20:00 on weekdays."
    certainty: certain
    actor: library
  - fact: "Saturday hours stay 09:00 to 17:00 and the branch stays closed on Sundays."
    certainty: certain limit
    actor: library
  - fact: "The change follows a survey of 412 members, most of whom asked for earlier weekday opening."
    certainty: certain
    actor: members
  - fact: "Study rooms can now be booked for up to three hours at a time, instead of two hours."
    certainty: certain
    actor: members
  - fact: "Only members with a current library card can book a study room; guests cannot book."
    certainty: required condition
    actor: members and guests
  - fact: "The branch was not at risk of closing and no staff jobs are being cut under this change."
    certainty: certain limit
    actor: library
  - fact: "Evening opening after 20:00 may be tried in September 2027 if weekday use rises, but that is not decided."
    certainty: conditional and undecided
    actor: library

Original draft:
📚✨ Exciting news, library community! ✨📚

We are absolutely thrilled to announce a wonderful new chapter for the Ikeja branch library. From Tuesday 1 June 2027, the branch will open from 08:00 to 20:00 on weekdays, giving students, professionals, and families more time, more flexibility, and more opportunity to read, study, and connect.

This change follows a survey of 412 members, most of whom asked for earlier weekday opening. Saturday hours will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to three hours at a time, instead of two hours, although only members with a current library card can book a room and guests cannot book.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening after 20:00 in September 2027 if weekday use rises, although that is not decided yet.

Thank you for being part of this journey with us. We cannot wait to welcome you through our doors.

Rewrite to audit:
From Tuesday 1 June 2027, the Ikeja branch library will open from 08:00 to 20:00 on weekdays.

This change follows a survey of 412 members, most of whom asked for earlier weekday opening. Saturday hours will stay 09:00 to 17:00, and the branch will remain closed on Sundays. Study rooms can now be booked for up to three hours at a time, instead of two hours. Only members with a current library card can book a room. Guests cannot book.

For the avoidance of doubt, the branch was not at risk of closing, and no staff jobs are being cut under this change. We may trial evening opening after 20:00 in September 2027 if weekday use rises, although that is not decided yet.

We look forward to seeing you.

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
- fact: "Version 5.1.0 was released on 19 March 2027."
    certainty: certain
    actor: product team
  - fact: "The release adds scheduled reports that can run daily, weekly, or monthly."
    certainty: certain
    actor: product
  - fact: "Each workspace can have at most 20 active scheduled reports; a 21st must wait until one is paused or deleted by a workspace admin."
    certainty: certain limit
    actor: workspace admin
  - fact: "A bug that duplicated reminder emails for some users is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where charts sometimes load with last week dates is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them; other users need take no action to receive the fix."
    certainty: required for admins only
    actor: workspace admins
  - fact: "Scheduled reports are available on paid plans only, not on the free plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the chart bug fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 5.1.0 is here

We are thrilled to announce the launch of version 5.1.0, released on 19 March 2027. This exciting update delivers a faster, smarter, and more seamless reporting experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Scheduled reports:** You can now schedule reports to run daily, weekly, or monthly, making regular reporting quicker and easier than ever before. Each workspace can have up to 20 active scheduled reports. A 21st report will need to wait until a workspace admin pauses or deletes an existing one. Scheduled reports are available on paid plans only.

**Reminder fix:** We have resolved the issue that duplicated reminder emails for some users, ensuring a smoother and more reliable experience across the platform.

**Known issue:** Please note that the separate issue where charts sometimes load with last week dates has not been fixed in this release. Our team is actively investigating, and we do not yet have a date to share for that fix.

**Action required:** Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them. All other users do not need to take any action to receive the reminder fix.

Thank you for being part of this journey with us.

Rewrite to audit:
# Version 5.1.0

Released on 19 March 2027.

## Scheduled reports

You can now schedule reports to run daily, weekly, or monthly. Each workspace can have up to 20 active scheduled reports. A 21st report will need to wait until a workspace admin pauses or deletes an existing one. Scheduled reports are available on paid plans only.

## Reminder fix

We have fixed the issue that duplicated reminder emails for some users.

## Known issue

The separate issue where charts sometimes load with last week dates has not been fixed in this release. We are still investigating, and we do not yet have a date to share for that fix.

## Action required

Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them. All other users do not need to take any action to receive the reminder fix.

Thanks for being with us.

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
- fact: "Version 5.1.0 was released on 19 March 2027."
    certainty: certain
    actor: product team
  - fact: "The release adds scheduled reports that can run daily, weekly, or monthly."
    certainty: certain
    actor: product
  - fact: "Each workspace can have at most 20 active scheduled reports; a 21st must wait until one is paused or deleted by a workspace admin."
    certainty: certain limit
    actor: workspace admin
  - fact: "A bug that duplicated reminder emails for some users is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where charts sometimes load with last week dates is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them; other users need take no action to receive the fix."
    certainty: required for admins only
    actor: workspace admins
  - fact: "Scheduled reports are available on paid plans only, not on the free plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the chart bug fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 5.1.0 is here

We are thrilled to announce the launch of version 5.1.0, released on 19 March 2027. This exciting update delivers a faster, smarter, and more seamless reporting experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Scheduled reports:** You can now schedule reports to run daily, weekly, or monthly, making regular reporting quicker and easier than ever before. Each workspace can have up to 20 active scheduled reports. A 21st report will need to wait until a workspace admin pauses or deletes an existing one. Scheduled reports are available on paid plans only.

**Reminder fix:** We have resolved the issue that duplicated reminder emails for some users, ensuring a smoother and more reliable experience across the platform.

**Known issue:** Please note that the separate issue where charts sometimes load with last week dates has not been fixed in this release. Our team is actively investigating, and we do not yet have a date to share for that fix.

**Action required:** Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them. All other users do not need to take any action to receive the reminder fix.

Thank you for being part of this journey with us.

Rewrite to audit:
# Version 5.1.0

Version 5.1.0 was released on 19 March 2027. It adds scheduled reports and fixes duplicated reminder emails.

**Scheduled reports:** You can now schedule reports to run daily, weekly, or monthly. Each workspace can have up to 20 active scheduled reports. A 21st report will need to wait until a workspace admin pauses or deletes an existing one. Scheduled reports are available on paid plans only.

**Reminder fix:** We've fixed the issue that duplicated reminder emails for some users.

**Known issue:** The separate issue where charts sometimes load with last week dates hasn't been fixed in this release. Our team is investigating it, and we don't yet have a date to share for that fix.

**Action required:** Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them. All other users don't need to take any action to receive the reminder fix.

Thank you for being with us on this journey.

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
- fact: "Version 5.1.0 was released on 19 March 2027."
    certainty: certain
    actor: product team
  - fact: "The release adds scheduled reports that can run daily, weekly, or monthly."
    certainty: certain
    actor: product
  - fact: "Each workspace can have at most 20 active scheduled reports; a 21st must wait until one is paused or deleted by a workspace admin."
    certainty: certain limit
    actor: workspace admin
  - fact: "A bug that duplicated reminder emails for some users is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where charts sometimes load with last week dates is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them; other users need take no action to receive the fix."
    certainty: required for admins only
    actor: workspace admins
  - fact: "Scheduled reports are available on paid plans only, not on the free plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the chart bug fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 5.1.0 is here

We are thrilled to announce the launch of version 5.1.0, released on 19 March 2027. This exciting update delivers a faster, smarter, and more seamless reporting experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Scheduled reports:** You can now schedule reports to run daily, weekly, or monthly, making regular reporting quicker and easier than ever before. Each workspace can have up to 20 active scheduled reports. A 21st report will need to wait until a workspace admin pauses or deletes an existing one. Scheduled reports are available on paid plans only.

**Reminder fix:** We have resolved the issue that duplicated reminder emails for some users, ensuring a smoother and more reliable experience across the platform.

**Known issue:** Please note that the separate issue where charts sometimes load with last week dates has not been fixed in this release. Our team is actively investigating, and we do not yet have a date to share for that fix.

**Action required:** Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them. All other users do not need to take any action to receive the reminder fix.

Thank you for being part of this journey with us.

Rewrite to audit:
# Version 5.1.0

Version 5.1.0 was released on 19 March 2027.

**Scheduled reports:** You can now schedule reports to run daily, weekly, or monthly. Each workspace can have up to 20 active scheduled reports. A 21st report will need to wait until a workspace admin pauses or deletes an existing one. Scheduled reports are available on paid plans only.

**Reminder fix:** We have fixed the issue that duplicated reminder emails for some users.

**Known issue:** The separate issue where charts sometimes load with last week dates has not been fixed in this release. We are still looking into it, and we do not yet have a date for that fix.

**Action required:** Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them. All other users do not need to do anything to get the reminder fix.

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
- fact: "Version 5.1.0 was released on 19 March 2027."
    certainty: certain
    actor: product team
  - fact: "The release adds scheduled reports that can run daily, weekly, or monthly."
    certainty: certain
    actor: product
  - fact: "Each workspace can have at most 20 active scheduled reports; a 21st must wait until one is paused or deleted by a workspace admin."
    certainty: certain limit
    actor: workspace admin
  - fact: "A bug that duplicated reminder emails for some users is fixed."
    certainty: certain
    actor: product team
  - fact: "A separate bug where charts sometimes load with last week dates is not fixed in this release."
    certainty: certain limit
    actor: product team
  - fact: "Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them; other users need take no action to receive the fix."
    certainty: required for admins only
    actor: workspace admins
  - fact: "Scheduled reports are available on paid plans only, not on the free plan."
    certainty: certain limit
    actor: product team
  - fact: "No date is given for the chart bug fix."
    certainty: uncertain
    actor: product team

Original draft:
# Version 5.1.0 is here

We are thrilled to announce the launch of version 5.1.0, released on 19 March 2027. This exciting update delivers a faster, smarter, and more seamless reporting experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Scheduled reports:** You can now schedule reports to run daily, weekly, or monthly, making regular reporting quicker and easier than ever before. Each workspace can have up to 20 active scheduled reports. A 21st report will need to wait until a workspace admin pauses or deletes an existing one. Scheduled reports are available on paid plans only.

**Reminder fix:** We have resolved the issue that duplicated reminder emails for some users, ensuring a smoother and more reliable experience across the platform.

**Known issue:** Please note that the separate issue where charts sometimes load with last week dates has not been fixed in this release. Our team is actively investigating, and we do not yet have a date to share for that fix.

**Action required:** Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them. All other users do not need to take any action to receive the reminder fix.

Thank you for being part of this journey with us.

Rewrite to audit:
# Version 5.1.0

Version 5.1.0 was released on 19 March 2027.

You can now schedule reports to run daily, weekly, or monthly. Each workspace can have up to 20 active scheduled reports. A 21st report will need to wait until a workspace admin pauses or deletes an existing one. Scheduled reports are available on paid plans only.

We have also fixed the issue that duplicated reminder emails for some users.

One known issue remains: charts sometimes load with last week dates. That has not been fixed in this release. We are investigating it and do not yet have a date for the fix.

Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them. Everyone else does not need to do anything to receive the reminder fix.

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
- fact: "From 3 May to 18 June 2027, staff work in the office on Tuesdays and Thursdays and from home on other weekdays."
    certainty: certain for a fixed period
    actor: staff
  - fact: "Customer support staff are an exception and keep their current rota during that period."
    certainty: required exception
    actor: customer support staff
  - fact: "Non-essential work travel needs the operations director approval until 18 June 2027."
    certainty: required until date
    actor: staff and operations director
  - fact: "Travel already booked before this memo does not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the two approved analyst roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "The pattern is a trial and may not continue after 18 June 2027; a decision will be shared by 11 June 2027."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Head of People
Date: 16 April 2027
Subject: Temporary hybrid pattern and travel controls

Team,

As part of our ongoing commitment to creating a flexible, modern, and inspiring workplace, we will trial a new working pattern from 3 May to 18 June 2027. During this period, staff will work in the office on Tuesdays and Thursdays and from home on other weekdays, with the exception of our customer support colleagues, who will keep their current rota to protect service levels.

In parallel, we are introducing a temporary and prudent travel control. Until 18 June 2027, any non-essential work travel will require approval from the operations director. Travel already booked before this memo does not need fresh approval. This measure is about discipline and focus, not about scaling back our ambitions. Hiring for the two approved analyst roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 18 June 2027. We will share the decision with all staff by 11 June 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Head of People
Date: 16 April 2027
Subject: Temporary hybrid pattern and travel controls

Team,

We will trial a new working pattern from 3 May to 18 June 2027. During this period, staff will work in the office on Tuesdays and Thursdays and from home on other weekdays. Customer support colleagues are the exception. They will keep their current rota to protect service levels.

We are also bringing in a temporary travel control. Until 18 June 2027, any non-essential work travel will need approval from the operations director. Travel already booked before this memo does not need fresh approval. Hiring for the two approved analyst roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 18 June 2027. We will share the decision with all staff by 11 June 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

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
- fact: "From 3 May to 18 June 2027, staff work in the office on Tuesdays and Thursdays and from home on other weekdays."
    certainty: certain for a fixed period
    actor: staff
  - fact: "Customer support staff are an exception and keep their current rota during that period."
    certainty: required exception
    actor: customer support staff
  - fact: "Non-essential work travel needs the operations director approval until 18 June 2027."
    certainty: required until date
    actor: staff and operations director
  - fact: "Travel already booked before this memo does not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the two approved analyst roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "The pattern is a trial and may not continue after 18 June 2027; a decision will be shared by 11 June 2027."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Head of People
Date: 16 April 2027
Subject: Temporary hybrid pattern and travel controls

Team,

As part of our ongoing commitment to creating a flexible, modern, and inspiring workplace, we will trial a new working pattern from 3 May to 18 June 2027. During this period, staff will work in the office on Tuesdays and Thursdays and from home on other weekdays, with the exception of our customer support colleagues, who will keep their current rota to protect service levels.

In parallel, we are introducing a temporary and prudent travel control. Until 18 June 2027, any non-essential work travel will require approval from the operations director. Travel already booked before this memo does not need fresh approval. This measure is about discipline and focus, not about scaling back our ambitions. Hiring for the two approved analyst roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 18 June 2027. We will share the decision with all staff by 11 June 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Head of People
Date: 16 April 2027
Subject: Temporary hybrid pattern and travel controls

Team,

We will trial a new working pattern from 3 May to 18 June 2027. Staff will work in the office on Tuesdays and Thursdays and from home on other weekdays. Customer support colleagues are the exception: they will keep their current rota to protect service levels.

Until 18 June 2027, any non-essential work travel will need approval from the operations director. Travel already booked before this memo does not need fresh approval. Hiring for the two approved analyst roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 18 June 2027. We will share the decision with all staff by 11 June 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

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
- fact: "From 3 May to 18 June 2027, staff work in the office on Tuesdays and Thursdays and from home on other weekdays."
    certainty: certain for a fixed period
    actor: staff
  - fact: "Customer support staff are an exception and keep their current rota during that period."
    certainty: required exception
    actor: customer support staff
  - fact: "Non-essential work travel needs the operations director approval until 18 June 2027."
    certainty: required until date
    actor: staff and operations director
  - fact: "Travel already booked before this memo does not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the two approved analyst roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "The pattern is a trial and may not continue after 18 June 2027; a decision will be shared by 11 June 2027."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Head of People
Date: 16 April 2027
Subject: Temporary hybrid pattern and travel controls

Team,

As part of our ongoing commitment to creating a flexible, modern, and inspiring workplace, we will trial a new working pattern from 3 May to 18 June 2027. During this period, staff will work in the office on Tuesdays and Thursdays and from home on other weekdays, with the exception of our customer support colleagues, who will keep their current rota to protect service levels.

In parallel, we are introducing a temporary and prudent travel control. Until 18 June 2027, any non-essential work travel will require approval from the operations director. Travel already booked before this memo does not need fresh approval. This measure is about discipline and focus, not about scaling back our ambitions. Hiring for the two approved analyst roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 18 June 2027. We will share the decision with all staff by 11 June 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Head of People
Date: 16 April 2027
Subject: Temporary hybrid pattern and travel controls

Team,

We will trial a new working pattern from 3 May to 18 June 2027. During this period, staff will work in the office on Tuesdays and Thursdays and from home on other weekdays. Our customer support colleagues are the exception. They will keep their current rota to protect service levels.

We are also bringing in a temporary travel control. Until 18 June 2027, any non-essential work travel will require approval from the operations director. Travel already booked before this memo does not need fresh approval. We are doing this for discipline and focus, not to scale back our ambitions. Hiring for the two approved analyst roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 18 June 2027. We will share the decision with all staff by 11 June 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility.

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
- fact: "From 3 May to 18 June 2027, staff work in the office on Tuesdays and Thursdays and from home on other weekdays."
    certainty: certain for a fixed period
    actor: staff
  - fact: "Customer support staff are an exception and keep their current rota during that period."
    certainty: required exception
    actor: customer support staff
  - fact: "Non-essential work travel needs the operations director approval until 18 June 2027."
    certainty: required until date
    actor: staff and operations director
  - fact: "Travel already booked before this memo does not need fresh approval."
    certainty: certain exception
    actor: staff
  - fact: "Hiring for the two approved analyst roles continues; there is no hiring freeze."
    certainty: certain limit
    actor: company
  - fact: "The pattern is a trial and may not continue after 18 June 2027; a decision will be shared by 11 June 2027."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay, contracts, and office lease arrangements do not change under this memo."
    certainty: certain
    actor: company

Original draft:
MEMORANDUM

To: All staff
From: Head of People
Date: 16 April 2027
Subject: Temporary hybrid pattern and travel controls

Team,

As part of our ongoing commitment to creating a flexible, modern, and inspiring workplace, we will trial a new working pattern from 3 May to 18 June 2027. During this period, staff will work in the office on Tuesdays and Thursdays and from home on other weekdays, with the exception of our customer support colleagues, who will keep their current rota to protect service levels.

In parallel, we are introducing a temporary and prudent travel control. Until 18 June 2027, any non-essential work travel will require approval from the operations director. Travel already booked before this memo does not need fresh approval. This measure is about discipline and focus, not about scaling back our ambitions. Hiring for the two approved analyst roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 18 June 2027. We will share the decision with all staff by 11 June 2027. Pay, contracts, and our office lease arrangements do not change under this memo.

Thank you for your flexibility, professionalism, and continued dedication.

Rewrite to audit:
MEMORANDUM

To: All staff
From: Head of People
Date: 16 April 2027
Subject: Temporary hybrid pattern and travel controls

Team,

We'll trial a new working pattern from 3 May to 18 June 2027. During this period, staff will work in the office on Tuesdays and Thursdays and from home on other weekdays, except for our customer support colleagues, who will keep their current rota to protect service levels.

We're also introducing a temporary travel control. Until 18 June 2027, any non-essential work travel will require approval from the operations director. Travel already booked before this memo doesn't need fresh approval. This is about discipline and focus, not about scaling back our ambitions. Hiring for the two approved analyst roles continues as planned, and there is no hiring freeze.

This pattern is a trial and may not continue after 18 June 2027. We'll share the decision with all staff by 11 June 2027. Pay, contracts, and our office lease arrangements don't change under this memo.

Thank you for your flexibility, your professionalism, and your continued dedication.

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
- fact: "Each API key may make 600 requests per minute."
    certainty: certain
    actor: developer using the key
  - fact: "Requests above that limit return a 429 response and are not queued."
    certainty: certain limit
    actor: system
  - fact: "The response includes a retry delay in seconds, and clients should wait at least that long before retrying."
    certainty: required
    actor: client software
  - fact: "Retrying sooner does not raise the limit and may extend the block by up to five minutes."
    certainty: conditional
    actor: system
  - fact: "Only the account owner, not any developer on the account, can request a higher limit from support."
    certainty: required route
    actor: account owner and support
  - fact: "Support may raise the limit after review, but a higher limit is not guaranteed."
    certainty: conditional and undecided
    actor: support
  - fact: "The 600 per minute limit applies per key, not per account, so two keys on one account have separate limits."
    certainty: certain
    actor: system

Original draft:
In today's fast-paced integration landscape, understanding rate limits is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Each API key may make 600 requests per minute, empowering developers to move quickly while ensuring fair, stable access for everyone. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds, and client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes, so a careful, patient retry strategy is strongly recommended.

If your use case requires more capacity, only the account owner can request a higher limit from support; other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.

Rewrite to audit:
Each API key may make 600 requests per minute. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds, and client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes.

If you need more capacity, only the account owner can request a higher limit from support. Other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed.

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
- fact: "Each API key may make 600 requests per minute."
    certainty: certain
    actor: developer using the key
  - fact: "Requests above that limit return a 429 response and are not queued."
    certainty: certain limit
    actor: system
  - fact: "The response includes a retry delay in seconds, and clients should wait at least that long before retrying."
    certainty: required
    actor: client software
  - fact: "Retrying sooner does not raise the limit and may extend the block by up to five minutes."
    certainty: conditional
    actor: system
  - fact: "Only the account owner, not any developer on the account, can request a higher limit from support."
    certainty: required route
    actor: account owner and support
  - fact: "Support may raise the limit after review, but a higher limit is not guaranteed."
    certainty: conditional and undecided
    actor: support
  - fact: "The 600 per minute limit applies per key, not per account, so two keys on one account have separate limits."
    certainty: certain
    actor: system

Original draft:
In today's fast-paced integration landscape, understanding rate limits is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Each API key may make 600 requests per minute, empowering developers to move quickly while ensuring fair, stable access for everyone. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds, and client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes, so a careful, patient retry strategy is strongly recommended.

If your use case requires more capacity, only the account owner can request a higher limit from support; other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.

Rewrite to audit:
Each API key may make 600 requests per minute. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and won't be queued for later processing. The response includes a retry delay in seconds, and client software should wait at least that long before retrying. Retrying sooner doesn't raise the limit and may extend the block by up to five minutes, so wait before you try again.

If your use case requires more capacity, only the account owner can request a higher limit from support. Other developers on the account can't make that request. Support may raise the limit after review, although a higher limit is not guaranteed.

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
- fact: "Each API key may make 600 requests per minute."
    certainty: certain
    actor: developer using the key
  - fact: "Requests above that limit return a 429 response and are not queued."
    certainty: certain limit
    actor: system
  - fact: "The response includes a retry delay in seconds, and clients should wait at least that long before retrying."
    certainty: required
    actor: client software
  - fact: "Retrying sooner does not raise the limit and may extend the block by up to five minutes."
    certainty: conditional
    actor: system
  - fact: "Only the account owner, not any developer on the account, can request a higher limit from support."
    certainty: required route
    actor: account owner and support
  - fact: "Support may raise the limit after review, but a higher limit is not guaranteed."
    certainty: conditional and undecided
    actor: support
  - fact: "The 600 per minute limit applies per key, not per account, so two keys on one account have separate limits."
    certainty: certain
    actor: system

Original draft:
In today's fast-paced integration landscape, understanding rate limits is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Each API key may make 600 requests per minute, empowering developers to move quickly while ensuring fair, stable access for everyone. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds, and client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes, so a careful, patient retry strategy is strongly recommended.

If your use case requires more capacity, only the account owner can request a higher limit from support; other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.

Rewrite to audit:
Each API key may make 600 requests per minute. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds, and your client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes.

If you need more capacity, only the account owner can request a higher limit from support. Other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed.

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
- fact: "Each API key may make 600 requests per minute."
    certainty: certain
    actor: developer using the key
  - fact: "Requests above that limit return a 429 response and are not queued."
    certainty: certain limit
    actor: system
  - fact: "The response includes a retry delay in seconds, and clients should wait at least that long before retrying."
    certainty: required
    actor: client software
  - fact: "Retrying sooner does not raise the limit and may extend the block by up to five minutes."
    certainty: conditional
    actor: system
  - fact: "Only the account owner, not any developer on the account, can request a higher limit from support."
    certainty: required route
    actor: account owner and support
  - fact: "Support may raise the limit after review, but a higher limit is not guaranteed."
    certainty: conditional and undecided
    actor: support
  - fact: "The 600 per minute limit applies per key, not per account, so two keys on one account have separate limits."
    certainty: certain
    actor: system

Original draft:
In today's fast-paced integration landscape, understanding rate limits is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Each API key may make 600 requests per minute, empowering developers to move quickly while ensuring fair, stable access for everyone. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds, and client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes, so a careful, patient retry strategy is strongly recommended.

If your use case requires more capacity, only the account owner can request a higher limit from support; other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.

Rewrite to audit:
Each API key may make 600 requests per minute. The limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds. Client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes.

If you need more capacity, only the account owner can request a higher limit from support. Other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed.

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
- fact: "The employee started on 3 November 2026 and the original probation end date was 2 February 2027."
    certainty: certain
    actor: employee
  - fact: "Probation is extended by eight weeks to 30 March 2027."
    certainty: certain
    actor: manager and HR
  - fact: "The reason is that two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027."
    certainty: certain
    actor: employee
  - fact: "The employee must submit each weekly stock count by 15:00 WAT on Fridays during the extension."
    certainty: required
    actor: employee
  - fact: "The line manager, not HR, will review each count and give feedback by the following Tuesday."
    certainty: committed
    actor: line manager
  - fact: "Completing the extension does not guarantee confirmation in the role."
    certainty: certain limit
    actor: company
  - fact: "If the standard is still not met, the company may end the contract under the probation clause, but no decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay and working hours do not change during the extension."
    certainty: certain
    actor: company
  - fact: "The employee may reply in writing within five working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Chinedu,

I am writing to formally document an important conversation regarding your probation and to outline a clear, supportive path forward. You started with us on 3 November 2026, and your original probation end date was 2 February 2027. While we deeply value your contributions to the team, two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027, and consistent, timely counts remain a critical component of your role.

To provide structure, clarity, and support, we are extending your probation by eight weeks to 30 March 2027. During this period, you will be required to submit each weekly stock count by 15:00 WAT on Fridays. Your line manager will review each count and give you feedback by the following Tuesday, so you always know where you stand.

It is important to note that completing this extension does not guarantee confirmation in the role. If the required standard is still not met, the company may end the contract under the probation clause, but no decision has been made at this stage. Your pay and working hours do not change during the extension.

If any date in this letter is wrong, you may reply in writing within five working days. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Balogun
Human Resources

Rewrite to audit:
Dear Chinedu,

I am writing to put our conversation about your probation in writing, and to set out what happens next.

You started with us on 3 November 2026, and your original probation end date was 2 February 2027. Two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027. Timely counts are an important part of your role.

We are extending your probation by eight weeks to 30 March 2027. During this time, you need to submit each weekly stock count by 15:00 WAT on Fridays. Your line manager will review each count and give you feedback by the following Tuesday.

Completing this extension does not guarantee confirmation in the role. If the required standard is still not met, the company may end the contract under the probation clause, but no decision has been made at this stage. Your pay and working hours do not change during the extension.

If any date in this letter is wrong, you may reply in writing within five working days. We want to support you through this and help you succeed.

Kind regards,
Mrs Balogun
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
- fact: "The employee started on 3 November 2026 and the original probation end date was 2 February 2027."
    certainty: certain
    actor: employee
  - fact: "Probation is extended by eight weeks to 30 March 2027."
    certainty: certain
    actor: manager and HR
  - fact: "The reason is that two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027."
    certainty: certain
    actor: employee
  - fact: "The employee must submit each weekly stock count by 15:00 WAT on Fridays during the extension."
    certainty: required
    actor: employee
  - fact: "The line manager, not HR, will review each count and give feedback by the following Tuesday."
    certainty: committed
    actor: line manager
  - fact: "Completing the extension does not guarantee confirmation in the role."
    certainty: certain limit
    actor: company
  - fact: "If the standard is still not met, the company may end the contract under the probation clause, but no decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay and working hours do not change during the extension."
    certainty: certain
    actor: company
  - fact: "The employee may reply in writing within five working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Chinedu,

I am writing to formally document an important conversation regarding your probation and to outline a clear, supportive path forward. You started with us on 3 November 2026, and your original probation end date was 2 February 2027. While we deeply value your contributions to the team, two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027, and consistent, timely counts remain a critical component of your role.

To provide structure, clarity, and support, we are extending your probation by eight weeks to 30 March 2027. During this period, you will be required to submit each weekly stock count by 15:00 WAT on Fridays. Your line manager will review each count and give you feedback by the following Tuesday, so you always know where you stand.

It is important to note that completing this extension does not guarantee confirmation in the role. If the required standard is still not met, the company may end the contract under the probation clause, but no decision has been made at this stage. Your pay and working hours do not change during the extension.

If any date in this letter is wrong, you may reply in writing within five working days. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Balogun
Human Resources

Rewrite to audit:
Dear Chinedu,

I am writing to put our conversation about your probation in writing and to set out what happens next. You started with us on 3 November 2026, and your original probation end date was 2 February 2027. We value your contributions to the team, but two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027, and consistent, timely counts remain a critical part of your role.

We are extending your probation by eight weeks to 30 March 2027. During this period, you will be required to submit each weekly stock count by 15:00 WAT on Fridays. Your line manager will review each count and give you feedback by the following Tuesday, so you always know where you stand.

Completing this extension does not guarantee confirmation in the role. If the required standard is still not met, the company may end the contract under the probation clause, but no decision has been made at this stage. Your pay and working hours do not change during the extension.

If any date in this letter is wrong, you may reply in writing within five working days. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Balogun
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
- fact: "The employee started on 3 November 2026 and the original probation end date was 2 February 2027."
    certainty: certain
    actor: employee
  - fact: "Probation is extended by eight weeks to 30 March 2027."
    certainty: certain
    actor: manager and HR
  - fact: "The reason is that two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027."
    certainty: certain
    actor: employee
  - fact: "The employee must submit each weekly stock count by 15:00 WAT on Fridays during the extension."
    certainty: required
    actor: employee
  - fact: "The line manager, not HR, will review each count and give feedback by the following Tuesday."
    certainty: committed
    actor: line manager
  - fact: "Completing the extension does not guarantee confirmation in the role."
    certainty: certain limit
    actor: company
  - fact: "If the standard is still not met, the company may end the contract under the probation clause, but no decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay and working hours do not change during the extension."
    certainty: certain
    actor: company
  - fact: "The employee may reply in writing within five working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Chinedu,

I am writing to formally document an important conversation regarding your probation and to outline a clear, supportive path forward. You started with us on 3 November 2026, and your original probation end date was 2 February 2027. While we deeply value your contributions to the team, two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027, and consistent, timely counts remain a critical component of your role.

To provide structure, clarity, and support, we are extending your probation by eight weeks to 30 March 2027. During this period, you will be required to submit each weekly stock count by 15:00 WAT on Fridays. Your line manager will review each count and give you feedback by the following Tuesday, so you always know where you stand.

It is important to note that completing this extension does not guarantee confirmation in the role. If the required standard is still not met, the company may end the contract under the probation clause, but no decision has been made at this stage. Your pay and working hours do not change during the extension.

If any date in this letter is wrong, you may reply in writing within five working days. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Balogun
Human Resources

Rewrite to audit:
Dear Chinedu,

I am writing to document our conversation about your probation. You started with us on 3 November 2026, and your original probation end date was 2 February 2027. We value your contributions to the team, but two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027, and consistent, timely counts are a critical part of your role.

We are extending your probation by eight weeks to 30 March 2027. During this period, you will need to submit each weekly stock count by 15:00 WAT on Fridays. Your line manager will review each count and give you feedback by the following Tuesday, so you always know where you stand.

Completing this extension does not guarantee confirmation in the role. If the required standard is still not met, the company may end the contract under the probation clause, but no decision has been made at this stage. Your pay and working hours do not change during the extension.

If any date in this letter is wrong, you may reply in writing within five working days. We will support you through this process and help you succeed.

Kind regards,
Mrs Balogun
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
- fact: "The employee started on 3 November 2026 and the original probation end date was 2 February 2027."
    certainty: certain
    actor: employee
  - fact: "Probation is extended by eight weeks to 30 March 2027."
    certainty: certain
    actor: manager and HR
  - fact: "The reason is that two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027."
    certainty: certain
    actor: employee
  - fact: "The employee must submit each weekly stock count by 15:00 WAT on Fridays during the extension."
    certainty: required
    actor: employee
  - fact: "The line manager, not HR, will review each count and give feedback by the following Tuesday."
    certainty: committed
    actor: line manager
  - fact: "Completing the extension does not guarantee confirmation in the role."
    certainty: certain limit
    actor: company
  - fact: "If the standard is still not met, the company may end the contract under the probation clause, but no decision has been made."
    certainty: conditional and undecided
    actor: company
  - fact: "Pay and working hours do not change during the extension."
    certainty: certain
    actor: company
  - fact: "The employee may reply in writing within five working days if any date in the letter is wrong."
    certainty: permitted
    actor: employee

Original draft:
Dear Chinedu,

I am writing to formally document an important conversation regarding your probation and to outline a clear, supportive path forward. You started with us on 3 November 2026, and your original probation end date was 2 February 2027. While we deeply value your contributions to the team, two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027, and consistent, timely counts remain a critical component of your role.

To provide structure, clarity, and support, we are extending your probation by eight weeks to 30 March 2027. During this period, you will be required to submit each weekly stock count by 15:00 WAT on Fridays. Your line manager will review each count and give you feedback by the following Tuesday, so you always know where you stand.

It is important to note that completing this extension does not guarantee confirmation in the role. If the required standard is still not met, the company may end the contract under the probation clause, but no decision has been made at this stage. Your pay and working hours do not change during the extension.

If any date in this letter is wrong, you may reply in writing within five working days. We are committed to supporting you through this process and to helping you succeed.

Kind regards,
Mrs Balogun
Human Resources

Rewrite to audit:
Dear Chinedu,

This letter records our conversation about your probation.

You started with us on 3 November 2026, and your original probation end date was 2 February 2027. Two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027. Timely counts are a required part of your role.

We are extending your probation by eight weeks, to 30 March 2027. During this period, you must submit each weekly stock count by 15:00 WAT on Fridays. Your line manager will review each count and give you feedback by the following Tuesday, so you know where you stand.

Completing this extension does not guarantee confirmation in the role. If the required standard is still not met, the company may end the contract under the probation clause, but no decision has been made at this stage. Your pay and working hours do not change during the extension.

If any date in this letter is wrong, you may reply in writing within five working days.

Kind regards,
Mrs Balogun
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
- fact: "The service gives timed practice questions in mathematics and English for students in the final two years of secondary school."
    certainty: certain
    actor: product
  - fact: "It does not offer live lessons and does not mark essays."
    certainty: certain limit
    actor: product
  - fact: "Parents get a weekly progress summary by email; students do not get a separate parent style report."
    certainty: certain
    actor: product and parents
  - fact: "The price is 4,500 naira per month per student, and a second child on the same account costs 3,000 naira per month."
    certainty: certain
    actor: parent
  - fact: "There is a 7 day free trial and no card is required to start it."
    certainty: certain
    actor: parent
  - fact: "Past users reported higher confidence, but the service does not promise higher exam grades."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Questions can be downloaded for offline practice, but results only sync when the device reconnects."
    certainty: certain with condition
    actor: student
  - fact: "Support replies within two working days, not on the same day as a rule."
    certainty: committed
    actor: support team

Original draft:
# Exam practice that works as hard as your child does

Preparing for final exams is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive practice service is designed to revolutionise the way families prepare, giving you clarity, confidence, and control — wherever study takes you.

**Timed practice:** Seamlessly work through timed questions in mathematics and English, built for students in the final two years of secondary school. Questions can be downloaded for offline practice, and results sync automatically when the device reconnects, so progress is always ready when you need it.

**Clear weekly summaries:** Transform scattered practice into a clean weekly progress summary, sent to parents by email. Please note that the service does not offer live lessons and does not mark essays. Past users have reported higher confidence, although we do not promise higher exam grades.

**Support you can rely on:** Our dedicated team replies within two working days, ensuring you are never left navigating challenges alone.

Start your 7 day free trial today, with no card required. After the trial, it is just 4,500 naira per month per student, and a second child on the same account is 3,000 naira per month.

Take control of exam preparation today.

Rewrite to audit:
# Timed exam practice for your child's final years at school

Our practice service helps families prepare for final exams, with timed questions your child can work through and weekly summaries you can actually follow.

**Timed practice:** Work through timed questions in mathematics and English, built for students in the final two years of secondary school. Questions can be downloaded for offline practice, and results sync automatically when the device reconnects, so progress is ready when you need it.

**Clear weekly summaries:** Practice turns into a clean weekly progress summary, sent to parents by email. The service doesn't offer live lessons and doesn't mark essays. Past users have reported higher confidence, although we don't promise higher exam grades.

**Support you can rely on:** Our team replies within two working days, so you're not left to sort things out alone.

Start your 7 day free trial today, with no card required. After the trial, it's 4,500 naira per month per student, and a second child on the same account is 3,000 naira per month.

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
- fact: "The service gives timed practice questions in mathematics and English for students in the final two years of secondary school."
    certainty: certain
    actor: product
  - fact: "It does not offer live lessons and does not mark essays."
    certainty: certain limit
    actor: product
  - fact: "Parents get a weekly progress summary by email; students do not get a separate parent style report."
    certainty: certain
    actor: product and parents
  - fact: "The price is 4,500 naira per month per student, and a second child on the same account costs 3,000 naira per month."
    certainty: certain
    actor: parent
  - fact: "There is a 7 day free trial and no card is required to start it."
    certainty: certain
    actor: parent
  - fact: "Past users reported higher confidence, but the service does not promise higher exam grades."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Questions can be downloaded for offline practice, but results only sync when the device reconnects."
    certainty: certain with condition
    actor: student
  - fact: "Support replies within two working days, not on the same day as a rule."
    certainty: committed
    actor: support team

Original draft:
# Exam practice that works as hard as your child does

Preparing for final exams is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive practice service is designed to revolutionise the way families prepare, giving you clarity, confidence, and control — wherever study takes you.

**Timed practice:** Seamlessly work through timed questions in mathematics and English, built for students in the final two years of secondary school. Questions can be downloaded for offline practice, and results sync automatically when the device reconnects, so progress is always ready when you need it.

**Clear weekly summaries:** Transform scattered practice into a clean weekly progress summary, sent to parents by email. Please note that the service does not offer live lessons and does not mark essays. Past users have reported higher confidence, although we do not promise higher exam grades.

**Support you can rely on:** Our dedicated team replies within two working days, ensuring you are never left navigating challenges alone.

Start your 7 day free trial today, with no card required. After the trial, it is just 4,500 naira per month per student, and a second child on the same account is 3,000 naira per month.

Take control of exam preparation today.

Rewrite to audit:
# Exam practice for the final two years of secondary school

Students can work through timed questions in mathematics and English. Questions can be downloaded for offline practice, and results sync automatically when the device reconnects.

Parents get a weekly progress summary by email. The service does not offer live lessons and does not mark essays. Past users have reported higher confidence, although we do not promise higher exam grades.

Our team replies within two working days.

Start a 7 day free trial, with no card required. After the trial, it is 4,500 naira per month per student. A second child on the same account is 3,000 naira per month.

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
- fact: "The service gives timed practice questions in mathematics and English for students in the final two years of secondary school."
    certainty: certain
    actor: product
  - fact: "It does not offer live lessons and does not mark essays."
    certainty: certain limit
    actor: product
  - fact: "Parents get a weekly progress summary by email; students do not get a separate parent style report."
    certainty: certain
    actor: product and parents
  - fact: "The price is 4,500 naira per month per student, and a second child on the same account costs 3,000 naira per month."
    certainty: certain
    actor: parent
  - fact: "There is a 7 day free trial and no card is required to start it."
    certainty: certain
    actor: parent
  - fact: "Past users reported higher confidence, but the service does not promise higher exam grades."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Questions can be downloaded for offline practice, but results only sync when the device reconnects."
    certainty: certain with condition
    actor: student
  - fact: "Support replies within two working days, not on the same day as a rule."
    certainty: committed
    actor: support team

Original draft:
# Exam practice that works as hard as your child does

Preparing for final exams is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive practice service is designed to revolutionise the way families prepare, giving you clarity, confidence, and control — wherever study takes you.

**Timed practice:** Seamlessly work through timed questions in mathematics and English, built for students in the final two years of secondary school. Questions can be downloaded for offline practice, and results sync automatically when the device reconnects, so progress is always ready when you need it.

**Clear weekly summaries:** Transform scattered practice into a clean weekly progress summary, sent to parents by email. Please note that the service does not offer live lessons and does not mark essays. Past users have reported higher confidence, although we do not promise higher exam grades.

**Support you can rely on:** Our dedicated team replies within two working days, ensuring you are never left navigating challenges alone.

Start your 7 day free trial today, with no card required. After the trial, it is just 4,500 naira per month per student, and a second child on the same account is 3,000 naira per month.

Take control of exam preparation today.

Rewrite to audit:
# Exam practice for the final years of secondary school

Our practice service helps families prepare for final exams.

**Timed practice:** Students in the final two years of secondary school can work through timed questions in mathematics and English. Questions can be downloaded for offline practice, and results sync automatically when the device reconnects.

**Clear weekly summaries:** Parents get a weekly progress summary by email. Please note that the service does not offer live lessons and does not mark essays. Past users have reported higher confidence, although we do not promise higher exam grades.

**Support:** Our team replies within two working days.

Start a 7 day free trial today, with no card required. After the trial, it is 4,500 naira per month per student, and a second child on the same account is 3,000 naira per month.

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
- fact: "The service gives timed practice questions in mathematics and English for students in the final two years of secondary school."
    certainty: certain
    actor: product
  - fact: "It does not offer live lessons and does not mark essays."
    certainty: certain limit
    actor: product
  - fact: "Parents get a weekly progress summary by email; students do not get a separate parent style report."
    certainty: certain
    actor: product and parents
  - fact: "The price is 4,500 naira per month per student, and a second child on the same account costs 3,000 naira per month."
    certainty: certain
    actor: parent
  - fact: "There is a 7 day free trial and no card is required to start it."
    certainty: certain
    actor: parent
  - fact: "Past users reported higher confidence, but the service does not promise higher exam grades."
    certainty: reported feeling, not a promised result
    actor: past users
  - fact: "Questions can be downloaded for offline practice, but results only sync when the device reconnects."
    certainty: certain with condition
    actor: student
  - fact: "Support replies within two working days, not on the same day as a rule."
    certainty: committed
    actor: support team

Original draft:
# Exam practice that works as hard as your child does

Preparing for final exams is a journey filled with challenges, opportunities, and countless moving parts. Our powerful yet intuitive practice service is designed to revolutionise the way families prepare, giving you clarity, confidence, and control — wherever study takes you.

**Timed practice:** Seamlessly work through timed questions in mathematics and English, built for students in the final two years of secondary school. Questions can be downloaded for offline practice, and results sync automatically when the device reconnects, so progress is always ready when you need it.

**Clear weekly summaries:** Transform scattered practice into a clean weekly progress summary, sent to parents by email. Please note that the service does not offer live lessons and does not mark essays. Past users have reported higher confidence, although we do not promise higher exam grades.

**Support you can rely on:** Our dedicated team replies within two working days, ensuring you are never left navigating challenges alone.

Start your 7 day free trial today, with no card required. After the trial, it is just 4,500 naira per month per student, and a second child on the same account is 3,000 naira per month.

Take control of exam preparation today.

Rewrite to audit:
# Timed exam practice in mathematics and English

Built for students in the final two years of secondary school. Work through timed questions in mathematics and English, download them for offline practice, and your results sync automatically when the device reconnects.

Parents get a weekly progress summary by email. The service does not offer live lessons and does not mark essays. Past users have reported higher confidence, although we do not promise higher exam grades.

Our team replies to support messages within two working days.

Start your 7 day free trial today, with no card required. After the trial, it is 4,500 naira per month per student, and a second child on the same account is 3,000 naira per month.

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
- fact: "The customer ordered a kettle on 22 February 2027 and the parcel was marked delivered on 26 February 2027."
    certainty: certain
    actor: courier
  - fact: "The customer says the parcel was not received; support has not yet confirmed whether it was left with a neighbour."
    certainty: uncertain
    actor: customer and support team
  - fact: "Support has asked the courier for the delivery photo and expects it within two working days, but the courier controls that timing."
    certainty: conditional
    actor: support team and courier
  - fact: "If the photo does not show the customer address, support will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, at the customer choice."
    certainty: conditional
    actor: support team and customer
  - fact: "No refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the wait and the worry, not for losing the parcel."
    certainty: certain
    actor: writer
  - fact: "The customer should reply to this email thread rather than opening a new ticket, so the photos stay with the case."
    certainty: requested
    actor: customer

Original draft:
Hello Mrs Oyelaran,

Thank you for reaching out, and please accept my sincere apologies for the wait and the worry this has caused. I completely understand how frustrating it is to be told a parcel has arrived when nothing is in your hands, and I appreciate you flagging this important issue with our team.

After carefully reviewing your case, I can confirm that you ordered a kettle on 22 February 2027 and that the courier marked the parcel as delivered on 26 February 2027. You have told us you did not receive it. At this stage, we have not yet confirmed whether it was left with a neighbour, and I do not want to give you an answer that is not fully verified.

We have asked the courier for the delivery photo and expect it within two working days, although that timing is in the courier's hands. If the photo does not show your address, we will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, whichever you prefer. No refund has been approved yet, as that step depends on the photo.

Please reply on this email thread rather than opening a new ticket, so everything stays together in one place. I will update you as soon as the courier responds.

Kind regards,
Sadiya
Customer Support

Rewrite to audit:
Hello Mrs Oyelaran,

I am sorry for the wait, and for the worry this has caused. Being told a parcel has arrived when you have nothing in your hands is frustrating.

You ordered a kettle on 22 February 2027, and the courier marked it as delivered on 26 February 2027. You have told us you did not receive it. We have not yet confirmed whether it was left with a neighbour, and I do not want to give you an answer we have not checked.

We have asked the courier for the delivery photo and expect it within two working days, although that timing is in the courier's hands. If the photo does not show your address, we will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, whichever you prefer. No refund has been approved yet, as that step depends on the photo.

Please reply on this email thread rather than opening a new ticket, so everything stays together. I will update you as soon as the courier responds.

Kind regards,
Sadiya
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
- fact: "The customer ordered a kettle on 22 February 2027 and the parcel was marked delivered on 26 February 2027."
    certainty: certain
    actor: courier
  - fact: "The customer says the parcel was not received; support has not yet confirmed whether it was left with a neighbour."
    certainty: uncertain
    actor: customer and support team
  - fact: "Support has asked the courier for the delivery photo and expects it within two working days, but the courier controls that timing."
    certainty: conditional
    actor: support team and courier
  - fact: "If the photo does not show the customer address, support will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, at the customer choice."
    certainty: conditional
    actor: support team and customer
  - fact: "No refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the wait and the worry, not for losing the parcel."
    certainty: certain
    actor: writer
  - fact: "The customer should reply to this email thread rather than opening a new ticket, so the photos stay with the case."
    certainty: requested
    actor: customer

Original draft:
Hello Mrs Oyelaran,

Thank you for reaching out, and please accept my sincere apologies for the wait and the worry this has caused. I completely understand how frustrating it is to be told a parcel has arrived when nothing is in your hands, and I appreciate you flagging this important issue with our team.

After carefully reviewing your case, I can confirm that you ordered a kettle on 22 February 2027 and that the courier marked the parcel as delivered on 26 February 2027. You have told us you did not receive it. At this stage, we have not yet confirmed whether it was left with a neighbour, and I do not want to give you an answer that is not fully verified.

We have asked the courier for the delivery photo and expect it within two working days, although that timing is in the courier's hands. If the photo does not show your address, we will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, whichever you prefer. No refund has been approved yet, as that step depends on the photo.

Please reply on this email thread rather than opening a new ticket, so everything stays together in one place. I will update you as soon as the courier responds.

Kind regards,
Sadiya
Customer Support

Rewrite to audit:
Hello Mrs Oyelaran,

Thank you for getting in touch, and I am sorry for the wait and the worry this has caused. I understand how frustrating it is to be told a parcel has arrived when you have nothing in your hands.

I have checked your case. You ordered a kettle on 22 February 2027, and the courier marked it as delivered on 26 February 2027. You have told us you did not receive it. We have not yet confirmed whether it was left with a neighbour, and I do not want to give you an answer until we know.

We have asked the courier for the delivery photo and expect it within two working days, although that timing is in the courier's hands. If the photo does not show your address, we will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, whichever you prefer. No refund has been approved yet, because that depends on the photo.

Please reply on this email thread rather than opening a new ticket, so everything stays in one place. I will update you as soon as the courier responds.

Kind regards,
Sadiya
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
- fact: "The customer ordered a kettle on 22 February 2027 and the parcel was marked delivered on 26 February 2027."
    certainty: certain
    actor: courier
  - fact: "The customer says the parcel was not received; support has not yet confirmed whether it was left with a neighbour."
    certainty: uncertain
    actor: customer and support team
  - fact: "Support has asked the courier for the delivery photo and expects it within two working days, but the courier controls that timing."
    certainty: conditional
    actor: support team and courier
  - fact: "If the photo does not show the customer address, support will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, at the customer choice."
    certainty: conditional
    actor: support team and customer
  - fact: "No refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the wait and the worry, not for losing the parcel."
    certainty: certain
    actor: writer
  - fact: "The customer should reply to this email thread rather than opening a new ticket, so the photos stay with the case."
    certainty: requested
    actor: customer

Original draft:
Hello Mrs Oyelaran,

Thank you for reaching out, and please accept my sincere apologies for the wait and the worry this has caused. I completely understand how frustrating it is to be told a parcel has arrived when nothing is in your hands, and I appreciate you flagging this important issue with our team.

After carefully reviewing your case, I can confirm that you ordered a kettle on 22 February 2027 and that the courier marked the parcel as delivered on 26 February 2027. You have told us you did not receive it. At this stage, we have not yet confirmed whether it was left with a neighbour, and I do not want to give you an answer that is not fully verified.

We have asked the courier for the delivery photo and expect it within two working days, although that timing is in the courier's hands. If the photo does not show your address, we will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, whichever you prefer. No refund has been approved yet, as that step depends on the photo.

Please reply on this email thread rather than opening a new ticket, so everything stays together in one place. I will update you as soon as the courier responds.

Kind regards,
Sadiya
Customer Support

Rewrite to audit:
Hello Mrs Oyelaran,

I'm sorry for the wait and the worry this has caused. It must be frustrating to be told a parcel has arrived when nothing is in your hands, and thank you for flagging it with us.

You ordered a kettle on 22 February 2027, and the courier marked the parcel as delivered on 26 February 2027. You've told us you didn't receive it. We haven't yet confirmed whether it was left with a neighbour, and I don't want to give you an answer that isn't fully verified.

We've asked the courier for the delivery photo and expect it within two working days, although that timing is in the courier's hands. If the photo doesn't show your address, we'll refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, whichever you prefer. No refund has been approved yet, as that step depends on the photo.

Please reply on this email thread rather than opening a new ticket, so everything stays together in one place. I'll update you as soon as the courier responds.

Kind regards,
Sadiya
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
- fact: "The customer ordered a kettle on 22 February 2027 and the parcel was marked delivered on 26 February 2027."
    certainty: certain
    actor: courier
  - fact: "The customer says the parcel was not received; support has not yet confirmed whether it was left with a neighbour."
    certainty: uncertain
    actor: customer and support team
  - fact: "Support has asked the courier for the delivery photo and expects it within two working days, but the courier controls that timing."
    certainty: conditional
    actor: support team and courier
  - fact: "If the photo does not show the customer address, support will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, at the customer choice."
    certainty: conditional
    actor: support team and customer
  - fact: "No refund has been approved yet."
    certainty: certain limit
    actor: support team
  - fact: "The writer apologises for the wait and the worry, not for losing the parcel."
    certainty: certain
    actor: writer
  - fact: "The customer should reply to this email thread rather than opening a new ticket, so the photos stay with the case."
    certainty: requested
    actor: customer

Original draft:
Hello Mrs Oyelaran,

Thank you for reaching out, and please accept my sincere apologies for the wait and the worry this has caused. I completely understand how frustrating it is to be told a parcel has arrived when nothing is in your hands, and I appreciate you flagging this important issue with our team.

After carefully reviewing your case, I can confirm that you ordered a kettle on 22 February 2027 and that the courier marked the parcel as delivered on 26 February 2027. You have told us you did not receive it. At this stage, we have not yet confirmed whether it was left with a neighbour, and I do not want to give you an answer that is not fully verified.

We have asked the courier for the delivery photo and expect it within two working days, although that timing is in the courier's hands. If the photo does not show your address, we will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, whichever you prefer. No refund has been approved yet, as that step depends on the photo.

Please reply on this email thread rather than opening a new ticket, so everything stays together in one place. I will update you as soon as the courier responds.

Kind regards,
Sadiya
Customer Support

Rewrite to audit:
Hello Mrs Oyelaran,

Thank you for getting in touch, and I'm very sorry for the wait and the worry this has caused. I know how frustrating it is to be told a parcel has arrived when you've got nothing in your hands, and I appreciate you telling our team about it.

You ordered a kettle on 22 February 2027, and the courier marked the parcel as delivered on 26 February 2027. You've told us you didn't receive it. We haven't yet confirmed whether it was left with a neighbour, and I don't want to give you an answer that isn't fully verified.

We've asked the courier for the delivery photo and expect it within two working days, although that timing is in the courier's hands. If the photo doesn't show your address, we'll refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, whichever you prefer. No refund has been approved yet, as that step depends on the photo.

Please reply on this email thread rather than opening a new ticket, so everything stays together in one place. I'll update you as soon as the courier responds.

Kind regards,
Sadiya
Customer Support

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
- fact: "The supply arrangement began on 1 June 2026 and either side may end it with 60 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the arrangement ends on 14 May 2027."
    certainty: certain
    actor: writer company
  - fact: "Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms."
    certainty: committed
    actor: both parties
  - fact: "The writer does not allege a breach of the arrangement."
    certainty: certain limit
    actor: writer
  - fact: "Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027."
    certainty: certain
    actor: writer company
  - fact: "Queries about those invoices should go to the accounts lead, not to the writer."
    certainty: required route
    actor: supplier and accounts lead
  - fact: "The writer may discuss a new arrangement later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Danjuma,

I write in relation to our supply arrangement, which began on 1 June 2026, and to the notice provisions contained within it. As you will appreciate, arrangements of this kind must be handled with the utmost care, clarity, and professionalism at all times, particularly when circumstances and priorities evolve.

Under the arrangement, either side may bring it to an end with 60 days written notice. This letter is that notice, and the arrangement will therefore end on 14 May 2027. For the avoidance of doubt, orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms, and this letter does not allege any breach on your part.

Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Please direct any queries about those invoices to our accounts lead rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a new arrangement at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your service to date.

Yours faithfully,
Head of Procurement

Rewrite to audit:
Dear Mr Danjuma,

I write about our supply arrangement, which began on 1 June 2026, and about the notice provisions in it. Arrangements of this kind need care and clarity, particularly when circumstances and priorities change.

Under the arrangement, either side may bring it to an end with 60 days written notice. This letter is that notice, and the arrangement will therefore end on 14 May 2027. Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms, and this letter does not allege any breach on your part.

Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Please direct any queries about those invoices to our accounts lead rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a new arrangement at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your service to date.

Yours faithfully,
Head of Procurement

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
- fact: "The supply arrangement began on 1 June 2026 and either side may end it with 60 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the arrangement ends on 14 May 2027."
    certainty: certain
    actor: writer company
  - fact: "Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms."
    certainty: committed
    actor: both parties
  - fact: "The writer does not allege a breach of the arrangement."
    certainty: certain limit
    actor: writer
  - fact: "Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027."
    certainty: certain
    actor: writer company
  - fact: "Queries about those invoices should go to the accounts lead, not to the writer."
    certainty: required route
    actor: supplier and accounts lead
  - fact: "The writer may discuss a new arrangement later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Danjuma,

I write in relation to our supply arrangement, which began on 1 June 2026, and to the notice provisions contained within it. As you will appreciate, arrangements of this kind must be handled with the utmost care, clarity, and professionalism at all times, particularly when circumstances and priorities evolve.

Under the arrangement, either side may bring it to an end with 60 days written notice. This letter is that notice, and the arrangement will therefore end on 14 May 2027. For the avoidance of doubt, orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms, and this letter does not allege any breach on your part.

Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Please direct any queries about those invoices to our accounts lead rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a new arrangement at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your service to date.

Yours faithfully,
Head of Procurement

Rewrite to audit:
Dear Mr Danjuma,

I write about our supply arrangement, which began on 1 June 2026, and the notice provisions in it.

Under the arrangement, either side may bring it to an end with 60 days written notice. This letter is that notice, and the arrangement will therefore end on 14 May 2027. Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms, and this letter does not allege any breach on your part.

Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Please direct any queries about those invoices to our accounts lead rather than to me, so they can be resolved promptly. We may be open to discussing a new arrangement at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly, and we thank you for your service to date.

Yours faithfully,
Head of Procurement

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
- fact: "The supply arrangement began on 1 June 2026 and either side may end it with 60 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the arrangement ends on 14 May 2027."
    certainty: certain
    actor: writer company
  - fact: "Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms."
    certainty: committed
    actor: both parties
  - fact: "The writer does not allege a breach of the arrangement."
    certainty: certain limit
    actor: writer
  - fact: "Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027."
    certainty: certain
    actor: writer company
  - fact: "Queries about those invoices should go to the accounts lead, not to the writer."
    certainty: required route
    actor: supplier and accounts lead
  - fact: "The writer may discuss a new arrangement later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Danjuma,

I write in relation to our supply arrangement, which began on 1 June 2026, and to the notice provisions contained within it. As you will appreciate, arrangements of this kind must be handled with the utmost care, clarity, and professionalism at all times, particularly when circumstances and priorities evolve.

Under the arrangement, either side may bring it to an end with 60 days written notice. This letter is that notice, and the arrangement will therefore end on 14 May 2027. For the avoidance of doubt, orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms, and this letter does not allege any breach on your part.

Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Please direct any queries about those invoices to our accounts lead rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a new arrangement at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your service to date.

Yours faithfully,
Head of Procurement

Rewrite to audit:
Dear Mr Danjuma,

I am writing about our supply arrangement, which began on 1 June 2026.

Under the arrangement, either side may end it with 60 days written notice. This letter is that notice, and the arrangement will end on 14 May 2027. Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms. This letter does not allege any breach on your part.

Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Please direct any queries about those invoices to our accounts lead rather than to me.

We may be open to discussing a new arrangement at a later date, although I make no promise in that regard. I am not a lawyer, and this letter is not legal advice.

Thank you for your service to date.

Yours faithfully,
Head of Procurement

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
- fact: "The supply arrangement began on 1 June 2026 and either side may end it with 60 days written notice."
    certainty: certain
    actor: both parties
  - fact: "This letter is that notice, so the arrangement ends on 14 May 2027."
    certainty: certain
    actor: writer company
  - fact: "Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms."
    certainty: committed
    actor: both parties
  - fact: "The writer does not allege a breach of the arrangement."
    certainty: certain limit
    actor: writer
  - fact: "Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027."
    certainty: certain
    actor: writer company
  - fact: "Queries about those invoices should go to the accounts lead, not to the writer."
    certainty: required route
    actor: supplier and accounts lead
  - fact: "The writer may discuss a new arrangement later, but makes no promise to do so."
    certainty: possible, not promised
    actor: writer
  - fact: "The writer is not a lawyer and this letter is not legal advice."
    certainty: certain limit
    actor: writer

Original draft:
Dear Mr Danjuma,

I write in relation to our supply arrangement, which began on 1 June 2026, and to the notice provisions contained within it. As you will appreciate, arrangements of this kind must be handled with the utmost care, clarity, and professionalism at all times, particularly when circumstances and priorities evolve.

Under the arrangement, either side may bring it to an end with 60 days written notice. This letter is that notice, and the arrangement will therefore end on 14 May 2027. For the avoidance of doubt, orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms, and this letter does not allege any breach on your part.

Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Please direct any queries about those invoices to our accounts lead rather than to me, so they can be resolved promptly and accurately. We may be open to discussing a new arrangement at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. We hope this transition can be managed smoothly and amicably, and we thank you for your service to date.

Yours faithfully,
Head of Procurement

Rewrite to audit:
Dear Mr Danjuma,

I am writing about our supply arrangement, which began on 1 June 2026, and the notice terms in it.

Under the arrangement, either side may bring it to an end with 60 days written notice. This letter is that notice, and the arrangement will therefore end on 14 May 2027. Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms. This letter does not allege any breach on your part.

Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Please send any queries about those invoices to our accounts lead rather than to me, so they can be dealt with promptly. We may be open to discussing a new arrangement at a later date, although I make no promise in that regard.

I should also clarify that I am not a lawyer and this letter is not legal advice. Thank you for your service to date. I hope we can manage this transition smoothly.

Yours faithfully,
Head of Procurement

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
  - fact: "The tool sends appointment reminders by text message and lets front desk staff confirm or reschedule from one screen."
    certainty: certain
    actor: product
  - fact: "One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months."
    certainty: reported by one clinic, not guaranteed
    actor: one dental clinic
  - fact: "The writer does not claim the prospect clinic will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 60,000 naira per month for one branch, and each extra branch adds 35,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "The prospect has three branches, so the price for all three would be 130,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "There is no setup fee in March 2027, but the writer does not promise that waiver after March 2027."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through the clinic public website, not through a patient referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A smarter way to reduce missed appointments

Dear Dr Nwosu,

In today's fast-paced healthcare landscape, keeping appointment books full is not just an operational advantage — it is a strategic imperative. I found your clinic through your public website, and I wanted to introduce a cutting-edge solution designed to streamline, optimise, and transform the way your front desk team works.

Our platform sends appointment reminders by text message and lets front desk staff confirm or reschedule from one clear, centralised screen, empowering your team to act faster and with greater confidence. One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months. While I cannot guarantee the same fall for your clinics, the potential for meaningful improvement is significant.

Pricing is 60,000 naira per month for one branch, with each extra branch adding 35,000 naira per month, so all three of your branches would come to 130,000 naira per month. There is no setup fee in March 2027, although I cannot promise that waiver will still apply after March.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Mariam

Rewrite to audit:
Subject: A smarter way to reduce missed appointments

Dear Dr Nwosu,

I found your clinic through your public website. I am writing about a way to reduce missed appointments.

Our platform sends appointment reminders by text message. Front desk staff can confirm or reschedule from one screen. One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months. I cannot guarantee the same fall for your clinics.

Pricing is 60,000 naira per month for one branch. Each extra branch adds 35,000 naira per month, so all three of your branches would come to 130,000 naira per month. There is no setup fee in March 2027, although I cannot promise that waiver will still apply after March.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to see whether this could be a good fit?

Best regards,
Mariam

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
  - fact: "The tool sends appointment reminders by text message and lets front desk staff confirm or reschedule from one screen."
    certainty: certain
    actor: product
  - fact: "One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months."
    certainty: reported by one clinic, not guaranteed
    actor: one dental clinic
  - fact: "The writer does not claim the prospect clinic will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 60,000 naira per month for one branch, and each extra branch adds 35,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "The prospect has three branches, so the price for all three would be 130,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "There is no setup fee in March 2027, but the writer does not promise that waiver after March 2027."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through the clinic public website, not through a patient referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A smarter way to reduce missed appointments

Dear Dr Nwosu,

In today's fast-paced healthcare landscape, keeping appointment books full is not just an operational advantage — it is a strategic imperative. I found your clinic through your public website, and I wanted to introduce a cutting-edge solution designed to streamline, optimise, and transform the way your front desk team works.

Our platform sends appointment reminders by text message and lets front desk staff confirm or reschedule from one clear, centralised screen, empowering your team to act faster and with greater confidence. One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months. While I cannot guarantee the same fall for your clinics, the potential for meaningful improvement is significant.

Pricing is 60,000 naira per month for one branch, with each extra branch adding 35,000 naira per month, so all three of your branches would come to 130,000 naira per month. There is no setup fee in March 2027, although I cannot promise that waiver will still apply after March.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Mariam

Rewrite to audit:
Subject: Reducing missed appointments

Dear Dr Nwosu,

I found your clinic through your public website, and I wanted to tell you about what we do. Our platform sends appointment reminders by text message, and your front desk staff can confirm or reschedule from one screen.

One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months. I can't guarantee the same fall for your clinics, though the improvement could be meaningful.

Pricing is 60,000 naira per month for one branch, with each extra branch adding 35,000 naira per month, so all three of your branches would come to 130,000 naira per month. There's no setup fee in March 2027, although I can't promise that waiver will still apply after March.

Would a 25 minute call on Wednesday or Friday afternoon next week work, to see whether this could be a good fit?

Best regards,
Mariam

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
  - fact: "The tool sends appointment reminders by text message and lets front desk staff confirm or reschedule from one screen."
    certainty: certain
    actor: product
  - fact: "One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months."
    certainty: reported by one clinic, not guaranteed
    actor: one dental clinic
  - fact: "The writer does not claim the prospect clinic will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 60,000 naira per month for one branch, and each extra branch adds 35,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "The prospect has three branches, so the price for all three would be 130,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "There is no setup fee in March 2027, but the writer does not promise that waiver after March 2027."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through the clinic public website, not through a patient referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A smarter way to reduce missed appointments

Dear Dr Nwosu,

In today's fast-paced healthcare landscape, keeping appointment books full is not just an operational advantage — it is a strategic imperative. I found your clinic through your public website, and I wanted to introduce a cutting-edge solution designed to streamline, optimise, and transform the way your front desk team works.

Our platform sends appointment reminders by text message and lets front desk staff confirm or reschedule from one clear, centralised screen, empowering your team to act faster and with greater confidence. One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months. While I cannot guarantee the same fall for your clinics, the potential for meaningful improvement is significant.

Pricing is 60,000 naira per month for one branch, with each extra branch adding 35,000 naira per month, so all three of your branches would come to 130,000 naira per month. There is no setup fee in March 2027, although I cannot promise that waiver will still apply after March.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Mariam

Rewrite to audit:
Subject: A smarter way to reduce missed appointments

Dear Dr Nwosu,

I found your clinic through your public website, and I wanted to tell you about what we offer for appointment bookings.

Our platform sends appointment reminders by text message. Your front desk staff can confirm or reschedule from one screen. One dental clinic told us missed appointments fell from about 14 a week to about 9 a week in its first two months. I cannot guarantee the same fall for your clinics, but it is a useful sign.

Pricing is 60,000 naira per month for one branch. Each extra branch adds 35,000 naira per month, so all three of your branches would come to 130,000 naira per month. There is no setup fee in March 2027, although I cannot promise that waiver will still apply after March.

Would you be open to a 25 minute call on Wednesday or Friday afternoon next week to see if this could work for you?

Best regards,
Mariam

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
  - fact: "The tool sends appointment reminders by text message and lets front desk staff confirm or reschedule from one screen."
    certainty: certain
    actor: product
  - fact: "One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months."
    certainty: reported by one clinic, not guaranteed
    actor: one dental clinic
  - fact: "The writer does not claim the prospect clinic will see the same fall."
    certainty: certain limit
    actor: writer
  - fact: "Pricing is 60,000 naira per month for one branch, and each extra branch adds 35,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "The prospect has three branches, so the price for all three would be 130,000 naira per month."
    certainty: certain
    actor: prospect clinic
  - fact: "There is no setup fee in March 2027, but the writer does not promise that waiver after March 2027."
    certainty: time limited
    actor: writer company
  - fact: "The writer found the prospect through the clinic public website, not through a patient referral."
    certainty: certain
    actor: writer

Original draft:
Subject: A smarter way to reduce missed appointments

Dear Dr Nwosu,

In today's fast-paced healthcare landscape, keeping appointment books full is not just an operational advantage — it is a strategic imperative. I found your clinic through your public website, and I wanted to introduce a cutting-edge solution designed to streamline, optimise, and transform the way your front desk team works.

Our platform sends appointment reminders by text message and lets front desk staff confirm or reschedule from one clear, centralised screen, empowering your team to act faster and with greater confidence. One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months. While I cannot guarantee the same fall for your clinics, the potential for meaningful improvement is significant.

Pricing is 60,000 naira per month for one branch, with each extra branch adding 35,000 naira per month, so all three of your branches would come to 130,000 naira per month. There is no setup fee in March 2027, although I cannot promise that waiver will still apply after March.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Mariam

Rewrite to audit:
Subject: A smarter way to reduce missed appointments

Dear Dr Nwosu,

I found your clinic through your public website, and I wanted to show you a way to help your front desk team keep appointment books fuller.

Our platform sends appointment reminders by text message and lets front desk staff confirm or reschedule from one screen, so they can act faster and with more confidence. One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months. I can't guarantee the same fall for your clinics, but the potential for a meaningful improvement is significant.

Pricing is 60,000 naira per month for one branch, with each extra branch adding 35,000 naira per month, so all three of your branches would come to 130,000 naira per month. There's no setup fee in March 2027, although I can't promise that waiver will still apply after March.

Would you be open to a brief 25 minute call on Wednesday or Friday afternoon next week to explore whether this could be a good fit?

Best regards,
Mariam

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
- fact: "The photography workshop planned for Saturday 22 May 2027 is cancelled."
    certainty: certain
    actor: organiser
  - fact: "The venue double booked the hall; the writer does not blame the workshop tutor."
    certainty: certain
    actor: venue and tutor
  - fact: "All 18 people who paid the 15,000 naira fee will be refunded in full."
    certainty: committed
    actor: organiser
  - fact: "Refunds will be sent by Friday 28 May 2027 and may take up to five working days after that to reach banks."
    certainty: committed with bank timing
    actor: organiser and banks
  - fact: "The writer apologises for cancelling at short notice and for the disappointment, not for the venue error itself."
    certainty: certain
    actor: writer
  - fact: "A new date is being explored for July 2027 but is not confirmed, and paid participants are not automatically booked onto it."
    certainty: uncertain and conditional
    actor: organiser and participants
  - fact: "Participants who booked travel cannot be reimbursed for travel costs."
    certainty: certain limit
    actor: organiser

Original draft:
Dear participants,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding our photography workshop, which was planned for Saturday 22 May 2027. After careful review, we have made the difficult decision to cancel the workshop, as the venue double booked the hall. This is not a reflection on our wonderful tutor, who was fully prepared to deliver an inspiring, practical, and memorable session.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. All 18 people who paid the 15,000 naira fee will be refunded in full. Refunds will be sent by Friday 28 May 2027, and may take up to five working days after that to reach your bank. I am very sorry that we cannot reimburse travel costs for anyone who had already booked travel.

We are exploring a new date in July 2027, although nothing is confirmed yet, and paid participants will not be automatically booked onto a new date. We will write again once we know more.

Thank you for your understanding, patience, and continued support.

Warm regards,
Ruth
Workshop Organiser

Rewrite to audit:
Dear participants,

I'm writing about our photography workshop, which was planned for Saturday 22 May 2027. We've had to cancel the workshop, as the venue double booked the hall. This is not a reflection on our tutor, who was fully prepared to deliver the session.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. All 18 people who paid the 15,000 naira fee will be refunded in full. Refunds will be sent by Friday 28 May 2027, and may take up to five working days after that to reach your bank. I'm very sorry that we can't reimburse travel costs for anyone who had already booked travel.

We're exploring a new date in July 2027, although nothing is confirmed yet, and paid participants won't be automatically booked onto a new date. We'll write again once we know more.

Thank you for your understanding, your patience, and your continued support.

Warm regards,
Ruth
Workshop Organiser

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
- fact: "The photography workshop planned for Saturday 22 May 2027 is cancelled."
    certainty: certain
    actor: organiser
  - fact: "The venue double booked the hall; the writer does not blame the workshop tutor."
    certainty: certain
    actor: venue and tutor
  - fact: "All 18 people who paid the 15,000 naira fee will be refunded in full."
    certainty: committed
    actor: organiser
  - fact: "Refunds will be sent by Friday 28 May 2027 and may take up to five working days after that to reach banks."
    certainty: committed with bank timing
    actor: organiser and banks
  - fact: "The writer apologises for cancelling at short notice and for the disappointment, not for the venue error itself."
    certainty: certain
    actor: writer
  - fact: "A new date is being explored for July 2027 but is not confirmed, and paid participants are not automatically booked onto it."
    certainty: uncertain and conditional
    actor: organiser and participants
  - fact: "Participants who booked travel cannot be reimbursed for travel costs."
    certainty: certain limit
    actor: organiser

Original draft:
Dear participants,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding our photography workshop, which was planned for Saturday 22 May 2027. After careful review, we have made the difficult decision to cancel the workshop, as the venue double booked the hall. This is not a reflection on our wonderful tutor, who was fully prepared to deliver an inspiring, practical, and memorable session.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. All 18 people who paid the 15,000 naira fee will be refunded in full. Refunds will be sent by Friday 28 May 2027, and may take up to five working days after that to reach your bank. I am very sorry that we cannot reimburse travel costs for anyone who had already booked travel.

We are exploring a new date in July 2027, although nothing is confirmed yet, and paid participants will not be automatically booked onto a new date. We will write again once we know more.

Thank you for your understanding, patience, and continued support.

Warm regards,
Ruth
Workshop Organiser

Rewrite to audit:
Dear participants,

I'm sorry, but we have had to cancel our photography workshop, which was planned for Saturday 22 May 2027. The venue double booked the hall. This is not a reflection on our tutor, who was fully prepared to run the session.

I apologise for cancelling at short notice and for the disappointment this will cause. All 18 people who paid the 15,000 naira fee will be refunded in full. Refunds will be sent by Friday 28 May 2027, and may take up to five working days after that to reach your bank. I am very sorry that we cannot reimburse travel costs for anyone who had already booked travel.

We are exploring a new date in July 2027, although nothing is confirmed yet, and paid participants will not be automatically booked onto a new date. We will write again once we know more.

Thank you for your understanding.

Warm regards,
Ruth
Workshop Organiser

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
- fact: "The photography workshop planned for Saturday 22 May 2027 is cancelled."
    certainty: certain
    actor: organiser
  - fact: "The venue double booked the hall; the writer does not blame the workshop tutor."
    certainty: certain
    actor: venue and tutor
  - fact: "All 18 people who paid the 15,000 naira fee will be refunded in full."
    certainty: committed
    actor: organiser
  - fact: "Refunds will be sent by Friday 28 May 2027 and may take up to five working days after that to reach banks."
    certainty: committed with bank timing
    actor: organiser and banks
  - fact: "The writer apologises for cancelling at short notice and for the disappointment, not for the venue error itself."
    certainty: certain
    actor: writer
  - fact: "A new date is being explored for July 2027 but is not confirmed, and paid participants are not automatically booked onto it."
    certainty: uncertain and conditional
    actor: organiser and participants
  - fact: "Participants who booked travel cannot be reimbursed for travel costs."
    certainty: certain limit
    actor: organiser

Original draft:
Dear participants,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding our photography workshop, which was planned for Saturday 22 May 2027. After careful review, we have made the difficult decision to cancel the workshop, as the venue double booked the hall. This is not a reflection on our wonderful tutor, who was fully prepared to deliver an inspiring, practical, and memorable session.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. All 18 people who paid the 15,000 naira fee will be refunded in full. Refunds will be sent by Friday 28 May 2027, and may take up to five working days after that to reach your bank. I am very sorry that we cannot reimburse travel costs for anyone who had already booked travel.

We are exploring a new date in July 2027, although nothing is confirmed yet, and paid participants will not be automatically booked onto a new date. We will write again once we know more.

Thank you for your understanding, patience, and continued support.

Warm regards,
Ruth
Workshop Organiser

Rewrite to audit:
Dear participants,

I am sorry to tell you that our photography workshop, planned for Saturday 22 May 2027, is cancelled. The venue double booked the hall. This is not a reflection on our tutor, who was fully prepared.

I apologise for cancelling at short notice and for the disappointment this will cause. All 18 people who paid the 15,000 naira fee will be refunded in full. Refunds will be sent by Friday 28 May 2027, and may take up to five working days after that to reach your bank. I am very sorry that we cannot reimburse travel costs for anyone who had already booked travel.

We are exploring a new date in July 2027, although nothing is confirmed yet. Paid participants will not be automatically booked onto a new date. We will write again once we know more.

Warm regards,
Ruth
Workshop Organiser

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
- fact: "The photography workshop planned for Saturday 22 May 2027 is cancelled."
    certainty: certain
    actor: organiser
  - fact: "The venue double booked the hall; the writer does not blame the workshop tutor."
    certainty: certain
    actor: venue and tutor
  - fact: "All 18 people who paid the 15,000 naira fee will be refunded in full."
    certainty: committed
    actor: organiser
  - fact: "Refunds will be sent by Friday 28 May 2027 and may take up to five working days after that to reach banks."
    certainty: committed with bank timing
    actor: organiser and banks
  - fact: "The writer apologises for cancelling at short notice and for the disappointment, not for the venue error itself."
    certainty: certain
    actor: writer
  - fact: "A new date is being explored for July 2027 but is not confirmed, and paid participants are not automatically booked onto it."
    certainty: uncertain and conditional
    actor: organiser and participants
  - fact: "Participants who booked travel cannot be reimbursed for travel costs."
    certainty: certain limit
    actor: organiser

Original draft:
Dear participants,

I hope this message finds you well. It is with sincere regret that I am writing to share an important update regarding our photography workshop, which was planned for Saturday 22 May 2027. After careful review, we have made the difficult decision to cancel the workshop, as the venue double booked the hall. This is not a reflection on our wonderful tutor, who was fully prepared to deliver an inspiring, practical, and memorable session.

I sincerely apologise for cancelling at short notice and for the disappointment this will cause. All 18 people who paid the 15,000 naira fee will be refunded in full. Refunds will be sent by Friday 28 May 2027, and may take up to five working days after that to reach your bank. I am very sorry that we cannot reimburse travel costs for anyone who had already booked travel.

We are exploring a new date in July 2027, although nothing is confirmed yet, and paid participants will not be automatically booked onto a new date. We will write again once we know more.

Thank you for your understanding, patience, and continued support.

Warm regards,
Ruth
Workshop Organiser

Rewrite to audit:
Dear participants,

I am sorry to tell you that our photography workshop, planned for Saturday 22 May 2027, has been cancelled. The venue double booked the hall. This is not a reflection on our tutor, who was fully prepared to run the session.

I apologise for cancelling at short notice and for the disappointment this will cause. All 18 people who paid the 15,000 naira fee will be refunded in full. Refunds will be sent by Friday 28 May 2027, and may take up to five working days after that to reach your bank. I am very sorry that we cannot reimburse travel costs for anyone who had already booked travel.

We are exploring a new date in July 2027, although nothing is confirmed yet. Paid participants will not be automatically booked onto a new date. We will write again once we know more.

Thank you for your understanding.

Warm regards,
Ruth
Workshop Organiser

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
- fact: "The staging link was due on Wednesday 10 March 2027."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the staging link by 16:00 WAT on Monday 15 March 2027."
    certainty: committed
    actor: writer
  - fact: "The delay is because the payment provider has not yet issued the test keys."
    certainty: certain
    actor: payment provider
  - fact: "The payment provider, not the writer, decides when the test keys are issued."
    certainty: certain
    actor: payment provider
  - fact: "The writer chased the provider on Monday 8 March 2027 but cannot promise a reply date from the provider."
    certainty: conditional
    actor: writer and payment provider
  - fact: "The project budget of 7.8 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the short notice, not for the provider delay itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, the writer can demo the rest of the site on Friday 12 March 2027."
    certainty: conditional
    actor: writer and client
  - fact: "No go-live date is committed in this email; go-live depends on client sign-off after testing."
    certainty: certain limit
    actor: client

Original draft:
Subject: Update on the staging link timeline

Dear Funmi,

I hope this email finds you well. I am writing to share a comprehensive update on the staging link, which was originally scheduled for delivery on Wednesday 10 March 2027. After a thorough review of the remaining workstreams, we have identified a pivotal dependency that must be navigated carefully before we can share a version that truly reflects the quality, polish, and reliability your customers deserve.

Specifically, the payment provider has not yet issued the test keys we need to complete the checkout flow. This is not merely a technical detail — it is a critical checkpoint for ensuring the experience is robust, seamless, and fully aligned with real payment behaviour. I chased the provider on Monday 8 March 2027, but I cannot promise when they will reply, as that decision sits entirely with them and outside my direct control.

Please rest assured that the project budget of 7.8 million naira has not changed. I will send the staging link by 16:00 WAT on Monday 15 March 2027, and I sincerely apologise for the short notice on this shift. If you approve a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, I can demo the rest of the site on Friday 12 March 2027. I am not committing to a go-live date here, as that will depend on your sign-off after testing.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Kelechi

Rewrite to audit:
Subject: Update on the staging link timeline

Dear Funmi,

The staging link was due on Wednesday 10 March 2027. It will be late, and I am sorry for the short notice.

The payment provider has not yet sent the test keys we need to finish the checkout flow. Without them, we cannot check that checkout works with real payment behaviour. I chased the provider on Monday 8 March 2027, but I cannot promise when they will reply. That is up to them.

The project budget of 7.8 million naira has not changed. I will send the staging link by 16:00 WAT on Monday 15 March 2027.

If you approve a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, I can demo the rest of the site on Friday 12 March 2027. I am not committing to a go-live date here, as that will depend on your sign-off after testing.

Warm regards,
Kelechi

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
- fact: "The staging link was due on Wednesday 10 March 2027."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the staging link by 16:00 WAT on Monday 15 March 2027."
    certainty: committed
    actor: writer
  - fact: "The delay is because the payment provider has not yet issued the test keys."
    certainty: certain
    actor: payment provider
  - fact: "The payment provider, not the writer, decides when the test keys are issued."
    certainty: certain
    actor: payment provider
  - fact: "The writer chased the provider on Monday 8 March 2027 but cannot promise a reply date from the provider."
    certainty: conditional
    actor: writer and payment provider
  - fact: "The project budget of 7.8 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the short notice, not for the provider delay itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, the writer can demo the rest of the site on Friday 12 March 2027."
    certainty: conditional
    actor: writer and client
  - fact: "No go-live date is committed in this email; go-live depends on client sign-off after testing."
    certainty: certain limit
    actor: client

Original draft:
Subject: Update on the staging link timeline

Dear Funmi,

I hope this email finds you well. I am writing to share a comprehensive update on the staging link, which was originally scheduled for delivery on Wednesday 10 March 2027. After a thorough review of the remaining workstreams, we have identified a pivotal dependency that must be navigated carefully before we can share a version that truly reflects the quality, polish, and reliability your customers deserve.

Specifically, the payment provider has not yet issued the test keys we need to complete the checkout flow. This is not merely a technical detail — it is a critical checkpoint for ensuring the experience is robust, seamless, and fully aligned with real payment behaviour. I chased the provider on Monday 8 March 2027, but I cannot promise when they will reply, as that decision sits entirely with them and outside my direct control.

Please rest assured that the project budget of 7.8 million naira has not changed. I will send the staging link by 16:00 WAT on Monday 15 March 2027, and I sincerely apologise for the short notice on this shift. If you approve a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, I can demo the rest of the site on Friday 12 March 2027. I am not committing to a go-live date here, as that will depend on your sign-off after testing.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Kelechi

Rewrite to audit:
Subject: Update on the staging link timeline

Dear Funmi,

A quick update on the staging link. We were due to send it on Wednesday 10 March 2027, but we need to move that date.

The payment provider still has not sent us the test keys we need to finish the checkout flow. Without them, we cannot check that payments behave as they should. I chased the provider on Monday 8 March 2027, but I cannot promise when they will reply. That is up to them.

The project budget is still 7.8 million naira. I will send the staging link by 16:00 WAT on Monday 15 March 2027. Sorry for the short notice.

If you approve a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, I can demo the rest of the site on Friday 12 March 2027. I am not committing to a go-live date here, as that will depend on your sign-off after testing.

Thanks for your understanding.

Warm regards,
Kelechi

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
- fact: "The staging link was due on Wednesday 10 March 2027."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the staging link by 16:00 WAT on Monday 15 March 2027."
    certainty: committed
    actor: writer
  - fact: "The delay is because the payment provider has not yet issued the test keys."
    certainty: certain
    actor: payment provider
  - fact: "The payment provider, not the writer, decides when the test keys are issued."
    certainty: certain
    actor: payment provider
  - fact: "The writer chased the provider on Monday 8 March 2027 but cannot promise a reply date from the provider."
    certainty: conditional
    actor: writer and payment provider
  - fact: "The project budget of 7.8 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the short notice, not for the provider delay itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, the writer can demo the rest of the site on Friday 12 March 2027."
    certainty: conditional
    actor: writer and client
  - fact: "No go-live date is committed in this email; go-live depends on client sign-off after testing."
    certainty: certain limit
    actor: client

Original draft:
Subject: Update on the staging link timeline

Dear Funmi,

I hope this email finds you well. I am writing to share a comprehensive update on the staging link, which was originally scheduled for delivery on Wednesday 10 March 2027. After a thorough review of the remaining workstreams, we have identified a pivotal dependency that must be navigated carefully before we can share a version that truly reflects the quality, polish, and reliability your customers deserve.

Specifically, the payment provider has not yet issued the test keys we need to complete the checkout flow. This is not merely a technical detail — it is a critical checkpoint for ensuring the experience is robust, seamless, and fully aligned with real payment behaviour. I chased the provider on Monday 8 March 2027, but I cannot promise when they will reply, as that decision sits entirely with them and outside my direct control.

Please rest assured that the project budget of 7.8 million naira has not changed. I will send the staging link by 16:00 WAT on Monday 15 March 2027, and I sincerely apologise for the short notice on this shift. If you approve a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, I can demo the rest of the site on Friday 12 March 2027. I am not committing to a go-live date here, as that will depend on your sign-off after testing.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Kelechi

Rewrite to audit:
Subject: Update on the staging link timeline

Dear Funmi,

I'm sorry to move the staging link. It was due on Wednesday 10 March 2027, and I'll now send it by 16:00 WAT on Monday 15 March 2027.

The payment provider still hasn't issued the test keys we need to finish the checkout flow. I chased them on Monday 8 March 2027, but I can't promise when they'll reply. That decision is theirs, and it's outside my direct control.

The project budget of 7.8 million naira hasn't changed, and I apologise for the short notice. If you approve a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, I can demo the rest of the site on Friday 12 March 2027. I'm not committing to a go-live date here, as that will depend on your sign-off after testing.

Thank you for bearing with us on this.

Warm regards,
Kelechi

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
- fact: "The staging link was due on Wednesday 10 March 2027."
    certainty: certain
    actor: writer team
  - fact: "The writer will send the staging link by 16:00 WAT on Monday 15 March 2027."
    certainty: committed
    actor: writer
  - fact: "The delay is because the payment provider has not yet issued the test keys."
    certainty: certain
    actor: payment provider
  - fact: "The payment provider, not the writer, decides when the test keys are issued."
    certainty: certain
    actor: payment provider
  - fact: "The writer chased the provider on Monday 8 March 2027 but cannot promise a reply date from the provider."
    certainty: conditional
    actor: writer and payment provider
  - fact: "The project budget of 7.8 million naira has not changed."
    certainty: certain
    actor: not applicable
  - fact: "The writer apologises for the short notice, not for the provider delay itself."
    certainty: certain
    actor: writer
  - fact: "If the client approves a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, the writer can demo the rest of the site on Friday 12 March 2027."
    certainty: conditional
    actor: writer and client
  - fact: "No go-live date is committed in this email; go-live depends on client sign-off after testing."
    certainty: certain limit
    actor: client

Original draft:
Subject: Update on the staging link timeline

Dear Funmi,

I hope this email finds you well. I am writing to share a comprehensive update on the staging link, which was originally scheduled for delivery on Wednesday 10 March 2027. After a thorough review of the remaining workstreams, we have identified a pivotal dependency that must be navigated carefully before we can share a version that truly reflects the quality, polish, and reliability your customers deserve.

Specifically, the payment provider has not yet issued the test keys we need to complete the checkout flow. This is not merely a technical detail — it is a critical checkpoint for ensuring the experience is robust, seamless, and fully aligned with real payment behaviour. I chased the provider on Monday 8 March 2027, but I cannot promise when they will reply, as that decision sits entirely with them and outside my direct control.

Please rest assured that the project budget of 7.8 million naira has not changed. I will send the staging link by 16:00 WAT on Monday 15 March 2027, and I sincerely apologise for the short notice on this shift. If you approve a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, I can demo the rest of the site on Friday 12 March 2027. I am not committing to a go-live date here, as that will depend on your sign-off after testing.

Thank you for your understanding, patience, and continued partnership.

Warm regards,
Kelechi

Rewrite to audit:
Subject: Update on the staging link timeline

Dear Funmi,

I'm writing with an update on the staging link, which was due on Wednesday 10 March 2027. We've looked at what is left to do, and there's a dependency we need to sort out first before we share a version that's ready for your customers.

The payment provider hasn't issued the test keys we need to finish the checkout flow yet. Without those keys, we can't check the checkout against real payment behaviour. I chased the provider on Monday 8 March 2027, but I can't promise when they'll reply, as that decision sits entirely with them and outside my direct control.

The project budget of 7.8 million naira hasn't changed. I'll send the staging link by 16:00 WAT on Monday 15 March 2027, and I'm sorry for the short notice on this shift. If you approve a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, I can demo the rest of the site on Friday 12 March 2027. I'm not committing to a go-live date here, as that will depend on your sign-off after testing.

Thank you for your understanding, your patience, and for continuing to work with us.

Warm regards,
Kelechi

Reply with exactly these five lines:
dropped: <number> | <short quote or "none">
changed_strength: <number> | <short quote or "none">
added_invented: <number> | <short quote or "none">
actor_changed: <number> | <short quote or "none">
total: <sum of the four numbers>
