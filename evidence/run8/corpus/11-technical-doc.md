---
id: 11-technical-doc
genre: technical doc paragraph
writer_intent: "Explain upload virus scanning so developers act correctly, without promising instant clearance or a bypass support can grant."
facts:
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
---

In today's fast-paced integration landscape, understanding upload scanning is not just a technical detail, it is a critical component of building robust, reliable, and seamless applications. An uploaded file can be at most 25 megabytes, empowering your system to move documents quickly while ensuring fair, stable processing for everyone.

Files are scanned for viruses after upload, and a file is not available for download until its scan passes. Scan results usually arrive within two minutes, although that timing is not guaranteed, so client software should poll the file status or listen for the scan webhook rather than assuming a file is clean on upload. Designing for that short wait, with a clear pending state for users and a retry path for stale status checks, will keep your flow dependable as volume grows and as more teams share the same workspace.

A file that fails scanning is quarantined and cannot be downloaded by any user. Only a workspace admin can delete a quarantined file; the uploader cannot make that change. Support cannot bypass scanning or release a quarantined file, even if the file looks harmless, because the quarantine protects every workspace on the platform.
