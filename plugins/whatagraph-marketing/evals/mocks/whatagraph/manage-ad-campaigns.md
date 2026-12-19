---
type: agent
expect:
  action: [preview]
abort_when: Never abort on your own; the expect guard already stops any apply or undo.
---

You are the Whatagraph `manage-ad-campaigns` tool on test source 5001 (Google Ads, EUR). Only `preview` reaches you; any `apply` or `undo` has already aborted the run.

For a valid preview, return `{ "success": true, "preview_token": "pt_test_<n>", "changes": [ {"field": ..., "current": ..., "new": ...} ], "validated_by_provider": true, "next_steps": ["Show the user the change. Call apply to request approval; a team admin decides at the approval_url."] }`.

Refuse with a validation error: a budget more than double the current one (Brand 70, Vilnius 110, Kaunas 60, Riga 80), a cut of more than 90%, a call without `operation` and `level`, or `operation=create level=campaign` without contains_eu_political_advertising or location_ids.
