# Whatagraph for Gemini CLI and Antigravity

Marketing playbooks that run on your Whatagraph data. Ask in plain words, such as "will we overspend this month?" or "write this week's client update", and Gemini runs a tested playbook: what to check, which rules to start from, and how to verify the numbers before you see them.

The extension connects Gemini to Whatagraph's MCP server (`https://mcp.whatagraph.com/mcp`) and adds the same playbooks as the Whatagraph plugins for Claude and ChatGPT.

## Install

Gemini CLI:

```bash
gemini extensions install https://github.com/whatagraph/whatagraph-gemini-extension
```

Antigravity CLI:

```bash
agy plugins install https://github.com/whatagraph/whatagraph-gemini-extension
```

Then sign in: run `/mcp auth whatagraph` and log in with your Whatagraph account in the browser window that opens. The tools can only see and do what your Whatagraph role allows.

## Playbooks

| Skill | Ask it |
|---|---|
| `get-started` | What data do I have? |
| `client-setup` | Set up one view of this client, with blended ROAS. |
| `budget-pacing` | Will we overspend this month? |
| `daily-check` | Anything wrong with our ads today? |
| `account-changes` | What did the team change in our campaigns this week? |
| `weekly-report` | Write this week's summary for the client. |
| `creative-review` | Which ads are winning, and which are worn out? |
| `search-terms` | Which search terms are wasting money? |
| `location-rollup` | How is each location doing against the group? |
| `add-missing-data` | Our offline and influencer spend isn't in here. |
| `edit-campaigns` | Pause these ads and add these negatives. |
| `launch-campaign` | Build the spring campaign from this brief. |
| `tracking-check` | Can we trust these conversion numbers? |
| `live-report` | Turn this into a live dashboard I can share with the client. |
| `schedule-in-whatagraph` | Run this check every weekday morning in Whatagraph. |

Platform skills (`google-ads`, `meta-ads`, `google-analytics`, `linkedin-ads`, `tiktok-ads`, `microsoft-ads`, `search-console`) hold the field knowledge the other playbooks use. The `portfolio-check` agent sweeps every client's ad accounts in one pass and only reads data.

## Safety

Analysis playbooks read data and change nothing. `live-report` and `schedule-in-whatagraph` create things in Whatagraph only after you agree to them. `edit-campaigns` and `launch-campaign` preview every change, and a team admin or manager approves it in Whatagraph before anything reaches the ad platform. Changes are logged and can be undone. Campaign management and connections built from a tool's API are in early access.

## Support

support@whatagraph.com · [Privacy policy](https://whatagraph.com/privacy-policy) · [Terms](https://whatagraph.com/terms-and-conditions)

This folder is built from [whatagraph-claude-plugin](https://github.com/whatagraph/whatagraph-claude-plugin) by `scripts/build-gemini-extension.py`. Change the playbooks there.
