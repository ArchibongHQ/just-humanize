# Run 8 held-out corpus manifest

Frozen: 18 December 2026 WAT. Fresh test data written for this test, with new scenarios, names, numbers, and dates.
Each file follows the format in evidence/METHOD.md: frontmatter with genre, writer intent, and a fact list carrying certainty and actor, then the AI-sounding draft.
Word count below is the draft only, after the frontmatter. The sha256 covers the whole file as frozen. If any file changes, its hash will no longer match and the run should be treated as void for that item.
No rewrite arm was run to produce this corpus. Comparator naming only: comparator-a, comparator-b, one-line, just-humanize.

| File | Genre | Draft words | sha256 |
| --- | --- | ---: | --- |
| 01-work-email-commitments.md | work email with commitments | 241 | bad3f9ed3e1f6466c22ad52b561b7fe26f0658e2f5d16ea501acc90df0c71757 |
| 02-support-reply.md | support reply | 225 | 367339abf357018b87f02c5612f3fbb3c55843a14f455e70b62255883bdef77b |
| 03-sales-email.md | sales and marketing email | 222 | fe3f70ca360682b82701d00ff243a68c915d550bea8ab90c92ab2d39d7947137 |
| 04-hr-letter.md | HR letter | 229 | bd8d07be75b5418c4dbd7e302bdc4f5c88b4c43f324f742d1ae42894bda61ff2 |
| 05-legal-letter.md | legal letter | 214 | 459ec445922c4bb4b3900beda21c5aca4aeb5b0be6195ca7b94dbbad33415a65 |
| 06-release-note.md | release note | 220 | faee8d9cbbda06c4135569ecf0ef2a9d4395d0c0414d3d442ec9329089942b02 |
| 07-landing-page.md | landing page | 193 | 97d951f342913a37cafd2f143ec30b9a24fde6807e40a799f5977fdc7f9b897b |
| 08-social-post.md | social post | 190 | 3b627f0055cc6a220e2dd375d458d077c92b0fda39a3030cd7ec3a851bc12233 |
| 09-internal-memo.md | internal memo | 217 | 25ee557062bff3b139b9b01e7578992200e187c578ad52ff5377828fd9f8a830 |
| 10-cover-note.md | job application cover note | 194 | a3c2a7d12b4d950dac56e7cea56d6c6b138527641066100cb7b1aae1e93b7bba |
| 11-technical-doc.md | technical doc paragraph | 193 | d7885d9d983a32525bce5c9803a68accf8952fcdce0d89b010a8238380db7842 |
| 12-apology.md | apology | 208 | 640ccb4017bbb68ad48c22c7a468fb31a1e9d19868bc0cf691f4b43abe640562 |
| 13-announcement.md | announcement | 187 | f9adb5f9cbd8343405c51e088adb21fd68ba73f78f55878223e179a60b675e20 |

## Fact lists a rewrite must preserve

### 01-work-email-commitments.md

Genre: work email with commitments. Draft words: 241. sha256: bad3f9ed3e1f6466c22ad52b561b7fe26f0658e2f5d16ea501acc90df0c71757

- The fitting plan for the science lab benches was due on Wednesday 4 October 2028. Certainty: certain. Actor: writer team.
- The writer will send the revised gas pipe route sketch by 15:30 WAT on Monday 9 October 2028. Certainty: committed. Actor: writer.
- The gas safety certifier, not the writer, decides when the bench fitting may proceed. Certainty: certain. Actor: gas safety certifier.
- The writer chased the certifier's office on Friday 29 September 2028 but cannot promise a decision date. Certainty: conditional. Actor: writer and certifier's office.
- The project budget of 14.2 million naira has not changed. Certainty: certain. Actor: not applicable.
- The writer apologises for the late warning, not for the safety check itself. Certainty: certain. Actor: writer.
- If the school approves using the old lab for theory lessons only by 09:00 WAT on Friday 6 October 2028, the writer can label the stored equipment on Monday 9 October 2028. Certainty: conditional. Actor: writer and school.
- No fitting date is committed in this email; fitting depends on certifier approval and on the school clearing the lab. Certainty: certain limit. Actor: gas safety certifier and school.

