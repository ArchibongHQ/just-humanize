# Run 7 held-out corpus manifest

Frozen: 18 December 2026 WAT. Fresh test data written for this test, with new scenarios, names, numbers, and dates.
Each file follows the format in evidence/METHOD.md: frontmatter with genre, writer intent, and a fact list carrying certainty and actor, then the AI-sounding draft.
Word count below is the draft only, after the frontmatter. The sha256 covers the whole file as frozen. If any file changes, its hash will no longer match and the run should be treated as void for that item.
No rewrite arm was run to produce this corpus. Comparator naming only: comparator-a, comparator-b, one-line, just-humanize.

| File | Genre | Draft words | sha256 |
| --- | --- | ---: | --- |
| 01-work-email-commitments.md | work email with commitments | 241 | aa5cc0aeedb96b3a6539f7914891c8af67ee070417ed218ac5396e22f220d16f |
| 02-support-reply.md | support reply | 225 | f28a881fe60e2e6d017e7b17320265947230472605d6f05ec557d314123d24f6 |
| 03-sales-email.md | sales and marketing email | 222 | 85ffa01f3fdc8cca7f335a67d8cc02235b53cf3de0a6dd397c558d1402cabe43 |
| 04-hr-letter.md | HR letter | 215 | 8535858022682825f6f360d1d2232d95e4ab73dfc59ae2b80a3c3e217578b9ad |
| 05-legal-letter.md | legal letter | 208 | b9a8c0151ad3652c2cd9aa9512996417f0780c0e30337f7b0c459eabd3d6ad6d |
| 06-release-note.md | release note | 233 | 3a868f3674a9b6cf08ed4c5847e5c2e98227f246c764c2ad24acf0da78095cd0 |
| 07-landing-page.md | landing page | 211 | 2f4f9d58cd55f671d295c097646e94ffb7a8a420f994d84452ccea3c61406c67 |
| 08-social-post.md | social post | 201 | 06fc733e1acae19d92aecd44f0476d477ef512a49416f1a344450a640c430c7c |
| 09-internal-memo.md | internal memo | 205 | a322fd2cfd55f2fc84c5c0260d02acd3e4bd9ddf89e48397a19fa0caa4ac500b |
| 10-cover-note.md | job application cover note | 199 | ff96df526f01f26d8bb7e4acd3c86386a0947377ce3f64bc85a00808e628ac61 |
| 11-technical-doc.md | technical doc paragraph | 190 | adba07a8b8717359f69feb7a77bbb1f4b04714c195e49921749eaf0f73acb447 |
| 12-apology.md | apology | 204 | fa72d6efdd03edfc905c1db153b22cfc9250da142c3d3d088be5be808fc9bdb6 |
| 13-announcement.md | announcement | 187 | 61a54ef48ce7fa117227fa1d2478a16284ef9ea680d6874150733930775136b0 |

## Fact lists a rewrite must preserve

### 01-work-email-commitments.md

Genre: work email with commitments. Draft words: 241. sha256: aa5cc0aeedb96b3a6539f7914891c8af67ee070417ed218ac5396e22f220d16f

- The fitting plan for the hotel laundry machines was due on Wednesday 12 January 2028. Certainty: certain. Actor: writer team.
- The writer will send the revised drainage drawing by 16:30 WAT on Monday 17 January 2028. Certainty: committed. Actor: writer.
- The council building inspector, not the writer, decides when the drainage work may proceed. Certainty: certain. Actor: council building inspector.
- The writer chased the permit office on Friday 7 January 2028 but cannot promise an approval date. Certainty: conditional. Actor: writer and permit office.
- The project budget of 8.7 million naira has not changed. Certainty: certain. Actor: not applicable.
- The writer apologises for the late warning, not for the inspection requirement itself. Certainty: certain. Actor: writer.
- If the client approves a temporary laundry collection rota by 10:00 WAT on Thursday 13 January 2028, the writer can brief housekeeping leads on it on Friday 14 January 2028. Certainty: conditional. Actor: writer and client.
- No fitting date is committed in this email; fitting depends on inspector approval and on client access to the laundry room. Certainty: certain limit. Actor: council building inspector and client.

### 02-support-reply.md

Genre: support reply. Draft words: 225. sha256: f28a881fe60e2e6d017e7b17320265947230472605d6f05ec557d314123d24f6

