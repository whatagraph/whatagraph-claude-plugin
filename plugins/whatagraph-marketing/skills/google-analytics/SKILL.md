---
name: google-analytics
description: 'Google Analytics 4 on Whatagraph: sessions and users by channel group, source/medium and campaign, landing pages, key events and conversion rates, revenue, and Google Ads cost inside GA4. Use for any GA4 or website question, such as "how is website traffic", "which channel brings conversions", "landing page conversion rate", "why does GA4 show fewer conversions than the ads".'
argument-hint: "[property or question, optional]"
---

# Google Analytics 4

Field knowledge for GA4 sources in Whatagraph. Use it alongside the playbook for the job. Read only.

Load `fetching-marketing-metrics` before the first fetch. GA4 sources have no report type, and they keep GA4's own camelCase field names (`sessions`, `sessionSourceMedium`). Confirm each id with `list-sources` (`list_dimensions_and_metrics` with `filter`); a misspelt GA4 name fails rather than falling back.

## Fields to know

- **Traffic:** `sessions`, `totalUsers`, `newUsers`, `engagedSessions`, `engagementRate`. The universal "Visits" reads `sessions`.
- **Key events (conversions):** `conversions` is the total of every key event; the universal "Total Conversions" reads it. One key event is `keyEvents:<event name>` (for example `keyEvents:purchase`, `keyEvents:generate_lead`), and its rate is `sessionConversionRate:<event name>`. Use the event the client counts as a result, never the total, unless they ask for it. Find the events with `filter: "keyEvents:"`.
- **Revenue:** `purchaseRevenue` (purchases only) and `totalRevenue` (purchases plus subscriptions plus ad revenue; the universal "Revenue" reads it). Use purchase revenue for ecommerce ROAS.
- **Where traffic came from:** `sessionDefaultChannelGrouping` (Paid Search, Paid Social, Organic Search, Direct, Email, Referral...), `sessionSourceMedium`, `sessionCampaignName`.
- **Pages:** `landingPage` (path of the first page) or `landingPagePlusQueryString`.
- **Ads cost in GA4:** `advertiserAdCost` covers linked Google Ads and imported cost only. Don't use it as total ad spend.
- **Events:** `eventName` with `eventCount` counts every event, page views included. Filter to one event before using it as a result.

Users and rates are not plain sums across days or rows (`list-sources` marks them). Re-fetch for a new range.

## Pitfalls

- **GA4 vs ad platforms:** GA4 uses data-driven or last-click attribution, ignores view-through conversions and loses users who decline cookies. Expect it to show fewer conversions than Meta and somewhat fewer than Google Ads. A gap above about 30%, or a gap that opens suddenly, is a tracking question.
- **(not set) and Unassigned:** a large share of sessions in "Unassigned" or "(not set)" campaign means UTMs are missing or broken. Say how big the share is.
- **Recent days:** GA4 processes data for up to 48 hours. Treat yesterday as provisional.
- **Thresholding and sampling:** small breakdowns can be withheld or approximated by GA4. Prefer wider date ranges or fewer dimensions for small sites.
- **Key events changed:** marking an event as a key event applies from that day forward, so a step change in conversions can be a settings change. Check the dates before calling it a trend.

## Answer

Lead with what changed and where it came from (channel, page, campaign), then the numbers, and name the key event you used in plain words.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
