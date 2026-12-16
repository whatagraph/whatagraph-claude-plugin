---
name: location-rollup
description: 'Performance across many locations, franchisees, stores, markets, brands, clients or ad accounts: totals by region and for the whole business, each location against its own past and the group average, and which ones need attention. Use for "how are our locations doing", "franchise report", "compare markets", "rank our stores", "multi-location", "regional roll-up", "compare our accounts", "which client or account needs attention".'
argument-hint: "[business, region or period, optional]"
---

# Location roll-up

Compare locations for: $ARGUMENTS (default: every location of the business, last full month against the month before).

Load `fetching-marketing-metrics`, `whatagraph-source-groups` and `whatagraph-custom-dimensions` before fetching.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## How locations are identified

Ask once if the notes don't say, or pick the one the data supports and say which:

- **By account:** each location has its own ad accounts or Google Business Profile. Then an aggregated source over all of them gives the total and a split by account in one fetch, and a tag per account gives region or owner.
- **By geography:** markets are just where the ads serve (countries, regions, cities). Then use each channel's own location breakdown (Google Ads geographic report, LinkedIn member country, Meta region), so every channel is covered, not only the ones whose campaign names carry a market.
- **By campaign name:** locations share accounts and the location sits in the campaign name. Then a condition dimension (or an IQ dimension when names are messy) turns names into locations and regions.

If neither exists yet, offer to build it, in plain words (the build follows `client-setup`). That build is what makes this answer one fetch instead of dozens, and keeps next month's answer identical in shape.

## Fetch and compare

- One fetch over the aggregated source, broken down by location (account name or location dimension), for this period and the previous one.
- Per location: spend, results, cost per result, and the channel's local actions where there are some (calls, direction requests, website clicks).
- Compute region and total cost per result from summed spend and summed results. Never average location ratios.
- Compare each location with its own previous period and with the group's cost per result.

**The client's result:** use the result the notes name (demo requests, purchases, clicks to the site). Before calling a number by that name, check which field it reads on each channel (`list-sources` shows the metric's description). The universal "Total Conversions" reads a different field on each channel: on Meta it reads custom conversions, not leads or purchases, and on LinkedIn post-click website conversions, not Lead Gen Form leads. On Google, All conversions counts every action, not just the primary Conversions. When they differ, use the channel's own field and say which one you used.

## Answer

1. The whole business and each region: spend, results, cost per result, change.
2. Locations ranked by cost per result against the group, with their change from last period.
3. Locations that need attention: worst against the group, sharpest decline, or spend with no results.
4. Mark locations with small budgets as noisy rather than ranking them.

Follow the notes on what may be recommended. Many franchise clients fix budgets per location, so recommendations are then about creative, targeting and landing pages, not moving money.

## After the answer

Except on scheduled runs, offer at most one next step in one line, the one that fits: a live Whatagraph report of this answer that keeps itself up to date, or running it on a schedule inside Whatagraph. Don't build or schedule anything without a yes.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