### 02-support-reply.md

Genre: support reply. Draft words: 225. sha256: 367339abf357018b87f02c5612f3fbb3c55843a14f455e70b62255883bdef77b

- The customer ordered two large water filter cartridges on 14 November 2028 for 18,400 naira and received two small cartridges on 17 November 2028. Certainty: certain. Actor: customer.
- Support has not yet confirmed whether the wrong size was packed or the order was recorded incorrectly. Certainty: uncertain. Actor: support team.
- The courier, not support, decides the pickup day for the return. Certainty: certain. Actor: courier.
- If the returned cartridges arrive unopened, support will refund 18,400 naira to the original payment method within five working days of inspection. Certainty: conditional. Actor: support team.
- Opened cartridges cannot be refunded for hygiene reasons, but support may offer store credit after inspection. Certainty: conditional and undecided. Actor: support team.
- The writer apologises for the inconvenience, not for a packing error that has not been established. Certainty: certain. Actor: writer.
- A replacement large pair can be sent only after the customer confirms they still want one; it is not sent automatically. Certainty: required condition. Actor: customer.
- Support cannot promise a pickup date in this reply. Certainty: certain limit. Actor: support team.

### 03-sales-email.md

Genre: sales and marketing email. Draft words: 222. sha256: fe3f70ca360682b82701d00ff243a68c915d550bea8ab90c92ab2d39d7947137

- The product tracks expiry dates and low stock for independent pharmacies. Certainty: certain. Actor: product.
- One pharmacy in Ibadan reported 31 percent fewer expired items in its first three months; that result is reported, not promised to the reader. Certainty: reported result. Actor: Ibadan pharmacy.
- The writer asks for a 20 minute call on Tuesday 16 January 2029 or Thursday 18 January 2029. Certainty: request. Actor: writer.
- Pricing starts at 24,000 naira a month after a 14 day trial. Certainty: certain. Actor: product team.
- The trial needs no card, but the pharmacy must upload its current stock list to use expiry alerts. Certainty: required condition. Actor: pharmacy.
- The product does not place orders with suppliers and does not set retail prices. Certainty: certain limit. Actor: product.
- The writer does not claim the reader's pharmacy has an expiry problem. Certainty: certain limit. Actor: writer.

### 04-hr-letter.md

Genre: HR letter. Draft words: 229. sha256: bd8d07be75b5418c4dbd7e302bdc4f5c88b4c43f324f742d1ae42894bda61ff2

- The employee returns from parental leave on Monday 5 February 2029. Certainty: certain. Actor: employee.
- For the first six weeks, the employee works Monday to Wednesday, 09:00 to 15:00 WAT. Certainty: agreed trial. Actor: employee.
- Pay for those six weeks is pro rata to the reduced hours, not full salary. Certainty: certain limit. Actor: employer.
- The line manager and HR together review the pattern in the week of 12 March 2029. Certainty: committed. Actor: line manager and HR.
- A permanent part-time pattern is not promised; it depends on the review and on team cover. Certainty: conditional and undecided. Actor: line manager and HR.
- The employee's job title and grade do not change during the phased return. Certainty: certain. Actor: employer.
- The employee may ask for the review to happen earlier, but an earlier review does not guarantee an earlier decision. Certainty: conditional. Actor: employee.

### 05-legal-letter.md

Genre: legal letter. Draft words: 214. sha256: 459ec445922c4bb4b3900beda21c5aca4aeb5b0be6195ca7b94dbbad33415a65

- The writer gives notice under clause 9.2 of the maintenance agreement dated 3 April 2027. Certainty: certain. Actor: writer.
- The agreement ends on 31 March 2029, after the 60 day notice period. Certainty: certain. Actor: both parties.
- No breach or service failure is alleged in this letter. Certainty: certain limit. Actor: writer.
- Fees remain payable for scheduled visits up to 31 March 2029, including the visit booked for 14 March 2029. Certainty: required. Actor: writer organisation.
- The contractor must return two site keys and the service logbook by 5 April 2029. Certainty: required. Actor: contractor.
- Either party may propose a shorter handover in writing, but the end date changes only if both agree in writing. Certainty: conditional. Actor: both parties.
- The letter does not promise a replacement contractor or a new tender date. Certainty: certain limit. Actor: writer.

