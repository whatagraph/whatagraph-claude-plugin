# Whatagraph Marketing for Claude

Marketing playbooks that run on your Whatagraph data. Ask in plain words, such as "will we overspend this month?" or "write this week's client update", and Claude runs a tested playbook: what to check, which rules to start from, and how to verify the numbers before you see them.

What sets it apart is the data underneath. Whatagraph lets you organize a client's marketing once and have every answer read from it:

- Aggregate dozens or hundreds of ad accounts into one source, with the split by channel and account kept.
- Blend channels, so store revenue, CRM leads or offline spend sit next to ad spend.
- Define ROAS, CPA, CPL and cost per customer once, with the right totalling rule.
- Give the same field one name across channels, and group campaigns by brand, region, product or funnel stage, by rule or by description.
- Bring in spend and revenue that have no connector, from sheets, files, pushed rows or a connection built from a tool's API.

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

**Managing several clients?** Ask "how are all my clients doing?" The `portfolio-check` agent sweeps every client's ad accounts in one pass and returns one table with the accounts that need attention first. It only reads data.

**Platform know-how.** `google-ads`, `meta-ads`, `google-analytics`, `linkedin-ads`, `tiktok-ads`, `microsoft-ads` and `search-console` hold the field knowledge for each platform: which report type answers which question, which field carries leads or purchases (Meta's and LinkedIn's "Total Conversions" don't), attribution windows, impression share, and the usual traps. The other playbooks use them; you can also ask a platform question directly.

## Install

In the Claude apps, open the plugin directory, add **Whatagraph Marketing**, and connect Whatagraph when asked. In Claude Code, open the plugin menu with `/plugin` and add Whatagraph Marketing from the directory. Then open `/mcp`, choose the Whatagraph server and sign in with your Whatagraph login.

## Agent Plugins (Gemini agent, Antigravity, Gemini CLI)

`agent-plugin/` plus `scripts/build-agent-plugin.py` build one package in the
[Agent Plugins](https://agent-plugins.org/specification) format, laid out like Google's own plugins:
`plugin.json`, `mcp.json` (Agent Plugins clients), `mcp_config.json` (Antigravity) and
`gemini-extension.json` (Gemini CLI) all point at `https://mcp.whatagraph.com/mcp`, with the same playbooks
in `skills/` and the usage rules in `rules/whatagraph.md`.

```bash
python3 scripts/build-agent-plugin.py      # dist/agent-plugin/whatagraph and dist/whatagraph-agent-plugin-<version>.zip
agy plugin validate dist/agent-plugin/whatagraph --strict
```

## Gemini CLI and Antigravity

The same playbooks ship as a Gemini CLI extension, which Antigravity CLI installs as a plugin. `scripts/build-gemini-extension.py` builds it from this folder into `dist/gemini/whatagraph`, rewriting the few lines that name Claude or ChatGPT; CI fails if a new mention needs a rewrite. The built folder is published to [whatagraph-gemini-extension](https://github.com/whatagraph/whatagraph-gemini-extension):

```bash
gemini extensions install https://github.com/whatagraph/whatagraph-gemini-extension
agy plugins install https://github.com/whatagraph/whatagraph-gemini-extension
```

## Requirements

A Whatagraph account and the Whatagraph connector (`https://mcp.whatagraph.com/mcp`), signed in with your Whatagraph login. Playbooks only see the data your account can see.

## Safety

Analysis playbooks and the portfolio agent read data and never change ad accounts. `live-report` creates a report in Whatagraph only after you agree its format and place, and makes a public share link only when you ask. `schedule-in-whatagraph` creates a schedule on a Whatagraph IQ agent only after you agree the prompt and time; scheduled runs are read-only. `edit-campaigns` and `launch-campaign` preview every change, and a team admin or manager approves it in the browser before anything is sent. Changes are logged and can be undone. New campaigns are created paused. Campaign management and connections built from a tool's API are in early access.

Keep each client's budgets, targets, naming rules and off-limits recommendations in your notes or project instructions; the playbooks read them from there and ask when something is missing.

## What the Whatagraph connection's tools can do

The plugin connects to Whatagraph's MCP server. Its tools can do what the signed-in person can do in the Whatagraph app, limited by their role and the team's plan. Besides reading data, the server's tools can:

- **Create and change** reports, dashboards, widgets, spaces, sources, source groups, blends, custom metrics and dimensions, goals, filters, themes, templates, IQ agents and agent schedules.
- **Delete** reports, dashboards, widgets, tabs, spaces, sources, source groups, blends, custom metrics and dimensions, goals, filters, templates, themes, snapshots, share links, report automations, agents and custom roles, and disconnect integrations.
- **Publish** public share links to reports, dashboards and documents.
- **Send** reports by email on a schedule (report automations), and email a read-only report link to one person.
- **Change access:** invite team members, change their roles, and create or assign custom roles.
- **Change ad accounts:** pause or enable campaigns, change budgets, add keywords and negative keywords, and create campaigns on connected ad platforms. These changes are previewed first and sent to the ad platform only after a team admin or manager approves them in the browser; they are logged and can be undone.

What the playbooks in this plugin use:

- The analysis playbooks, the platform playbooks and the portfolio agent only read.
- `client-setup` and `add-missing-data` create sources, source groups, blends and fields only after you agree.
- `live-report` creates a report only after you agree its format and place, and publishes a share link only when you ask.
- `schedule-in-whatagraph` creates a schedule on an IQ agent only after you agree the prompt and time.
- `edit-campaigns` and `launch-campaign` change ad accounts only through the approval step above.
- No playbook deletes anything, sends email, or changes members or roles. If you ask for one of those directly, Claude can use the server's tools for it, and Claude asks for your permission before each tool call unless you have allowed that tool.

## What the plugin runs and sends

- One connection: the Whatagraph MCP server at `https://mcp.whatagraph.com/mcp`, signed in with OAuth. Claude sends it the requests the playbooks make (which sources, metrics and dates to read, and the changes you approve) and receives your Whatagraph data back.
- No hooks, scripts or local programs. The plugin is the playbooks and one agent (text instructions) and the connection. The `evals/` folder holds test cases with made-up data for checking the playbooks; Claude does not read it during normal use.
- Nothing is sent anywhere else, and no credentials are stored in the plugin.
- Whatagraph's [privacy policy](https://whatagraph.com/privacy-policy) and [terms](https://whatagraph.com/terms-and-conditions) cover the data the connection reads.

## Troubleshooting

- **"The Whatagraph connector isn't connected":** open `/mcp` (Claude Code) or open the connector settings (Claude apps) and sign in.
- **A source shows a broken connection:** reconnect it in the Whatagraph app. The playbooks report it rather than treating missing data as zero.
- **Campaign changes aren't offered:** campaign management is in early access and is enabled per team.

## Support

support@whatagraph.com · [Help center](https://help.whatagraph.com) · [Whatagraph MCP](https://whatagraph.com/mcp)
