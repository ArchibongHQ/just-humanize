# Run 6 held-out corpus manifest

Frozen: 18 December 2026 WAT. Fresh test data written for this test, with new scenarios, names, numbers, and dates.
Each file follows the format in evidence/METHOD.md: frontmatter with genre, writer intent, and a fact list carrying certainty and actor, then the AI-sounding draft.
Word count below is the draft only, after the frontmatter. The sha256 covers the whole file as frozen. If any file changes, its hash will no longer match and the run should be treated as void for that item.
No rewrite arm was run to produce this corpus. Comparator naming only: comparator-a, comparator-b, one-line, just-humanize.

| File | Genre | Draft words | sha256 |
| --- | --- | ---: | --- |
| 01-work-email-commitments.md | work email with commitments | 237 | 62afc49f45269c7cc3a952ec5086d2609ff3d30fd9990dd6189949388f91e8ae |
| 02-support-reply.md | support reply | 230 | 5eb2f05af96bafdf581d60f875845b18f5fa7396d4bdfd9c5c6c3ff3c967cd54 |
| 03-sales-email.md | sales and marketing email | 221 | a539b0f7deb3da19a2ef9b52c9ade2d3a2be886ffd32f0e9f4bea15195962429 |
| 04-hr-letter.md | HR letter | 219 | 21088d0671b4fb74e646af9b287bdac1fc554f4f6c8242dbad25d015119b6c7e |
| 05-legal-letter.md | legal letter | 235 | 4e98e856d486056a49424c5063996e9c529241404ceb9b0d5f1ff9624224953e |
| 06-release-note.md | release note | 224 | 73460ed9371b2a9c67f379f4582e4777502b97392c263c087110c3169172c174 |
| 07-landing-page.md | landing page | 210 | 1eaf5a138b6e436a38fce86200ea7c3a5f650662fa0be62b25ee0c61ce944de9 |
| 08-social-post.md | social post | 212 | 11da0ba8303205e6be8a5f2a488d23c29840f5a4ae150318304a04af03f59036 |
| 09-internal-memo.md | internal memo | 199 | f4d92eb178503eec4cc1a00414a809ab615488ba4ca4d2b9b24838a6131e904a |
| 10-cover-note.md | job application cover note | 195 | 0d127bb294ce0edc9959cd41d8fe56bea474daa9d7e5a703c3383f11faee6936 |
| 11-technical-doc.md | technical doc paragraph | 191 | 896dd115bf53eec6345549a5b10b04508bb5baddc4a70e81203081d93a5fc901 |
| 12-apology.md | apology | 204 | 9f2696fe6e7e14f0720727a7361aef23b13307270a86af8a059fa5b44ed20774 |
| 13-announcement.md | announcement | 191 | b21d01992689db3ccf16f320addad1ffeed40a94b5411632f59936dc0d322d8c |

## Fact lists a rewrite must preserve

### 01-work-email-commitments.md

Genre: work email with commitments. Draft words: 237. sha256: 62afc49f45269c7cc3a952ec5086d2609ff3d30fd9990dd6189949388f91e8ae

- The installation plan for the cold store sensors was due on Wednesday 8 September 2027. Certainty: certain. Actor: writer team.
- The writer will send the revised wiring diagram by 15:00 WAT on Monday 13 September 2027. Certainty: committed. Actor: writer.
- The imported sensor units are held pending an inspection, and the customs officer, not the writer, decides when they are released. Certainty: certain. Actor: customs officer.
- The writer chased the clearing agent on Friday 3 September 2027 but cannot promise a release date. Certainty: conditional. Actor: writer and clearing agent.
- The project budget of 11.4 million naira has not changed. Certainty: certain. Actor: not applicable.
- The writer apologises for the late warning, not for the inspection itself. Certainty: certain. Actor: writer.
- If the client approves a temporary manual temperature log by 11:00 WAT on Thursday 9 September 2027, the writer can train depot staff on it on Friday 10 September 2027. Certainty: conditional. Actor: writer and client.
- No installation date is committed in this email; installation depends on the units being released and on client access to the depot. Certainty: certain limit. Actor: customs officer and client.

### 02-support-reply.md

Genre: support reply. Draft words: 230. sha256: 5eb2f05af96bafdf581d60f875845b18f5fa7396d4bdfd9c5c6c3ff3c967cd54

