---
name: google-ads
description: 'Google Ads on Whatagraph: which report type answers which question, the cost and conversion fields to trust, impression share lost to budget or rank, Performance Max, search terms, conversion actions, locations and schedules. Use for any Google Ads question, such as "how is Google Ads doing", "why did CPA go up on Google", "are we limited by budget", "PMax performance", "which conversion actions count".'
argument-hint: "[account or question, optional]"
---

# Google Ads

Field knowledge for Google Ads sources in Whatagraph. Use it alongside the playbook for the job (daily check, pacing, weekly report, search terms). Read only.

Load `fetching-marketing-metrics` before the first fetch. Field ids below are what Google Ads sources expose today; still confirm each one with `list-sources` (`list_dimensions_and_metrics` with `filter`) for the source and report type you use, and copy the id from there.

## Pick the report type first

Google Ads sources have about 70 report types, and `fetch-data` fails without one. Start from these:

| Question | Report type |
|---|---|
| Spend, results and efficiency by campaign, by day | `campaign` |
| Whole account totals | `customer` |
| Ad group or keyword detail | `ad_group`, `keyword_view` |
| Ads and their assets | `ad_group_ad`, `ad_group_ad_asset_view` |
| Search terms | `search_term_view` (Performance Max: `campaign_search_term_view`) |
| Which conversion action produced the results | `conversion_action` |
| Cities, regions, countries | `geographic_view`, `user_location_view` |
| Hour of day and day of week | `ad_schedule_view` |
| Landing pages | `landing_page_view`, `expanded_landing_page_view` |
| Performance Max asset groups and placements | `asset_group`, `performance_max_placement_view` |
| Shopping products | `shopping_performance_view` |

## Fields to know

- **Cost:** `metrics.cost_micros`. Despite the name, Whatagraph returns it in the account's currency, not in micros. Don't divide it.
- **Conversions:** `metrics.conversions` counts only actions set as primary (included in "Conversions"), which bidding optimises for. `metrics.all_conversions` adds secondary actions such as calls, directions and page views, and is usually much higher. Use primary Conversions as the client's result unless the notes say otherwise, and say which one you used.
- **Value:** `metrics.conversions_value` (primary) and `metrics.all_conversions_value`.
- **Conversion date:** `metrics.conversions_by_conversion_date` counts on the day the conversion happened; plain `metrics.conversions` counts on the day of the click. Recent days fill in later on click date, so the last 2 or 3 days look low. Say so instead of calling it a drop.
- **Budget or rank:** `metrics.search_budget_lost_impression_share` and `metrics.search_rank_lost_impression_share`, with `metrics.search_impression_share`. Budget lost over 10% on a campaign that converts at target means it's limited by budget; rank lost means bids or quality are the problem, and more budget won't help.
- **Campaign:** `campaign.name`, `campaign.status`, `campaign.primary_status` and `campaign.primary_status_reasons` (why it's limited or not serving), `campaign.advertising_channel_type` (SEARCH, PERFORMANCE_MAX, SHOPPING, DISPLAY, VIDEO, DEMAND_GEN), `campaign.bidding_strategy_type`.
- **Date:** `segments.date`.

Impression-share fields are averages and the conversion counts are not plain sums across ranges (`list-sources` marks them). Re-fetch for a new date range rather than adding rows.

## Pitfalls

- **Performance Max** mixes search, shopping, display and video in one campaign. Don't compare its CPA with a Search campaign's as if they were the same thing, and expect brand searches inside it.
- **Daily budget:** Google can spend up to twice the daily budget on a day and balances it over the month. A one-day spike isn't overspend on its own.
- **Learning:** a campaign whose bidding strategy changed in the last 7 to 14 days is still learning. Don't call it a failure.
- **Smart bidding with few conversions** (under about 30 a month) is noisy. Treat CPA moves on fewer than 10 conversions as noise.
- **Zero conversions with steady spend** on a campaign that used to convert is more often a broken conversion action or tag than a real collapse. Check the `conversion_action` report and the source's connection first.
- **Auto-tagging and GA4:** Google Ads and GA4 count conversions differently (attribution model, click date, counting). A gap of 10 to 30% is normal; more needs a tracking check.

## Answer

Lead with what changed and why, then the numbers. Name the report type and field behind every figure only if the user asks how you got it.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
