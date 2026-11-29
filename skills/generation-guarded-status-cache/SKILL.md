---
name: generation-guarded-status-cache
description: Coalesce concurrent status reads and prevent stale server or browser responses from overriding a newer generation.
---

# Generation-guarded status cache

Wrap the existing async loader with `createObservedCache`. Set TTL from completed storage time and retain the start time as `observedAt`. Readers share the current request. Failed loads can retry on the next call. Call `invalidateAfter` around a state-changing operation. Late results may return to their original callers but only the current generation can enter the cache.

Wire `startOpsStatusPoll` to your view's timer, visibility, fetch and result handlers. A manual refresh supersedes pending responses. Hidden tabs skip polling. Stop the controller on unmount. Show the server observation time. Cache ownership is per process, and the view owns the lifecycle of its listeners.

Run the included synthetic checks under Node.js 24 from the skill folder:

```sh
node --test scripts/cache.test.mts
```

Use [the cache implementation](scripts/opsStatusCache.ts) and [the polling controller](scripts/opsStatusPoll.ts). Test both completion orders after invalidation and an unmount with requests outstanding.
