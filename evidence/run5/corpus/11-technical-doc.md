---
id: 11-technical-doc
genre: technical doc paragraph
writer_intent: "Explain rate limits and retries so developers act correctly, without promising limits that support alone can raise."
facts:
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
---

In today's fast-paced integration landscape, understanding rate limits is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Each API key may make 600 requests per minute, empowering developers to move quickly while ensuring fair, stable access for everyone. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds, and client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes, so a careful, patient retry strategy is strongly recommended.

If your use case requires more capacity, only the account owner can request a higher limit from support; other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.
