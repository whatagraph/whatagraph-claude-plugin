---
name: tracking-check
description: 'Can the conversion numbers be trusted? Compares what each ad platform reports with GA4 and with the store or CRM, finds days of spend with zero results, implausible costs per result and missing UTMs, and gives a verdict. Use for "tracking check", "is my tracking broken", "the numbers don''t match", "why does Meta show more conversions than GA4", "conversions dropped to zero", before trusting any optimisation advice.'
argument-hint: "[client or date range, optional]"
---

# Tracking check

Answer "can we trust these conversion numbers?" for: $ARGUMENTS (default: every channel of the client, last 30 days). Read only. A tracking problem makes every other finding wrong, so this runs before advice when numbers look odd.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches, list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks.

Load `fetching-marketing-metrics` and `troubleshooting-data-issues` before fetching. For each platform, use its own playbook's field notes (Google Ads, Meta Ads, LinkedIn Ads, TikTok Ads, GA4) for which field carries the client's result.

## Checks

1. **Connections.** List each source's status first. A broken or expired connection returns zeros that look like a tracking failure. Name it and stop treating its numbers as real.
2. **Platform vs GA4, by day.** For each ad channel, compare its conversions with GA4 key events from the matching traffic (`sessionSourceMedium` or `sessionDefaultChannelGrouping`, for example google / cpc, Paid Social) for the same days. Use the specific key event the client counts, not GA4's total. Report the ratio per channel.
   - Normal: Google Ads within about 10 to 30% of GA4; Meta up to about 2 times GA4 (view-through and cross-device); LinkedIn and TikTok often well above GA4.
   - Problem: a ratio outside that band, or one that changes sharply on a date (that date is the lead).
3. **Back-end truth.** If the store or CRM is in Whatagraph (Shopify, WooCommerce, HubSpot, Salesforce, a sheet of bookings), compare orders, deals or bookings with GA4 and with the platforms. Platform conversions rising while orders stay flat means the platforms over-count. Gaps over 20% matter.
4. **Spend with zero results.** Campaigns that spent on 2 or more days with zero conversions while they usually convert, and campaigns spending steadily for a week or more with zero or almost zero results while similar campaigns convert. List them with the dates.
5. **Implausible cost per result.** A cost per lead or per purchase far below what the business could pay (for example a few euros per B2B lead, or more conversions than clicks) usually means a soft action such as a page view or a scroll is counted as the conversion. On Google, compare primary Conversions with All conversions; on Meta, check which action the result field reads.
6. **UTMs.** In GA4, the share of sessions under "Unassigned", "(not set)" campaign or Direct that jumped on a date when paid spend didn't change. Over 10% of paid-looking traffic unattributed means tags are missing or stripped by a redirect.

Do the arithmetic in code. Treat days with fewer than 10 conversions as too small to judge one by one; use weekly totals.

## Verdict

Open with one of:
- **Trustworthy**: gaps within the normal bands, no zero-result stretches, nothing implausible.
- **Use with caution**: one channel or one period is off; say which and how to read around it.
- **Broken**: a channel's conversions can't be used until fixed; say which decisions to hold off on.

Then a table: channel, platform conversions, GA4, back end (if any), ratio, status. Then the fixes in priority order, each in plain words (for example "check that the booking confirmation page still fires the Google Ads conversion tag; it stopped on 19 Nov"). Never change ad accounts or tracking settings from here.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
