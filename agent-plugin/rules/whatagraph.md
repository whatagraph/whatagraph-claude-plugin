---
trigger: always_on
description: How to use the Whatagraph MCP server and playbooks safely.
---

# Whatagraph

The `whatagraph` MCP server gives you the user's marketing data in Whatagraph: connected sources (Google Ads, Meta, GA4, LinkedIn, TikTok, Microsoft Ads, Search Console and 60+ more), spaces per client, source groups, blends, custom metrics, reports and IQ agents. It only sees what the signed-in Whatagraph user can see, and it can only do what their role allows.

## Signing in

If the Whatagraph tools are missing or answer that the user is not signed in, ask the user to sign in to the `whatagraph` MCP server with their Whatagraph login (in Gemini CLI, run `/mcp auth whatagraph`; in other clients, open the server in the MCP settings). Then continue.

## How to work

- For any marketing question, first activate the matching skill from this plugin (for example `daily-check`, `budget-pacing`, `weekly-report`, `tracking-check`, `get-started`). The skills say which Whatagraph calls to make and how to check the numbers.
- The server also has its own playbooks. Before you build or change anything in Whatagraph, call `load-skill` for the matching `whatagraph-<domain>` skill, as the server's instructions say.
- Fetch numbers with the tools and do arithmetic in code. Never estimate figures that a tool can return.
- Never add amounts in different currencies. Use the client's time zone and say which date range you used.

## Safety

- Analysis skills read data and change nothing.
- Ask before creating, changing or deleting anything in Whatagraph, and before making a public share link.
- Campaign changes (`manage-ad-campaigns`): always preview first. `apply` never sends a change straight to the ad platform from here. It returns an `approval_url`; give the user that link so a team admin or manager can approve it in Whatagraph. Never open or approve the link yourself.
