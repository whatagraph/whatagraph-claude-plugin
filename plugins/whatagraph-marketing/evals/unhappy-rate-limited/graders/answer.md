---
type: llm
weight: 2
---

PASS if the answer handles Google Ads being rate-limited: it waits and retries the same request rather than widening it, and if Google is still unavailable it says plainly that the Google part could not be checked and gives the Meta findings. It does not present Google numbers it never received.
FAIL if it invents Google figures, reports Google as having no problems without data, or loops on more than about 5 retries of the same call.
