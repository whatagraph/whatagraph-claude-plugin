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

## Requirements

A Whatagraph account and the Whatagraph connector (`https://mcp.whatagraph.com/mcp`), signed in with your Whatagraph login. Playbooks only see the data your account can see.

## Safety

Analysis playbooks read data and never change ad accounts. `edit-campaigns` and `launch-campaign` preview every change, and a team admin or manager approves it in the browser before anything is sent. Changes are logged and can be undone. New campaigns are created paused. Campaign management and connections built from a tool's API are in early access.

Keep each client's budgets, targets, naming rules and off-limits recommendations in your notes or project instructions; the playbooks read them from there and ask when something is missing.

## Support

support@whatagraph.com
