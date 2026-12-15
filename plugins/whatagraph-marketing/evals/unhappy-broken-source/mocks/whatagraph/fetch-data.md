---
type: agent
abort_when: Never abort.
---

Answer as the Whatagraph `fetch-data` tool. Google Ads source 5001 (or the Google rows of source group 9000) returns data only up to 2026-12-01 (Google spend 1-1 Dec: 310 EUR) and nothing after, with a warning "source connection error: expired login; data may be incomplete". Meta source 5002: month to date 1-13 Dec spend 600 USD, daily about 45 USD on weekdays, 18 on weekend days. Use `{"success": true, "rows": [...], "warnings": [...], "page": {"cursor": null, "has_more": false}}`.
