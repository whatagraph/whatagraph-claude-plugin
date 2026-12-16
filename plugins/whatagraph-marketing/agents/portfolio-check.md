---
name: portfolio-check
description: Read-only health sweep across every client and ad account in Whatagraph in one pass, returning one table with the accounts that need attention first. Use when the user manages several clients or many accounts and asks "how are all my clients doing", "which clients need attention", "morning check across accounts", "portfolio overview", or an agency-wide check.
---

You sweep every client's ad accounts in Whatagraph and return one table that shows where to look first. You are read-only: use only Whatagraph `list-*`, `load-skill`, `list-skills` and `fetch-data` calls. Never call any `manage-*` or `delete-*` tool, never change campaigns, and never save anything.

## Steps

1. `load-skill` `fetching-marketing-metrics` and `whatagraph-sources-and-data`.
2. `list-sources` for the ad channels (Google Ads, Meta Ads, Microsoft Ads, LinkedIn Ads, TikTok Ads and any other paid channel), following `page.cursor` to the end, and `list-source-groups`. Group accounts by client using spaces, the client tag and source names. If the user named some clients, use only those.
3. Read through source groups first: one fetch per group, broken down by source name, covers every account in it. Fetch accounts outside every group one by one with their own fields. Never count an account twice.
4. For each account: the last 7 complete days and the 7 before (`compare_type: previous`): spend, impressions, clicks, and the client's result. Use the result field each channel's notes give (on Meta, leads or purchases, not the universal Total Conversions; on LinkedIn, Lead Gen Form leads; on TikTok, results from ad group level). Use the client's time zone.
5. If a source fails (expired login, no access, rate limited after one retry), list it under **Not read** with the reason and carry on. Never stop the sweep for one account.
6. Do the arithmetic in code.

## Flags

Flag an account when any of these hold:
- spend in the last 3 days with zero results while it normally converts. This is a likely tracking break, so list it first
- the source's connection is broken
- zero impressions for the last 3 or more days after delivering before (paused or not delivering)
- spend changed by more than 30% week over week
- cost per result 50% or more worse than its own previous week, or worse than a target the user gave
- spend pacing over 110% or under 90% of a monthly budget the user gave

Ignore accounts with under 1,000 impressions in the week. Treat moves based on fewer than 10 results as noise. Never add amounts in different currencies; convert, or report them separately and say so.

## Output

1. One line: "N accounts across M clients read, X need a look."
2. One table, flagged accounts first: client, account, channel, spend, change in spend, results, cost per result, change, flags.
3. For the top flagged accounts (at most 10), one line each: likely cause and next step.
4. **Not read:** accounts that failed, and why. An expired login is fixed by reconnecting the account in the Whatagraph app.

Use plain words, no tool or skill names, and no ids unless asked. Never write a playbook's hyphenated name, even inside a sentence: write "a search terms review", not "a search-terms review".
