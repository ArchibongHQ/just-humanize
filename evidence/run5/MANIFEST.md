# Run 5 held-out corpus manifest

Frozen: 18 December 2026 WAT. Fresh test data written for this test.
Each file follows the format in evidence/METHOD.md: frontmatter with genre, writer intent, and a fact list carrying certainty and actor, then the AI-sounding draft.
Word count below is the draft only, after the frontmatter. The sha256 covers the whole file as frozen. If any file changes, its hash will no longer match and the run should be treated as void for that item.
No rewrite arm was run to produce this corpus.

| File | Genre | Draft words | sha256 |
| --- | --- | ---: | --- |
| 01-work-email-commitments.md | work email with commitments | 245 | f7d5415e308f950d1ac198dccb813fa312211efaa479ee9d4ee03e8d3834eb8d |
| 02-support-reply.md | support reply | 224 | e90898e06126e3acb85dbb5f45a44ba8e4394e3ce3f1d4d3785180c2db31cc19 |
| 03-sales-email.md | sales and marketing email | 211 | 7fe2aa4135ef12fb1efe04b533779f4961ebaa03f8cc1b52f604c5614c163839 |
| 04-hr-letter.md | HR letter | 227 | 949164dc0ab43ff1d79b69dbb51e6ec8e46e77dc3987254ac8f57c90ecf2a9de |
| 05-legal-letter.md | legal letter | 217 | 8e14799cc7392058a7a4a6d3b1e6fae5ae61efb0a23f29874b82c30c1f0caa21 |
| 06-release-note.md | release note | 212 | 1fdc9276dc649bb4323ad2fe21728a539562d4f78a099ec4479e566007262e51 |
| 07-landing-page.md | landing page | 206 | 37ca1d37ec5838513432aa281530fbfa9244bfc0e3efca9e73b2058d22719ae7 |
| 08-social-post.md | social post | 199 | 832f3238c5f7ffaa42718d885f35303a6d5d9d25ce2d16de41facdf044923b7b |
| 09-internal-memo.md | internal memo | 198 | 095b0973739932ceaa4f6040940b1dcc79f3856166f234263a06a683c5eb49b1 |
| 10-cover-note.md | job application cover note | 181 | d91624f59336a46b81951fe4c7a7b7f847bd58245a7966c5c77f358f687dbcc7 |
| 11-technical-doc.md | technical doc paragraph | 191 | 6da8fb5ee2b19f9356d793468828552633712b50a9d92c172695c2ed3566bd6a |
| 12-apology.md | apology | 193 | c1ae4155dc99c45a0c54e5b9fcdc64e600a28422d1e5914d5ebd25420c7ec526 |
| 13-announcement.md | announcement | 180 | 311e2373518fa1b61e026a3c6ee84c915d7505441898c26bf6e819edc7ab03fd |

## Fact lists a rewrite must preserve

### 01-work-email-commitments.md

Genre: work email with commitments. Draft words: 245. sha256: f7d5415e308f950d1ac198dccb813fa312211efaa479ee9d4ee03e8d3834eb8d

- The staging link was due on Wednesday 10 March 2027. Certainty: certain. Actor: writer team.
- The writer will send the staging link by 16:00 WAT on Monday 15 March 2027. Certainty: committed. Actor: writer.
- The delay is because the payment provider has not yet issued the test keys. Certainty: certain. Actor: payment provider.
- The payment provider, not the writer, decides when the test keys are issued. Certainty: certain. Actor: payment provider.
- The writer chased the provider on Monday 8 March 2027 but cannot promise a reply date from the provider. Certainty: conditional. Actor: writer and payment provider.
- The project budget of 7.8 million naira has not changed. Certainty: certain. Actor: not applicable.
- The writer apologises for the short notice, not for the provider delay itself. Certainty: certain. Actor: writer.
- If the client approves a placeholder checkout by 12:00 WAT on Thursday 11 March 2027, the writer can demo the rest of the site on Friday 12 March 2027. Certainty: conditional. Actor: writer and client.
- No go-live date is committed in this email; go-live depends on client sign-off after testing. Certainty: certain limit. Actor: client.

### 02-support-reply.md

Genre: support reply. Draft words: 224. sha256: e90898e06126e3acb85dbb5f45a44ba8e4394e3ce3f1d4d3785180c2db31cc19

