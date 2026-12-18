---
id: 07-release-note
genre: release note
writer_intent: "Announce a software release accurately, including what is still broken and who must act."
facts:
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
---

# Version 2.4.0 is here

We are thrilled to announce the launch of version 2.4.0, released on 15 January 2026. This exciting update delivers a faster, smarter, and more seamless experience for teams of every size, building on our ongoing commitment to innovation and excellence.

**Bulk export:** You can now export up to 5,000 rows at a time, making large reporting tasks quicker and easier than ever before. Exports above 5,000 rows will still fail, so larger exports will need to be split into smaller batches for the time being.

**Login fix:** We have resolved the login issue that was affecting Safari users, ensuring a smoother and more reliable sign-in experience across the platform.

**Known issue:** Please note that the separate issue where PDF invoices sometimes display the wrong date has not been fixed in this release. Our team is actively investigating, and we appreciate your patience while we work towards a resolution.

**Action required:** Admins must restart the background worker after upgrading. All other users do not need to take any action. The old export button remains available for now and will be removed on 1 March 2026.

Thank you for being part of this journey with us.
