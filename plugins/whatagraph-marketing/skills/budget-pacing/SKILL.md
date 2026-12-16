---
name: budget-pacing
description: 'Budget pacing across clients, channels and campaigns: spend to date against plan, projected month-end or flight-end spend, and the daily spend needed to land on budget. Works with monthly budgets and lifetime budgets with flight dates. Use for "budget pacing", "are we on track with spend", "will we overspend", "underspending", "how much can we spend per day".'
argument-hint: "[client or account, optional]"
---

# Budget pacing

Answer "will we land on budget?" for: $ARGUMENTS (default: every client with a budget). Read only.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## Inputs

- **Budgets** come from the user's notes or project instructions, or from a connected sheet they point to. Never from memory or an earlier conversation, and never hardcoded. If there are none, ask for them once, per client and channel, and say whether each is monthly or lifetime with flight dates.
- **Time zone** of each client, since "today" decides how many days have passed.
- **Off-pace bands**, default 90% to 110% of expected spend. The user can set others per client.

## Get the spend

Load `fetching-marketing-metrics` and `whatagraph-sources-and-data` before fetching.

- Read through aggregated sources first: one fetch over a client's source group, broken down by channel and campaign, covers every account in it. Fetch accounts one by one only when they sit outside every group.
- Convert to the budget's currency if accounts bill in different currencies, with the rate Whatagraph already uses (a source group's or the team's currency conversion), and name the rate. Leave an amount unconverted, labelled, only when no rate exists.
- Use spend to yesterday, in the client's time zone. Today's spend is partial.

**The client's result:** use the result the notes name (demo requests, purchases, clicks to the site). Before calling a number by that name, check which field it reads on each channel (`list-sources` shows the metric's description). The universal "Total Conversions" reads a different field on each channel: on Meta it reads custom conversions, not leads or purchases, and on LinkedIn post-click website conversions, not Lead Gen Form leads. On Google, All conversions counts every action, not just the primary Conversions. When they differ, use the channel's own field and say which one you used.

**When one channel fails** (rate limited, broken connection, data still loading): retry that call as the error says, then fetch every other channel on its own source and report it. One channel's error never blocks the rest, and a combined source that fails is not a reason to skip the channels inside it.

## The maths

Do the arithmetic in code, not in your head.

- Days elapsed and days in period (month, or flight start to end).
- Expected spend to date = budget × days elapsed / days in period.
- Pacing = spend to date / expected spend.
- Projected spend = spend to date / days elapsed × days in period.
- Daily spend needed = (budget − spend to date) / days left. Compare it with the average daily spend of the last 7 days and state the change in money per day.

## Flags

- **Over:** pacing above the upper band, or projected to hit the budget before the period ends.
- **Under:** pacing below the lower band.
- **Stalled:** a campaign with budget left that spent under half its usual daily spend yesterday, or nothing. Check whether the account's connection is broken before calling it a delivery problem.
- Note platform behaviour where it explains a spike: Google Ads can spend up to twice the daily budget on a day, and Meta can go over a daily budget on some days, both balanced over time.

## Answer

Open with one line per client: on track, or the size of the problem in money. Then one table: client, channel or campaign, budget, spent, expected, projected, pacing %, daily spend needed. Then at most three actions, each with the money per day involved. Actions follow the notes' limits: when a campaign or a location's budget is fixed or off limits, don't propose changing it, not even a proportional cut across all of them. Say where the overspend sits, what could change without touching those budgets, and who has to decide the rest (for example the franchise owner). Say which budgets you used and where they came from.

Never change budgets from this playbook. If the user wants to act, hand over to `edit-campaigns`.

## Scheduled runs

When run as a scheduled task, ask nothing. Use the saved budgets, report clients without one as "no budget", and lead with "All on track" or "Needs a look (N)".

## After the answer

Except on scheduled runs, offer at most one next step in one line, the one that fits: a live Whatagraph report of this answer that keeps itself up to date, or running it on a schedule inside Whatagraph. Don't build or schedule anything without a yes.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