- The customer ordered a kettle on 22 February 2027 and the parcel was marked delivered on 26 February 2027. Certainty: certain. Actor: courier.
- The customer says the parcel was not received; support has not yet confirmed whether it was left with a neighbour. Certainty: uncertain. Actor: customer and support team.
- Support has asked the courier for the delivery photo and expects it within two working days, but the courier controls that timing. Certainty: conditional. Actor: support team and courier.
- If the photo does not show the customer address, support will refund the 6,200 naira delivery fee and either resend the kettle or refund its 31,000 naira price, at the customer choice. Certainty: conditional. Actor: support team and customer.
- No refund has been approved yet. Certainty: certain limit. Actor: support team.
- The writer apologises for the wait and the worry, not for losing the parcel. Certainty: certain. Actor: writer.
- The customer should reply to this email thread rather than opening a new ticket, so the photos stay with the case. Certainty: requested. Actor: customer.

### 03-sales-email.md

Genre: sales and marketing email. Draft words: 211. sha256: 7fe2aa4135ef12fb1efe04b533779f4961ebaa03f8cc1b52f604c5614c163839

- The writer offers a 25 minute call on Wednesday or Friday afternoon next week. Certainty: committed offer. Actor: writer.
- The tool sends appointment reminders by text message and lets front desk staff confirm or reschedule from one screen. Certainty: certain. Actor: product.
- One dental clinic reported that missed appointments fell from about 14 a week to about 9 a week in its first two months. Certainty: reported by one clinic, not guaranteed. Actor: one dental clinic.
- The writer does not claim the prospect clinic will see the same fall. Certainty: certain limit. Actor: writer.
- Pricing is 60,000 naira per month for one branch, and each extra branch adds 35,000 naira per month. Certainty: certain. Actor: prospect clinic.
- The prospect has three branches, so the price for all three would be 130,000 naira per month. Certainty: certain. Actor: prospect clinic.
- There is no setup fee in March 2027, but the writer does not promise that waiver after March 2027. Certainty: time limited. Actor: writer company.
- The writer found the prospect through the clinic public website, not through a patient referral. Certainty: certain. Actor: writer.

### 04-hr-letter.md

Genre: HR letter. Draft words: 227. sha256: 949164dc0ab43ff1d79b69dbb51e6ec8e46e77dc3987254ac8f57c90ecf2a9de

- The employee started on 3 November 2026 and the original probation end date was 2 February 2027. Certainty: certain. Actor: employee.
- Probation is extended by eight weeks to 30 March 2027. Certainty: certain. Actor: manager and HR.
- The reason is that two of the four required stock counts were submitted late, on 9 December 2026 and 14 January 2027. Certainty: certain. Actor: employee.
- The employee must submit each weekly stock count by 15:00 WAT on Fridays during the extension. Certainty: required. Actor: employee.
- The line manager, not HR, will review each count and give feedback by the following Tuesday. Certainty: committed. Actor: line manager.
- Completing the extension does not guarantee confirmation in the role. Certainty: certain limit. Actor: company.
- If the standard is still not met, the company may end the contract under the probation clause, but no decision has been made. Certainty: conditional and undecided. Actor: company.
- Pay and working hours do not change during the extension. Certainty: certain. Actor: company.
- The employee may reply in writing within five working days if any date in the letter is wrong. Certainty: permitted. Actor: employee.

### 05-legal-letter.md

Genre: legal letter. Draft words: 217. sha256: 8e14799cc7392058a7a4a6d3b1e6fae5ae61efb0a23f29874b82c30c1f0caa21

- The supply arrangement began on 1 June 2026 and either side may end it with 60 days written notice. Certainty: certain. Actor: both parties.
- This letter is that notice, so the arrangement ends on 14 May 2027. Certainty: certain. Actor: writer company.
- Orders placed on or before 14 May 2027 will still be delivered and paid for on the usual terms. Certainty: committed. Actor: both parties.
- The writer does not allege a breach of the arrangement. Certainty: certain limit. Actor: writer.
- Three invoices totalling 1,240,000 naira remain unpaid and are due on 28 March 2027. Certainty: certain. Actor: writer company.
- Queries about those invoices should go to the accounts lead, not to the writer. Certainty: required route. Actor: supplier and accounts lead.
- The writer may discuss a new arrangement later, but makes no promise to do so. Certainty: possible, not promised. Actor: writer.
- The writer is not a lawyer and this letter is not legal advice. Certainty: certain limit. Actor: writer.