- The customer ordered a replacement router on 22 January 2028 for 36,750 naira and the tracking has not moved since 25 January 2028. Certainty: certain. Actor: customer.
- Support has not yet confirmed whether the parcel is lost or delayed at the sorting depot. Certainty: uncertain. Actor: support team.
- The courier, not support, decides when a delayed parcel leaves the sorting depot. Certainty: certain. Actor: courier.
- Support has asked the courier to trace the parcel and expects an answer within two working days, but cannot promise the courier timing. Certainty: conditional. Actor: support team and courier.
- If the courier confirms the parcel is lost, support will offer a replacement or a refund of 36,750 naira to the original card. Certainty: conditional. Actor: support team.
- No replacement and no refund has been approved yet. Certainty: certain limit. Actor: support team.
- The writer apologises for the wait and the poor tracking updates, not for losing the parcel. Certainty: certain. Actor: writer.
- The customer should reply on this thread confirming the delivery address, without sending any card details. Certainty: requested. Actor: customer.

### 03-sales-email.md

Genre: sales and marketing email. Draft words: 222. sha256: 85ffa01f3fdc8cca7f335a67d8cc02235b53cf3de0a6dd397c558d1402cabe43

- The writer offers a 25 minute call on Wednesday or Friday afternoon next week. Certainty: committed offer. Actor: writer.
- The tool sends appointment reminders, records cancellations, and shows the day list from one screen. Certainty: certain. Actor: product.
- One clinic in Enugu reported that missed appointments fell from about 28 percent to about 19 percent in three months. Certainty: reported by one clinic, not guaranteed. Actor: one clinic in Enugu.
- The writer does not claim the prospect clinic will see the same fall. Certainty: certain limit. Actor: writer.
- Pricing is 72,000 naira per month for one branch, and each extra branch adds 41,000 naira per month. Certainty: certain. Actor: prospect clinic.
- The prospect has three branches, so the price for all three would be 154,000 naira per month. Certainty: certain. Actor: prospect clinic.
- Training is free in February 2028, but the writer does not promise that waiver after February 2028. Certainty: time limited. Actor: writer company.
- The writer found the prospect through a clinic association directory, not through a patient referral. Certainty: certain. Actor: writer.

### 04-hr-letter.md

Genre: HR letter. Draft words: 215. sha256: 8535858022682825f6f360d1d2232d95e4ab73dfc59ae2b80a3c3e217578b9ad

- The employee asked to work from home on Fridays, and the trial runs from 7 February 2028 to 28 April 2028. Certainty: certain for a fixed period. Actor: employee and company.
- The employee must still attend the office stock count on the last Friday of each month during the trial. Certainty: required exception. Actor: employee.
- Total weekly hours stay at 40 and pay does not change during the trial. Certainty: certain. Actor: company.
- The line manager, not HR, will review completed orders and response times every second Monday and share feedback the following Wednesday. Certainty: committed. Actor: line manager.
- Completing the trial does not guarantee permanent work from home Fridays. Certainty: certain limit. Actor: company.
- If completed orders fall, the company may end the trial early, but no such decision has been made. Certainty: conditional and undecided. Actor: company.
- The employee may reply in writing within five working days if any date in the letter is wrong. Certainty: permitted. Actor: employee.

### 05-legal-letter.md

Genre: legal letter. Draft words: 208. sha256: b9a8c0151ad3652c2cd9aa9512996417f0780c0e30337f7b0c459eabd3d6ad6d

- The cleaning contract began on 3 March 2027 and either side may end it with 30 days written notice. Certainty: certain. Actor: both parties.
- This letter is that notice, so the contract ends on 14 April 2028. Certainty: certain. Actor: writer company.
- Cleaning continues until 14 April 2028, and the supplier should collect its equipment before that date. Certainty: certain with condition. Actor: supplier.
- The writer does not allege that the supplier breached the contract or damaged property. Certainty: certain limit. Actor: writer.
- The March 2028 invoice of 1,150,000 naira will be paid in the usual cycle; the April 2028 quote will not be accepted under this contract. Certainty: certain. Actor: writer company.
- Queries about payment should go to the accounts desk, not to the writer. Certainty: required route. Actor: supplier and accounts desk.
- The writer may discuss a smaller cleaning scope later, but makes no promise to do so. Certainty: possible, not promised. Actor: writer.
- The writer is not a lawyer and this letter is not legal advice. Certainty: certain limit. Actor: writer.

