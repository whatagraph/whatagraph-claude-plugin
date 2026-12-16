---
name: meta-ads
description: 'Meta Ads (Facebook and Instagram ads) on Whatagraph: the right field for leads and purchases, attribution windows, reach and frequency, placements, ad sets and ads, creative fatigue and quality rankings. Use for any Facebook or Instagram ads question, such as "how is Meta doing", "cost per lead on Facebook", "why do Meta and GA4 disagree", "frequency too high", "which placement works".'
argument-hint: "[account or question, optional]"
---

# Meta Ads

Field knowledge for Meta Ads sources in Whatagraph. Use it alongside the playbook for the job. Read only.

Load `fetching-marketing-metrics` before the first fetch. Meta sources have no report type: campaign, ad set and ad level come from the dimensions you pick. Confirm each field id with `list-sources` (`list_dimensions_and_metrics` with `filter`) and copy it from there.

## The result field is the trap

The universal "Total Conversions" on Meta reads **total custom conversions**, not leads or purchases. Never report it as leads or sales. Pick the field that matches the campaign's goal:

| Goal | Field |
|---|---|
| All leads (forms on Meta plus website) | `lead|actions`, cost `lead|cost_per_action_type` |
| Lead form on Meta only | `onsite_conversion.lead_grouped|actions` |
| Website leads (pixel) | `offsite_conversion.fb_pixel_lead|actions` |
| Purchases from all sources | `omni_purchase|actions`, value `omni_purchase|action_values` (the universal "Revenue" reads this) |
| Purchase ROAS | `purchase_roas` |
| Link clicks and CTR | `link_click|actions`, `inline_link_click_ctr`, `cost_per_inline_link_click` |
| A custom conversion the client defined | `offsite_conversion.custom.<id>|actions`; find it with `filter` on its name |

Spend is `spend` (the universal "Spend" reads it). Dimensions: `campaign_name`, `adset_name`, `ad_name`, `objective`, `publisher_platform` (Facebook, Instagram, Audience Network, Messenger), `date`. The creative image is a `creative_url` dimension; to judge how an ad looks, use the creative review playbook.

## Attribution windows

Meta counts conversions within a click and view window (7-day click and 1-day view by default). The window is set by a saved filter with channel parameters, never by an ad hoc filter. `list-filters` with `action: list_parameters` shows the options. Without such a filter the account's own setting applies. When numbers have to match Ads Manager, ask which window the client uses, and say which window your numbers use.

## Reach and frequency

`reach` and `frequency` are deduplicated within one query. Never add reach across days, ad sets or accounts, and never average frequency across rows. Fetch the range you need in one call (without the date dimension) for a correct figure. Across accounts, give each account's reach and no combined number.

## Pitfalls

- **Meta vs GA4:** Meta counts view-through and cross-device conversions that GA4 never sees. Meta reporting 1.5 to 2 times GA4's number for the same campaign is common; it's a tracking question only above that, or when the trend diverges.
- **Learning phase:** an ad set needs about 50 results a week to exit learning. Don't judge new ad sets on their first days.
- **Budget level:** with campaign budget (Advantage+ campaign budget) Meta moves money between ad sets, so an ad set's share of spend is Meta's choice, not a setting.
- **Fatigue** shows as frequency rising while CTR falls over the same window, then cost per result rising. One number alone isn't fatigue.
- **Daily budget:** Meta can spend up to 75% over a daily budget on a day and balances it over the week.
- **Currency:** many Meta accounts bill in USD while the client reports in EUR. Convert before adding to other channels, and say so.

## Answer

Lead with what changed and why, name the result field you used in one plain phrase ("leads from forms and the website"), then the numbers.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
