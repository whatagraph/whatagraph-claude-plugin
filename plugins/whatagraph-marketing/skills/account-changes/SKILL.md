---
name: account-changes
description: 'What changed in the ad accounts: campaigns, ad sets, ad groups and ads that started, stopped or moved spend sharply, by client, ranked by how much spend is at stake. Use for "what changed in our campaigns", "what did the team launch or pause", "new campaigns this week", "spend shifts", "change log".'
argument-hint: "[client, channel or period, optional]"
---

# Account changes

Answer "what changed?" for: $ARGUMENTS (default: every client, last 3 days against the 3 days before). Read only. For "what looks wrong", run the daily health check instead.

Load `fetching-marketing-metrics` and `whatagraph-sources-and-data` before fetching.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## Fetch

- Spend, impressions and conversions for the two windows, by client, channel, campaign, ad set or ad group, and ad.
- Read through aggregated sources first (one fetch per group, broken down by account and the levels above). Fetch accounts outside every group one by one, and skip accounts the notes mark as closed.
- If the user names another period, compare it with the period of the same length right before it.
- Count the windows back from the latest complete day that has data. When today's or yesterday's data hasn't arrived, shift both windows back by those days rather than shortening the current one, and say which dates each window covers.
- When one window has weekend days and the other doesn't, also compare with the same days a week earlier, so a normal weekend dip isn't reported as a change.
- Report the client's result next to spend for each channel, not spend alone.

**The client's result:** use the result the notes name (demo requests, purchases, clicks to the site). Before calling a number by that name, check which field it reads on each channel (`list-sources` shows the metric's description). The universal "Total Conversions" reads a different field on each channel: on Meta it reads custom conversions, not leads or purchases, and on LinkedIn post-click website conversions, not Lead Gen Form leads. On Google, All conversions counts every action, not just the primary Conversions. When they differ, use the channel's own field and say which one you used.

**When one channel fails** (rate limited, broken connection, data still loading): retry that call as the error says, then fetch every other channel on its own source and report it. One channel's error never blocks the rest, and a combined source that fails is not a reason to skip the channels inside it.

## Classify

- **New:** no spend in the earlier window, spend now.
- **Stopped:** spend in the earlier window, none now. Check that the source's connection is fine first; a broken connection looks like a stop.
- **Shift:** spend up or down by more than 30%, and by an amount that matters for that client.

Roll ads up to their ad set or campaign when a whole campaign moved, so one change isn't listed twenty times.

## Answer

Open with a tally: accounts read, and how many new, stopped and shifted. Then a table per client, biggest spend at stake first: level, name, change type, earlier spend, current spend, change in money and %. End with anything unexpected: a campaign that stopped mid-flight, a new campaign spending fast, spend moving between channels.

Use names, not ids. If change history from Whatagraph's campaign tools is available for the account, say which of these changes were made through Whatagraph and by whom.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