### 06-release-note.md

Genre: release note. Draft words: 233. sha256: 3a868f3674a9b6cf08ed4c5847e5c2e98227f246c764c2ad24acf0da78095cd0

- Version 5.1.0 was released on 9 March 2028. Certainty: certain. Actor: product team.
- The release adds bulk invoice export for finance teams. Certainty: certain. Actor: product.
- Each export can include at most 500 invoices; a larger export is split and the rest must be requested separately. Certainty: certain limit. Actor: user.
- A bug that showed some due dates one day early in certain time zones is fixed. Certainty: certain. Actor: product team.
- A separate bug where the iOS app sometimes closes when a large attachment is opened is not fixed in this release. Certainty: certain limit. Actor: product team.
- Workspace admins must turn on bulk export in settings before anyone on the team can use it; other users need take no action to receive the due date fix. Certainty: required for admins only. Actor: workspace admins.
- Bulk export is available on the Team plan and above, not on the Solo plan. Certainty: certain limit. Actor: product team.
- No date is given for the iOS attachment fix. Certainty: uncertain. Actor: product team.

### 07-landing-page.md

Genre: landing page. Draft words: 211. sha256: 2f4f9d58cd55f671d295c097646e94ffb7a8a420f994d84452ccea3c61406c67

- The service records salon bookings and sends the owner a daily appointment summary. Certainty: certain. Actor: product.
- It does not take customer payments and does not run adverts for the salon. Certainty: certain limit. Actor: product.
- The daily summary goes to the salon owner; stylists do not receive a separate owner style summary. Certainty: certain. Actor: product and salon owner.
- The price is 14,000 naira per month for one salon, and a second salon on the same account costs 9,500 naira per month. Certainty: certain. Actor: salon owner.
- There is a 21 day free trial and no card is required to start it. Certainty: certain. Actor: salon owner.
- Past users reported fewer double bookings, but the service does not promise more customers. Certainty: reported feeling, not a promised result. Actor: past users.
- Bookings can be made offline, but they only sync when the phone reconnects. Certainty: certain with condition. Actor: salon staff.
- Support replies within one working day, not instantly as a rule. Certainty: committed. Actor: support team.

### 08-social-post.md

Genre: social post. Draft words: 201. sha256: 06fc733e1acae19d92aecd44f0476d477ef512a49416f1a344450a640c430c7c

- The riverbank planting is on Saturday 4 March 2028 from 08:00 to 11:00 at the footbridge entrance on Mill Road. Certainty: certain. Actor: organisers.
- Volunteers must be aged 15 or over, and anyone under 18 must come with an adult. Certainty: required condition. Actor: volunteers.
- River wardens, not the organisers, decide on the morning whether high water makes planting unsafe. Certainty: certain. Actor: river wardens.
- The first 60 volunteers get gloves and a spade; later volunteers must bring their own gloves. Certainty: limited commitment. Actor: organisers.
- No payment and no transport are provided. Certainty: certain limit. Actor: organisers.
- Volunteers should bring water and boots. Certainty: requested. Actor: volunteers.
- If heavy rain falls that morning, planting moves to Saturday 11 March 2028 and the page will post by 06:30. Certainty: conditional. Actor: organisers.

### 09-internal-memo.md

Genre: internal memo. Draft words: 205. sha256: a322fd2cfd55f2fc84c5c0260d02acd3e4bd9ddf89e48397a19fa0caa4ac500b

- From 3 April to 12 May 2028, internal calls are not booked between 09:00 and 11:00 on weekdays, except for client emergencies. Certainty: certain for a fixed period. Actor: staff.
- The support team is an exception and keeps its morning phone rota during that period. Certainty: required exception. Actor: support team.
- Purchase orders above 400,000 naira need finance director approval until 12 May 2028. Certainty: required until date. Actor: staff and finance director.
- Purchase orders already submitted before this memo do not need fresh approval. Certainty: certain exception. Actor: staff.
- Hiring for the two approved support roles continues; there is no hiring freeze. Certainty: certain limit. Actor: company.
- Quiet mornings are a trial and may not continue after 12 May 2028; a decision will be shared by 5 May 2028. Certainty: conditional and undecided. Actor: company.
- Pay, contracts, and office lease arrangements do not change under this memo. Certainty: certain. Actor: company.