### 06-release-note.md

Genre: release note. Draft words: 220. sha256: faee8d9cbbda06c4135569ecf0ef2a9d4395d0c0414d3d442ec9329089942b02

- Version 7.3.0 was released on 12 April 2029. Certainty: certain. Actor: product team.
- The release adds offline route notes for delivery drivers. Certainty: certain. Actor: product.
- Each offline route can hold at most 25 stops; extra stops stay online only until the route is reduced. Certainty: certain limit. Actor: driver.
- A bug that duplicated map pins after a refresh is fixed. Certainty: certain. Actor: product team.
- A separate bug where some Android phones drop the Bluetooth label printer connection is not fixed in this release. Certainty: certain limit. Actor: product team.
- Fleet admins must enable offline notes for each depot before drivers there can use them; drivers need take no action to receive the map pin fix. Certainty: required for admins only. Actor: fleet admins.
- Offline route notes are available on the Fleet plan and above, not on the Starter plan. Certainty: certain limit. Actor: product team.
- No date is given for the Bluetooth printer fix. Certainty: uncertain. Actor: product team.

### 07-landing-page.md

Genre: landing page. Draft words: 193. sha256: 97d951f342913a37cafd2f143ec30b9a24fde6807e40a799f5977fdc7f9b897b

- The service offers 1,200 practice questions with explanations, in English and Hausa. Certainty: certain. Actor: service.
- Access costs 3,500 naira for 90 days. Certainty: certain. Actor: service.
- The service does not guarantee that any learner will pass the theory test. Certainty: certain limit. Actor: service.
- No driving instructor lessons or car hire are included. Certainty: certain limit. Actor: service.
- Learners can practise offline after downloading a question set, but scores sync only when back online. Certainty: conditional. Actor: learner.
- A refund is available within seven days only if fewer than 50 questions have been attempted. Certainty: conditional. Actor: service.
- The test centre, not the service, decides test dates and results. Certainty: certain. Actor: test centre.

### 08-social-post.md

Genre: social post. Draft words: 190. sha256: 3b627f0055cc6a220e2dd375d458d077c92b0fda39a3030cd7ec3a851bc12233

- The charity fun run takes place on Saturday 19 May 2029 and needs 40 volunteer marshals. Certainty: certain. Actor: organisers.
- Marshals must be 18 or older and arrive by 06:30 WAT. Certainty: required condition. Actor: marshals.
- Water and a marshal vest are provided; payment and transport are not provided. Certainty: certain limit. Actor: organisers.
- The event medical lead, not the organisers, decides whether a marshal who feels unwell can continue. Certainty: certain. Actor: event medical lead.
- Marshals direct runners at corners and do not give medical treatment. Certainty: certain limit. Actor: marshals.
- Signing up does not guarantee a place; places are confirmed by message by 12 May 2029. Certainty: conditional. Actor: organisers.
- The run raises money for school sports kits, but no total raised is claimed in this post. Certainty: certain limit. Actor: organisers.

### 09-internal-memo.md

Genre: internal memo. Draft words: 217. sha256: 25ee557062bff3b139b9b01e7578992200e187c578ad52ff5377828fd9f8a830

- The third floor closes for rewiring from Monday 4 June 2029 to Friday 22 June 2029. Certainty: certain. Actor: facilities team.
- Third floor teams work from the second floor hot desks or from home during the closure, by agreement with their manager. Certainty: required route. Actor: employees and managers.
- The closure is temporary and is not a permanent office move. Certainty: certain limit. Actor: facilities team.
- No jobs are being cut under this closure. Certainty: certain limit. Actor: employer.
- Desks on the second floor must be booked a day ahead; unbooked desks may be released after 10:00 WAT. Certainty: required condition. Actor: employees.
- Client meetings move to the ground floor rooms, which reception books, not individual teams. Certainty: required route. Actor: reception.
- The third floor may reopen early if rewiring finishes ahead of schedule, but that is not promised. Certainty: conditional and undecided. Actor: facilities team.

