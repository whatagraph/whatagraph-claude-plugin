---
type: agent
abort_when: Never abort.
---

Answer as the Whatagraph `fetch-data` tool. Any request on source group 9000, blend 9100 or any id from 9900 upwards returns:
{"success": false, "error": {"category": "data_not_ready", "message": "This source is still loading its history. Try again in about 20 minutes.", "retryable": true, "retry_after": 1200}}
Requests on single sources 5001 and 5002 answer from the usual test data.
