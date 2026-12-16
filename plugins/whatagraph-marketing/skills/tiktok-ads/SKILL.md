---
name: tiktok-ads
description: 'TikTok Ads on Whatagraph: spend, results and cost per result by campaign, ad group and ad, website purchases and ROAS, video views and frequency, Smart+ and GMV Max. Use for any TikTok Ads question, such as "how is TikTok doing", "TikTok CPA", "which TikTok ads work", "TikTok purchases".'
argument-hint: "[account or question, optional]"
---

# TikTok Ads

Field knowledge for TikTok Ads sources in Whatagraph. Use it alongside the playbook for the job. Read only.

Load `fetching-marketing-metrics` before the first fetch. Confirm each field id with `list-sources` (`list_dimensions_and_metrics` with `filter`) for the report type you use, and copy it from there.

## Report types

| Question | Report type |
|---|---|
| Spend and delivery by campaign | `BASIC_CAMPAIGN` |
| Results and cost per result | `BASIC_ADGROUP` or `BASIC_AD` |
| Age, gender, country | `AUDIENCE_CAMPAIGN`, `AUDIENCE_ADGROUP`, `AUDIENCE_AD` |
| Creative performance | `CREATIVE` |
| Smart+ campaigns | `SMART_PLUS_AD`, `SMART_PLUS_CREATIVE` |
| TikTok Shop (GMV Max) | `GMV_MAX_OVERVIEW` and the `GMV_MAX_...` types |

## Results are not available per campaign

TikTok returns `result`, `cost_per_result`, `conversion` and `cost_per_conversion` only at **ad group or ad** level, because one campaign can have several optimisation goals. At campaign level they come back empty or zero, and the universal "Total Conversions" (which reads `conversion`) does too. Fetch results from `BASIC_ADGROUP` or `BASIC_AD` and roll them up to campaigns yourself. Never report a campaign as "zero conversions" from the campaign report.

## Fields to know

- **Spend:** `spend` (the universal "Spend").
- **Results:** `result` (the ad group's optimisation goal), `conversion` (the secondary goal), with `real_time_...` versions counted on the day the conversion happened instead of the impression day.
- **Website purchases:** `complete_payment`, value `total_complete_payment_rate` (despite the name, it's the purchase value), ROAS `complete_payment_roas`.
- **Video:** video views and the 25/50/75/100% quartile views, `frequency`.
- **Objective:** `objective_type`.

## Pitfalls

- **Learning:** an ad group needs about 50 conversions a week to stabilise. Judge new ad groups after a week, not a day.
- **Creative wears out fast:** on TikTok a creative often fatigues within 1 to 3 weeks. Look at CTR and cost per result by ad over time.
- **App campaigns:** iOS results may come through SKAN fields (`skan_...`), delayed and partial. Say so when they're used.
- **Currency:** check the account currency before adding TikTok to other channels.

## Answer

Lead with cost per result against the target and the ads driving it, say that results come from ad group or ad level, then the numbers.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
