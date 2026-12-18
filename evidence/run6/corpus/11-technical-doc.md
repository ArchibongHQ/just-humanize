---
id: 11-technical-doc
genre: technical doc paragraph
writer_intent: "Explain webhook delivery so developers act correctly, without promising ordering, single delivery, or a timeout extension support alone can grant."
facts:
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
---

In today's fast-paced integration landscape, understanding webhook delivery is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Your endpoint must return a 2xx response within 10 seconds, empowering your system to acknowledge events quickly while ensuring fair, stable processing for everyone. If it does not, we retry after 1 minute, 5 minutes, and 30 minutes, and then we stop.

The same event may be delivered more than once, so client software should use the event identifier to ignore duplicates rather than processing them again. Events are not guaranteed to arrive in order, so a careful, defensive design is strongly recommended. A payload above 256 kilobytes is rejected and is not truncated, which protects both sides from partial or misleading data.

If your use case requires a longer window, support may extend the 10 second timeout after review, although an extension is not guaranteed. Only the workspace owner can rotate the signing secret; other developers on the account cannot make that change. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.
