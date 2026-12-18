---
id: 11-technical-doc
genre: technical doc paragraph
writer_intent: "Explain bulk import behaviour so developers act correctly, without promising full success, ordering, or a limit rise support alone can grant."
facts:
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
---

In today's fast-paced integration landscape, understanding bulk imports is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. A bulk import file can contain at most 500 rows, empowering your system to move records quickly while ensuring fair, stable processing for everyone. Rows that pass validation are imported even if other rows in the same file fail.

The same file may be submitted twice, so client software should use the import identifier to ignore a duplicate submission rather than processing it again. Imported rows are not guaranteed to be processed in file order, so a careful, defensive design is strongly recommended. A file above 10 megabytes is rejected and is not compressed by the system, which protects both sides from partial or misleading data.

If your use case requires a larger file, support may raise the 500 row limit after review, although a rise is not guaranteed. Only a workspace admin can delete a completed import; other developers on the account cannot make that change. Designing for partial success and repeat submissions will keep your import flow dependable as volume grows.
