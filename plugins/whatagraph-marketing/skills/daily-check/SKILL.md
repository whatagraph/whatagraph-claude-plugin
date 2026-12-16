---
name: daily-check
description: 'Morning check of every client''s ad accounts: yesterday against the recent average, spend moving without results, campaigns that stopped delivering, cost per result outside range, and possible tracking breaks. Safe to run as a scheduled task. Use for "daily check", "morning check", "anything wrong with our ads today", "what needs attention".'
argument-hint: "[client or channel, optional]"
---

# Daily check

Answer "what looks wrong today?" for: $ARGUMENTS (default: every client). Read only. For "what did the team change", use `account-changes` instead.

Load `fetching-marketing-metrics` and `whatagraph-sources-and-data` before fetching.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## Fetch

- Yesterday and the 7 days before it, per client, channel and campaign: spend, impressions, clicks, conversions, conversion value where there is one.
- Read through each client's aggregated source first (one fetch, broken down by channel and campaign). Fetch only the accounts outside every group one by one.
- Use each client's time zone for "yesterday".

**The client's result:** use the result the notes name (demo requests, purchases, clicks to the site). Before calling a number by that name, check which field it reads on each channel (`list-sources` shows the metric's description). The universal "Total Conversions" reads a different field on each channel: on Meta it reads custom conversions, not leads or purchases, and on LinkedIn post-click website conversions, not Lead Gen Form leads. On Google, All conversions counts every action, not just the primary Conversions. When they differ, use the channel's own field and say which one you used.

**When one channel fails** (rate limited, broken connection, data still loading): retry that call as the error says, then fetch every other channel on its own source and report it. One channel's error never blocks the rest, and a combined source that fails is not a reason to skip the channels inside it.

## Checks, most urgent first

1. **Possible tracking break:** a campaign that normally converts spent for 2 or more days with zero conversions, or the whole account's conversions fell by more than half while spend held. A campaign that has spent steadily with zero or almost zero results for a week or more, while similar campaigns convert, counts too: call it a possible tracking break, not "cause unclear", and name what to check (the conversion action, the tag on its booking or thank-you page). List these first: every other number depends on them. For every flagged item, check the source's connection first and say in the answer that it is healthy (or that it is broken, which changes the cause).
2. **Stopped delivering:** zero impressions yesterday after delivering the day before. Check the connection before blaming the campaign: a broken source returns zeros too.
3. **Spend moves:** yesterday's spend more than 50% above or below the 7-day daily average, at a level of spend that matters for that client.
4. **Cost per result outside range:** CPA or ROAS outside the client's target range from the notes, or more than 30% worse than its 7-day average when there's no target.

Defaults are starting points. Use the client's own thresholds from the notes when there are any, and use the conversion that matches each campaign's goal (leads for lead campaigns, purchases for sales).

## Noise

Ignore moves based on fewer than 10 conversions or tiny spend; say how many you set aside. The exception: cost per result more than twice the client's target over the last 14 days is a **Needs a look** item even with few conversions, because the shortfall is sustained, not noise. Note known causes from the notes (a planned pause, a promotion, a public holiday) and don't flag them.

## Answer

Open with **All clear** or **Needs a look (N)**. Then one table grouped by client, most urgent first: what, where, yesterday, 7-day average, change. Each flag says the likely cause or "cause unclear". At most three next steps. Never change the ad accounts from here.

## Scheduled runs

Ask nothing mid-run. Keep the same structure every day so it's easy to scan.

## After the answer

Except on scheduled runs, offer at most one next step in one line, the one that fits: a live Whatagraph report of this answer that keeps itself up to date, or running it on a schedule inside Whatagraph. Don't build or schedule anything without a yes.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