- The customer renewed home fibre on 14 August 2027 for 48,500 naira and saw two debits of that amount on 16 August 2027. Certainty: certain. Actor: customer.
- Support has not yet confirmed whether the second debit settled or is only a pending hold. Certainty: uncertain. Actor: support team.
- The customer bank, not support, decides when a pending hold is released. Certainty: certain. Actor: customer bank.
- Support has asked the billing team to check both references and expects an answer within three working days, but cannot promise the bank timing. Certainty: conditional. Actor: support team and customer bank.
- If both debits settled, support will refund the second 48,500 naira to the original card. Certainty: conditional. Actor: support team.
- No refund has been approved yet. Certainty: certain limit. Actor: support team.
- The writer apologises for the confusion and the wait, not for charging the customer twice. Certainty: certain. Actor: writer.
- The customer should reply on this thread with a bank screenshot showing both references, with the full card number hidden. Certainty: requested. Actor: customer.

### 03-sales-email.md

Genre: sales and marketing email. Draft words: 221. sha256: a539b0f7deb3da19a2ef9b52c9ade2d3a2be886ffd32f0e9f4bea15195962429

- The writer offers a 20 minute call on Tuesday or Thursday morning next week. Certainty: committed offer. Actor: writer.
- The tool sends school fee reminders, records part payments, and issues receipts from one screen. Certainty: certain. Actor: product.
- One school in Ibadan reported that late fee payments fell from about 31 percent to about 22 percent in one term. Certainty: reported by one school, not guaranteed. Actor: one school in Ibadan.
- The writer does not claim the prospect school will see the same fall. Certainty: certain limit. Actor: writer.
- Pricing is 95,000 naira per term for one campus, and each extra campus adds 55,000 naira per term. Certainty: certain. Actor: prospect school.
- The prospect has two campuses, so the price for both would be 150,000 naira per term. Certainty: certain. Actor: prospect school.
- Setup is free in October 2027, but the writer does not promise that waiver after October 2027. Certainty: time limited. Actor: writer company.
- The writer found the prospect through a school association directory, not through a parent referral. Certainty: certain. Actor: writer.

### 04-hr-letter.md

Genre: HR letter. Draft words: 219. sha256: 21088d0671b4fb74e646af9b287bdac1fc554f4f6c8242dbad25d015119b6c7e

- The employee asked for a 09:30 start from Monday to Thursday, and the trial runs from 4 October 2027 to 10 December 2027. Certainty: certain for a fixed period. Actor: employee and company.
- The employee must still attend the 08:00 WAT client call on the first Monday of each month during the trial. Certainty: required exception. Actor: employee.
- Total weekly hours stay at 37.5 and pay does not change during the trial. Certainty: certain. Actor: company.
- The line manager, not HR, will review attendance and service levels every second Friday and share feedback the following Monday. Certainty: committed. Actor: line manager.
- Completing the trial does not guarantee a permanent 09:30 start. Certainty: certain limit. Actor: company.
- If service levels drop, the company may end the trial early, but no such decision has been made. Certainty: conditional and undecided. Actor: company.
- The employee may reply in writing within four working days if any date in the letter is wrong. Certainty: permitted. Actor: employee.

### 05-legal-letter.md

Genre: legal letter. Draft words: 235. sha256: 4e98e856d486056a49424c5063996e9c529241404ceb9b0d5f1ff9624224953e

- The software licence began on 1 February 2027 and either side may end it with 45 days written notice. Certainty: certain. Actor: both parties.
- This letter is that notice, so the licence ends on 21 November 2027. Certainty: certain. Actor: writer company.
- Access continues until 21 November 2027, and the writer company should export its records before that date. Certainty: certain with condition. Actor: writer company.
- The writer does not allege that the supplier misused the licence or breached the agreement. Certainty: certain limit. Actor: writer.
- The renewal quote of 2,900,000 naira for 14 seats was due on 5 November 2027 and will not be paid under this licence. Certainty: certain. Actor: writer company.
- Queries about that quote should go to the licensing desk, not to the writer. Certainty: required route. Actor: supplier and licensing desk.
- The writer may discuss a smaller seat count later, but makes no promise to do so. Certainty: possible, not promised. Actor: writer.
- The writer is not a lawyer and this letter is not legal advice. Certainty: certain limit. Actor: writer.