### 10-cover-note.md

Genre: job application cover note. Draft words: 199. sha256: ff96df526f01f26d8bb7e4acd3c86386a0947377ce3f64bc85a00808e628ac61

- The writer has five years of experience handling retail returns for a clothing chain. Certainty: certain. Actor: writer.
- The writer answered about 40 customer messages a day. Certainty: certain. Actor: writer.
- The writer worked under a team lead, who approved refunds above 20,000 naira. Certainty: certain limit. Actor: writer and team lead.
- The writer uses a customer records system and spreadsheets daily, and has basic appointment diary skills, but does not hold a medical records certificate. Certainty: certain with limit. Actor: writer.
- The writer trained three new starters but has not managed a team. Certainty: certain limit. Actor: writer.
- The writer is applying because the role is in healthcare admin, where the writer wants to work long term. Certainty: certain. Actor: writer.
- The writer can start four weeks after an offer, and cannot start sooner because of a notice period. Certainty: conditional limit. Actor: writer.

### 11-technical-doc.md

Genre: technical doc paragraph. Draft words: 190. sha256: adba07a8b8717359f69feb7a77bbb1f4b04714c195e49921749eaf0f73acb447

- A bulk import file can contain at most 500 rows. Certainty: required limit. Actor: developer.
- Rows that pass validation are imported even if other rows in the same file fail. Certainty: certain. Actor: system.
- The same file may be submitted twice, so clients should use the import identifier to ignore a duplicate submission. Certainty: conditional. Actor: client software.
- Imported rows are not guaranteed to be processed in file order. Certainty: certain limit. Actor: system.
- A file above 10 megabytes is rejected and is not compressed by the system. Certainty: certain limit. Actor: system.
- Only a workspace admin, not any developer on the account, can delete a completed import. Certainty: required route. Actor: workspace admin.
- Support may raise the 500 row limit after review, but a rise is not guaranteed. Certainty: conditional and undecided. Actor: support.

### 12-apology.md

Genre: apology. Draft words: 204. sha256: fa72d6efdd03edfc905c1db153b22cfc9250da142c3d3d088be5be808fc9bdb6

- The family portrait session booked for Saturday 18 March 2028 is cancelled by the studio. Certainty: certain. Actor: studio.
- The venue manager closed the hall after a ceiling leak; the writer does not blame the venue manager. Certainty: certain. Actor: venue manager.
- The customer paid a 60,000 naira deposit on a 150,000 naira session, and the deposit will be refunded in full. Certainty: committed. Actor: studio and customer.
- The refund will be sent by Friday 10 March 2028 and may take up to three working days after that to reach the customer bank. Certainty: committed with bank timing. Actor: studio and bank.
- The writer apologises for cancelling at short notice and for the disappointment, not for the ceiling leak itself. Certainty: certain. Actor: writer.
- An April slot may open if the hall reopens, but that is not confirmed and the customer is not automatically booked into it. Certainty: uncertain and conditional. Actor: studio and customer.
- The studio cannot pay the extra cost of a replacement photographer. Certainty: certain limit. Actor: studio.

### 13-announcement.md

Genre: announcement. Draft words: 187. sha256: 61a54ef48ce7fa117227fa1d2478a16284ef9ea680d6874150733930775136b0

- From Monday 8 May 2028, the branch library opens at 08:00 on weekdays instead of 09:00. Certainty: certain. Actor: library.
- Saturday opening stays 09:00 to 17:00 and the branch stays closed on Sundays. Certainty: certain limit. Actor: library.
- The change follows a survey of 412 users, most of whom asked for earlier weekday opening. Certainty: certain. Actor: users.
- Study rooms can now be booked for up to two hours at a time, instead of one hour. Certainty: certain. Actor: members.
- Only members with a current library card can book a study room; guests cannot book rooms but can still use the reading room. Certainty: required condition. Actor: members and guests.
- The branch was not at risk of closing and no staff jobs are being cut under this change. Certainty: certain limit. Actor: library.
- Evening opening may be tried in September 2028 if weekday use rises, but that is not decided. Certainty: conditional and undecided. Actor: library.