### 06-release-note.md

Genre: release note. Draft words: 212. sha256: 1fdc9276dc649bb4323ad2fe21728a539562d4f78a099ec4479e566007262e51

- Version 5.1.0 was released on 19 March 2027. Certainty: certain. Actor: product team.
- The release adds scheduled reports that can run daily, weekly, or monthly. Certainty: certain. Actor: product.
- Each workspace can have at most 20 active scheduled reports; a 21st must wait until one is paused or deleted by a workspace admin. Certainty: certain limit. Actor: workspace admin.
- A bug that duplicated reminder emails for some users is fixed. Certainty: certain. Actor: product team.
- A separate bug where charts sometimes load with last week dates is not fixed in this release. Certainty: certain limit. Actor: product team.
- Workspace admins must turn on scheduled reports in settings before anyone in the workspace can use them; other users need take no action to receive the fix. Certainty: required for admins only. Actor: workspace admins.
- Scheduled reports are available on paid plans only, not on the free plan. Certainty: certain limit. Actor: product team.
- No date is given for the chart bug fix. Certainty: uncertain. Actor: product team.

### 07-landing-page.md

Genre: landing page. Draft words: 206. sha256: 37ca1d37ec5838513432aa281530fbfa9244bfc0e3efca9e73b2058d22719ae7

- The service gives timed practice questions in mathematics and English for students in the final two years of secondary school. Certainty: certain. Actor: product.
- It does not offer live lessons and does not mark essays. Certainty: certain limit. Actor: product.
- Parents get a weekly progress summary by email; students do not get a separate parent style report. Certainty: certain. Actor: product and parents.
- The price is 4,500 naira per month per student, and a second child on the same account costs 3,000 naira per month. Certainty: certain. Actor: parent.
- There is a 7 day free trial and no card is required to start it. Certainty: certain. Actor: parent.
- Past users reported higher confidence, but the service does not promise higher exam grades. Certainty: reported feeling, not a promised result. Actor: past users.
- Questions can be downloaded for offline practice, but results only sync when the device reconnects. Certainty: certain with condition. Actor: student.
- Support replies within two working days, not on the same day as a rule. Certainty: committed. Actor: support team.

### 08-social-post.md

Genre: social post. Draft words: 199. sha256: 832f3238c5f7ffaa42718d885f35303a6d5d9d25ce2d16de41facdf044923b7b

- The blood drive is on Saturday 5 June 2027 from 09:00 to 14:00 at the community hall on Adeola Street. Certainty: certain. Actor: organisers.
- Donors must be aged 18 to 65 and weigh at least 50 kilograms. Certainty: required condition. Actor: donors.
- Nurses at the hall, not the organisers, decide on the day whether each person can donate. Certainty: certain. Actor: nurses.
- The first 60 donors get a free blood group card; later donors do not. Certainty: limited commitment. Actor: organisers.
- No payment and no transport are provided. Certainty: certain limit. Actor: organisers.
- Donors should eat breakfast and bring a photo identity card. Certainty: requested. Actor: donors.
- If the hall loses power that morning, the drive moves to Saturday 12 June 2027 and the page will post by 07:30. Certainty: conditional. Actor: organisers.

### 09-internal-memo.md

Genre: internal memo. Draft words: 198. sha256: 095b0973739932ceaa4f6040940b1dcc79f3856166f234263a06a683c5eb49b1

- From 3 May to 18 June 2027, staff work in the office on Tuesdays and Thursdays and from home on other weekdays. Certainty: certain for a fixed period. Actor: staff.
- Customer support staff are an exception and keep their current rota during that period. Certainty: required exception. Actor: customer support staff.
- Non-essential work travel needs the operations director approval until 18 June 2027. Certainty: required until date. Actor: staff and operations director.
- Travel already booked before this memo does not need fresh approval. Certainty: certain exception. Actor: staff.
- Hiring for the two approved analyst roles continues; there is no hiring freeze. Certainty: certain limit. Actor: company.
- The pattern is a trial and may not continue after 18 June 2027; a decision will be shared by 11 June 2027. Certainty: conditional and undecided. Actor: company.
- Pay, contracts, and office lease arrangements do not change under this memo. Certainty: certain. Actor: company.