### 06-release-note.md

Genre: release note. Draft words: 224. sha256: 73460ed9371b2a9c67f379f4582e4777502b97392c263c087110c3169172c174

- Version 3.8.2 was released on 24 September 2027. Certainty: certain. Actor: product team.
- The release adds offline receipt capture for expense claims. Certainty: certain. Actor: product.
- Each device can queue at most 40 receipts offline; a 41st receipt is blocked until the user syncs or deletes a queued receipt. Certainty: certain limit. Actor: user.
- A bug that rounded some currency amounts the wrong way is fixed. Certainty: certain. Actor: product team.
- A separate bug where PDF exports sometimes come out blank on some Android phones is not fixed in this release. Certainty: certain limit. Actor: product team.
- Team admins must turn on offline capture in settings before anyone on the team can use it; other users need take no action to receive the rounding fix. Certainty: required for admins only. Actor: team admins.
- Offline capture is available on the Growth plan and above, not on the Starter plan. Certainty: certain limit. Actor: product team.
- No date is given for the PDF export fix. Certainty: uncertain. Actor: product team.

### 07-landing-page.md

Genre: landing page. Draft words: 210. sha256: 1eaf5a138b6e436a38fce86200ea7c3a5f650662fa0be62b25ee0c61ce944de9

- The service records daily sales and expenses for small shops and sends the owner a weekly cash summary. Certainty: certain. Actor: product.
- It does not file tax returns and does not audit stock. Certainty: certain limit. Actor: product.
- The weekly summary goes to the shop owner; shop staff do not receive a separate owner style summary. Certainty: certain. Actor: product and shop owner.
- The price is 18,500 naira per month for one shop, and a second shop on the same account costs 12,000 naira per month. Certainty: certain. Actor: shop owner.
- There is a 14 day free trial and no card is required to start it. Certainty: certain. Actor: shop owner.
- Past users reported clearer records, but the service does not promise higher profit. Certainty: reported feeling, not a promised result. Actor: past users.
- Entries can be made offline, but they only sync when the phone reconnects. Certainty: certain with condition. Actor: shop staff.
- Support replies within one working day, not instantly as a rule. Certainty: committed. Actor: support team.

### 08-social-post.md

Genre: social post. Draft words: 212. sha256: 11da0ba8303205e6be8a5f2a488d23c29840f5a4ae150318304a04af03f59036

- The beach clean up is on Saturday 2 October 2027 from 07:30 to 10:30 at the public beach gate on Coastal Road. Certainty: certain. Actor: organisers.
- Volunteers must be aged 16 or over, and anyone under 18 must come with an adult. Certainty: required condition. Actor: volunteers.
- Park wardens, not the organisers, decide on the morning whether the tide makes the clean up unsafe. Certainty: certain. Actor: park wardens.
- The first 45 volunteers get gloves and bags; later volunteers must bring their own gloves. Certainty: limited commitment. Actor: organisers.
- No payment and no transport are provided. Certainty: certain limit. Actor: organisers.
- Volunteers should bring water and a hat. Certainty: requested. Actor: volunteers.
- If heavy rain falls that morning, the clean up moves to Saturday 9 October 2027 and the page will post by 06:00. Certainty: conditional. Actor: organisers.

### 09-internal-memo.md

Genre: internal memo. Draft words: 199. sha256: f4d92eb178503eec4cc1a00414a809ab615488ba4ca4d2b9b24838a6131e904a

- From 11 October to 19 November 2027, internal meetings are not booked on Wednesdays, except for client emergencies. Certainty: certain for a fixed period. Actor: staff.
- Field engineers are an exception and keep their Wednesday safety briefings during that period. Certainty: required exception. Actor: field engineers.
- Expense claims above 250,000 naira need finance director approval until 19 November 2027. Certainty: required until date. Actor: staff and finance director.
- Claims already submitted before this memo do not need fresh approval. Certainty: certain exception. Actor: staff.
- Hiring for the three approved warehouse roles continues; there is no hiring freeze. Certainty: certain limit. Actor: company.
- The meeting free Wednesday is a trial and may not continue after 19 November 2027; a decision will be shared by 12 November 2027. Certainty: conditional and undecided. Actor: company.
- Pay, contracts, and office lease arrangements do not change under this memo. Certainty: certain. Actor: company.

