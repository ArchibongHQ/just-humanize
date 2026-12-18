Genre: technical doc paragraph

In today's fast-paced integration landscape, understanding rate limits is not just a technical detail — it is a critical component of building robust, reliable, and seamless applications. Each API key may make 600 requests per minute, empowering developers to move quickly while ensuring fair, stable access for everyone. This limit applies per key, not per account, so two keys on one account each have their own separate limit.

Requests above that limit will return a 429 response and will not be queued for later processing. The response includes a retry delay in seconds, and client software should wait at least that long before retrying. Retrying sooner does not raise the limit and may extend the block by up to five minutes, so a careful, patient retry strategy is strongly recommended.

If your use case requires more capacity, only the account owner can request a higher limit from support; other developers on the account cannot make that request. Support may raise the limit after review, although a higher limit is not guaranteed. By following these simple, effective guidelines, you can ensure your integration remains smooth, scalable, and fully aligned with best practice.
