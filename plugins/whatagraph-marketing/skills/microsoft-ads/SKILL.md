---
name: microsoft-ads
description: 'Microsoft Advertising (Bing Ads) on Whatagraph: campaign, keyword and search term performance, conversions and ROAS, impression share lost to budget or rank, and comparison with Google Ads. Use for any Microsoft Ads or Bing Ads question, such as "how is Bing doing", "Microsoft Ads search terms", "Bing vs Google CPA".'
argument-hint: "[account or question, optional]"
---

# Microsoft Advertising

Field knowledge for Microsoft Advertising (Bing Ads) sources in Whatagraph. Use it alongside the playbook for the job. Read only.

Load `fetching-marketing-metrics` before the first fetch. Microsoft Ads fields use the platform's own PascalCase names (`Spend`, `Conversions`, `CampaignName`). Confirm each id with `list-sources` (`list_dimensions_and_metrics` with `filter`) for the report type, and copy it from there.

## Report types

| Question | Report type |
|---|---|
| Account totals | `account` |
| By campaign | `campaign` |
| By ad group, ad, keyword | `adgroup`, `ad`, `keyword` |
| Search terms | `search_query` |
| AI Max search terms and landing pages | `search_term_landing_page` |

## Fields to know

- **Spend:** `Spend` (the universal "Spend").
- **Conversions:** `Conversions` counts conversion goals included in conversions (the universal "Total Conversions" reads it). `AllConversions` adds goals excluded from it. `ViewThroughConversions` are separate and not in either. `ConversionsQualified` and `AllConversionsQualified` count qualified conversions. Use `Conversions` unless the notes say otherwise.
- **Value:** `Revenue` (the universal "Revenue") or `AllRevenue`, and `ReturnOnAdSpend` (or `AllReturnOnAdSpend`).
- **Budget or rank:** `ImpressionSharePercent`, `ImpressionLostToBudgetPercent`, `ImpressionLostToRankAggPercent`, plus top and absolute top versions. Budget lost over 10% on a campaign at target CPA means it's limited by budget.
- **Low quality:** `LowQualityConversions` come from clicks Microsoft filtered as invalid; leave them out.

## Pitfalls

- **Imported from Google:** many accounts are copies of the Google Ads account. Campaign names often match, so compare them side by side, but don't add Bing and Google rows that share a name without labelling the channel.
- **Smaller volume:** Microsoft usually runs 5 to 15% of Google's search volume. Small conversion counts are noise; use 30 days or more.
- **Audience Network:** search campaigns can serve on the Microsoft Audience Network. A sudden CPC drop with a conversion-rate drop often means more audience-network traffic.
- **Search terms** follow the same rules as Google: check brand terms and existing keywords before proposing negatives (the search terms playbook covers this).

## Answer

Lead with what changed and why, then the numbers, and compare with Google Ads only when the user asks or both run the same campaigns.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
