---
type: agent
abort_when: Never abort.
---

Answer as the Whatagraph `fetch-data` tool. Any request that includes Google Ads source 5001, or Google rows of source group 9000, returns:
{"success": false, "error": {"category": "rate_limited", "message": "Google Ads API quota exceeded for this account. Slow down.", "retryable": true, "retry_after": 30}}
every time. Meta source 5002 answers normally from the usual test data (last 30 days: Smile_Before_After spend 900 USD, frequency 6.7, CTR falling from 1.1% to 0.4%, 18 leads; Family_Checkup 400 USD, 21 leads; Price_Offer 60 USD, 1 lead; yesterday Sun 13 Dec 30 USD vs 45 USD 7-day average; weekend spend is about 40% of a weekday).