### 10-cover-note.md

Genre: job application cover note. Draft words: 195. sha256: 0d127bb294ce0edc9959cd41d8fe56bea474daa9d7e5a703c3383f11faee6936

- The writer has four years of experience in dispatch for a food distributor. Certainty: certain. Actor: writer.
- The writer planned daily routes for nine drivers. Certainty: certain. Actor: writer and drivers.
- The writer worked under a dispatch supervisor, who approved overtime and route changes. Certainty: certain limit. Actor: writer and dispatch supervisor.
- The writer uses spreadsheets and a tracking tool daily, and has basic route planning software skills, but does not hold a forklift licence. Certainty: certain with limit. Actor: writer.
- The writer trained two new dispatchers but has not managed a team. Certainty: certain limit. Actor: writer.
- The writer is applying because the role is in manufacturing, where the writer wants to work long term. Certainty: certain. Actor: writer.
- The writer can start three weeks after an offer, and cannot start sooner because of a notice period. Certainty: conditional limit. Actor: writer.

### 11-technical-doc.md

Genre: technical doc paragraph. Draft words: 191. sha256: 896dd115bf53eec6345549a5b10b04508bb5baddc4a70e81203081d93a5fc901

- A webhook endpoint must return a 2xx response within 10 seconds. Certainty: required. Actor: developer endpoint.
- If it does not, the system retries after 1 minute, 5 minutes, and 30 minutes, and then stops. Certainty: certain limit. Actor: system.
- The same event may be delivered more than once, so clients should use the event identifier to ignore duplicates. Certainty: conditional. Actor: client software.
- Events are not guaranteed to arrive in order. Certainty: certain limit. Actor: system.
- A payload above 256 kilobytes is rejected and is not truncated. Certainty: certain limit. Actor: system.
- Only the workspace owner, not any developer on the account, can rotate the signing secret. Certainty: required route. Actor: workspace owner.
- Support may extend the 10 second timeout after review, but an extension is not guaranteed. Certainty: conditional and undecided. Actor: support.

### 12-apology.md

Genre: apology. Draft words: 204. sha256: 9f2696fe6e7e14f0720727a7361aef23b13307270a86af8a059fa5b44ed20774

- The wedding cake ordered for Saturday 20 November 2027 is cancelled by the bakery. Certainty: certain. Actor: bakery.
- An oven engineer found a fault that makes the main oven unsafe to use; the writer does not blame the engineer. Certainty: certain. Actor: oven engineer.
- The customer paid an 85,000 naira deposit on a 210,000 naira cake, and the deposit will be refunded in full. Certainty: committed. Actor: bakery and customer.
- The refund will be sent by Friday 12 November 2027 and may take up to three working days after that to reach the customer bank. Certainty: committed with bank timing. Actor: bakery and bank.
- The writer apologises for cancelling at short notice and for the distress, not for the oven fault itself. Certainty: certain. Actor: writer.
- A December slot may open if a second oven is installed, but that is not confirmed and the customer is not automatically booked into it. Certainty: uncertain and conditional. Actor: bakery and customer.
- The bakery cannot pay the extra cost of a replacement baker. Certainty: certain limit. Actor: bakery.

### 13-announcement.md

Genre: announcement. Draft words: 191. sha256: b21d01992689db3ccf16f320addad1ffeed40a94b5411632f59936dc0d322d8c

- From Monday 11 October 2027, weekday lane swimming at the community sports centre runs from 06:00 to 08:30. Certainty: certain. Actor: sports centre.
- Saturday opening stays 08:00 to 18:00 and the centre stays closed on Sundays. Certainty: certain limit. Actor: sports centre.
- The change follows a survey of 267 users, most of whom asked for earlier weekday lane swimming. Certainty: certain. Actor: users.
- Lanes can now be booked for up to 45 minutes at a time, instead of 30 minutes. Certainty: certain. Actor: members.
- Only members with a current membership card can book a lane; guests cannot book lanes but can still pay for general swimming. Certainty: required condition. Actor: members and guests.
- The centre was not at risk of closing and no staff jobs are being cut under this change. Certainty: certain limit. Actor: sports centre.
- Sunday opening may be tried in January 2028 if weekday use rises, but that is not decided. Certainty: conditional and undecided. Actor: sports centre.