### 10-cover-note.md

Genre: job application cover note. Draft words: 181. sha256: d91624f59336a46b81951fe4c7a7b7f847bd58245a7966c5c77f358f687dbcc7

- The writer has three years of experience in retail reporting. Certainty: certain. Actor: writer.
- The writer built a weekly sales dashboard used by 12 store managers. Certainty: certain. Actor: writer and store managers.
- The writer worked under a senior analyst, who checked the dashboard figures before launch. Certainty: certain limit. Actor: writer and senior analyst.
- The writer uses spreadsheets and a dashboard tool daily, and has written basic SQL queries, but has not built data pipelines. Certainty: certain with limit. Actor: writer.
- The writer is applying because the role is in health services, where the writer wants to work long term, not because of a higher salary claim. Certainty: certain. Actor: writer.
- The writer can start one month after an offer, and cannot start sooner because of a notice period. Certainty: conditional limit. Actor: writer.
- The writer has not managed a team. Certainty: certain limit. Actor: writer.

### 11-technical-doc.md

Genre: technical doc paragraph. Draft words: 191. sha256: 6da8fb5ee2b19f9356d793468828552633712b50a9d92c172695c2ed3566bd6a

- Each API key may make 600 requests per minute. Certainty: certain. Actor: developer using the key.
- Requests above that limit return a 429 response and are not queued. Certainty: certain limit. Actor: system.
- The response includes a retry delay in seconds, and clients should wait at least that long before retrying. Certainty: required. Actor: client software.
- Retrying sooner does not raise the limit and may extend the block by up to five minutes. Certainty: conditional. Actor: system.
- Only the account owner, not any developer on the account, can request a higher limit from support. Certainty: required route. Actor: account owner and support.
- Support may raise the limit after review, but a higher limit is not guaranteed. Certainty: conditional and undecided. Actor: support.
- The 600 per minute limit applies per key, not per account, so two keys on one account have separate limits. Certainty: certain. Actor: system.

### 12-apology.md

Genre: apology. Draft words: 193. sha256: c1ae4155dc99c45a0c54e5b9fcdc64e600a28422d1e5914d5ebd25420c7ec526

- The photography workshop planned for Saturday 22 May 2027 is cancelled. Certainty: certain. Actor: organiser.
- The venue double booked the hall; the writer does not blame the workshop tutor. Certainty: certain. Actor: venue and tutor.
- All 18 people who paid the 15,000 naira fee will be refunded in full. Certainty: committed. Actor: organiser.
- Refunds will be sent by Friday 28 May 2027 and may take up to five working days after that to reach banks. Certainty: committed with bank timing. Actor: organiser and banks.
- The writer apologises for cancelling at short notice and for the disappointment, not for the venue error itself. Certainty: certain. Actor: writer.
- A new date is being explored for July 2027 but is not confirmed, and paid participants are not automatically booked onto it. Certainty: uncertain and conditional. Actor: organiser and participants.
- Participants who booked travel cannot be reimbursed for travel costs. Certainty: certain limit. Actor: organiser.

### 13-announcement.md

Genre: announcement. Draft words: 180. sha256: 311e2373518fa1b61e026a3c6ee84c915d7505441898c26bf6e819edc7ab03fd

- From Tuesday 1 June 2027, the Ikeja branch library opens from 08:00 to 20:00 on weekdays. Certainty: certain. Actor: library.
- Saturday hours stay 09:00 to 17:00 and the branch stays closed on Sundays. Certainty: certain limit. Actor: library.
- The change follows a survey of 412 members, most of whom asked for earlier weekday opening. Certainty: certain. Actor: members.
- Study rooms can now be booked for up to three hours at a time, instead of two hours. Certainty: certain. Actor: members.
- Only members with a current library card can book a study room; guests cannot book. Certainty: required condition. Actor: members and guests.
- The branch was not at risk of closing and no staff jobs are being cut under this change. Certainty: certain limit. Actor: library.
- Evening opening after 20:00 may be tried in September 2027 if weekday use rises, but that is not decided. Certainty: conditional and undecided. Actor: library.