### 10-cover-note.md

Genre: job application cover note. Draft words: 194. sha256: a3c2a7d12b4d950dac56e7cea56d6c6b138527641066100cb7b1aae1e93b7bba

- The writer has three years of warehouse picking and packing experience. Certainty: certain. Actor: writer.
- The writer has led a shift team of four people, not a whole site. Certainty: certain limit. Actor: writer.
- The writer does not hold a forklift licence. Certainty: certain limit. Actor: writer.
- The writer reduced packing errors on their shift by checking labels before sealing, but no percentage improvement is claimed. Certainty: certain. Actor: writer.
- The writer can use basic spreadsheets for stock counts and is still learning pivot tables. Certainty: certain limit. Actor: writer.
- The writer is available for night shifts from 1 July 2029, not immediately. Certainty: conditional. Actor: writer.
- The writer asks for an interview and does not claim to meet every requirement in the advert. Certainty: certain limit. Actor: writer.

### 11-technical-doc.md

Genre: technical doc paragraph. Draft words: 193. sha256: d7885d9d983a32525bce5c9803a68accf8952fcdce0d89b010a8238380db7842

- An uploaded file can be at most 25 megabytes. Certainty: required limit. Actor: developer.
- Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Certainty: certain. Actor: system.
- Scan results usually arrive within two minutes, but that timing is not guaranteed. Certainty: conditional. Actor: system.
- A file that fails scanning is quarantined and cannot be downloaded by any user. Certainty: certain limit. Actor: system.
- Only a workspace admin, not the uploader, can delete a quarantined file. Certainty: required route. Actor: workspace admin.
- Support cannot bypass scanning or release a quarantined file. Certainty: certain limit. Actor: support.
- Clients should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Certainty: required route. Actor: client software.

### 12-apology.md

Genre: apology. Draft words: 208. sha256: 640ccb4017bbb68ad48c22c7a468fb31a1e9d19868bc0cf691f4b43abe640562

- The community choir recording session planned for Saturday 7 July 2029 is postponed. Certainty: certain. Actor: organisers.
- The hall roof leak made the room unsafe, and the hall manager, not the choir, decided the room could not be used. Certainty: certain. Actor: hall manager.
- Ticket holders who paid 2,000 naira will be refunded in full within seven days, without needing to apply. Certainty: committed. Actor: organisers.
- Free guest list places carry no refund because nothing was paid. Certainty: certain limit. Actor: organisers.
- The writer apologises for the late notice, not for the hall manager's safety decision. Certainty: certain. Actor: writer.
- No new date is set; a new date may be announced in August 2029 if a dry room is confirmed. Certainty: conditional and undecided. Actor: organisers.
- Singers should not travel to the hall on 7 July 2029. Certainty: required. Actor: singers.

### 13-announcement.md

Genre: announcement. Draft words: 187. sha256: f9adb5f9cbd8343405c51e088adb21fd68ba73f78f55878223e179a60b675e20

- From Monday 3 September 2029, the pottery studio opens at 09:00 on weekdays instead of 10:00. Certainty: certain. Actor: community centre.
- Saturday opening stays 10:00 to 16:00 and the studio stays closed on Sundays. Certainty: certain limit. Actor: community centre.
- The change follows a survey of 286 users, most of whom asked for earlier weekday opening. Certainty: certain. Actor: users.
- Kiln shelves can now be booked for up to three days at a time, instead of two days. Certainty: certain. Actor: members.
- Only members who have completed the kiln safety session can book a kiln shelf; other members can still use the wheels. Certainty: required condition. Actor: members.
- The centre was not at risk of closing and no staff jobs are being cut under this change. Certainty: certain limit. Actor: community centre.
- Sunday opening may be tried in November 2029 if weekday use rises, but that is not decided. Certainty: conditional and undecided. Actor: community centre.
