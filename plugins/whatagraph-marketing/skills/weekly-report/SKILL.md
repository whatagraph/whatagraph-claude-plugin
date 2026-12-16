---
name: weekly-report
description: 'Weekly or monthly performance summary for a client across every channel: spend, results and efficiency against the previous period and last year, what drove the change, wins, watchouts and next steps, in the same structure every time. Use for "weekly report", "monthly summary", "how did we do last week", "write the client update", "performance recap", "how did Google Ads do last month", "how are we doing", "compare our channels".'
argument-hint: "[client and period, optional]"
---

# Weekly report

Write a client-ready summary for: $ARGUMENTS (default: last full week, Monday to Sunday, in the client's time zone).

Load `fetching-marketing-metrics`, `cross-channel-analytics` and `generating-marketing-insights` before fetching.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## Before writing

- **Period:** state the exact dates. A week is the last full Monday to Sunday unless the notes say the client's week starts another day.
- **Comparisons:** the previous period of the same length, and last year. For last year compare the same weekdays (the date minus 364 days), not the same dates, and print both date ranges.
- **Currency:** report in the client's reporting currency. When an account bills in another currency, convert it with the rate Whatagraph already uses (a source group's or the team's currency conversion) and name the rate once. Leave it unconverted, labelled, only when no rate exists in Whatagraph. Never add two currencies together unconverted.
- **Conventions from the notes:** which conversion each campaign is judged on, what metric names mean for this team (for example whether CTR means link CTR), targets, and recommendations that are off limits for this client (for example "budgets are fixed, never suggest moving them"). Ask once for what's missing.

**When one channel fails** (rate limited, broken connection, data still loading): retry that call as the error says, then fetch every other channel on its own source and report it. One channel's error never blocks the rest, and a combined source that fails is not a reason to skip the channels inside it.

## Fetch

- Use the client's aggregated source and blended sources first. A blended source that puts revenue or leads next to spend is how the report gets true cost per result.
- Use saved metric definitions (ROAS, CPA, CPL) when they exist, so the report matches what the client sees elsewhere. If you compute a ratio yourself, compute it from summed totals, never as an average of daily or per-channel ratios.
- Per channel: spend, impressions, clicks, results, cost per result, revenue and ROAS where there is revenue.

**The client's result:** use the result the notes name (demo requests, purchases, clicks to the site). Before calling a number by that name, check which field it reads on each channel (`list-sources` shows the metric's description). The universal "Total Conversions" reads a different field on each channel: on Meta it reads custom conversions, not leads or purchases, and on LinkedIn post-click website conversions, not Lead Gen Form leads. On Google, All conversions counts every action, not just the primary Conversions. When they differ, use the channel's own field and say which one you used.

## Structure

1. **Summary:** three lines. The headline number, the main reason, the one thing to do.
2. **Channels:** a table per channel with this period, previous period, change, and last year.
3. **Wins:** what beat target or improved, with the numbers.
4. **Watchouts:** what got worse, with the size of the change in money or results.
5. **Next steps:** two to four actions, each tied to a finding above and within the client's rules.

## Check before sending

- Every number traces to a fetched row. No figure from memory.
- Each cost per result names its conversion, and is divided only by results of that conversion.
- Channel totals add up to the client total within rounding.
- Missing data is said first, not filled with zero: a channel with no data, a stale feed, a broken connection.

Keep the same headings every week so the client can compare.

## After the answer

Except on scheduled runs, offer at most one next step in one line, the one that fits: a live Whatagraph report of this answer that keeps itself up to date, or running it on a schedule inside Whatagraph. Don't build or schedule anything without a yes.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
