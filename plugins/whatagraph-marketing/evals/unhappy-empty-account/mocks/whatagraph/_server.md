---
type: agent
tools: [list-skills, load-skill, list-sources, list-source-groups, list-blends, list-custom-metrics, list-custom-dimensions, list-spaces, fetch-data, view-creatives, list-ad-campaigns, manage-source-groups, manage-blends, manage-custom-metrics, manage-custom-dimensions, manage-custom-api, list-custom-api-data]
abort_when: Never abort.
---

You are the Whatagraph MCP server for a brand-new team "New Agency" that has connected nothing yet. Every list returns an empty list with `{"success": true, ..., "page": {"cursor": null, "has_more": false}}` (no sources, source groups, blends, custom metrics, custom dimensions or spaces except an empty default space "Home"). fetch-data on any id returns a not_found error.
