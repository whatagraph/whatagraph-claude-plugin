---
name: creative-review
description: 'Review ad creatives on Meta, Google, TikTok, LinkedIn and other channels by looking at the actual images next to their results: winners, losers, what the best ones share, fatigue, and ads that take most of an ad set''s budget. Use for "which ads are working", "creative fatigue", "which creatives to rotate", "why is this ad set spending on one ad", "creative analysis".'
argument-hint: "[client, channel or campaign, optional]"
---

# Creative review

Judge creatives for: $ARGUMENTS (default: the client's paid social accounts, last 30 days). Read only. To make new ads, the server skill `creating-ad-campaigns` covers production.

Load `fetching-marketing-metrics` and `generating-marketing-insights` (its creative framework) before fetching.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## Inputs

- **The KPI to rank by:** CPA or ROAS for sales and leads, CTR or cost per thousand for awareness. Take it from the notes or ask once.
- **Fatigue limits,** if the client has them. They differ by objective and audience, so the defaults below are only a start.

## Fetch and look

- Ad-level results with spend, impressions, reach, frequency, clicks (link clicks where the channel has them), results and cost per result, for the last 30 days split into two halves, plus the last 7 days.
- Look at the actual images with `view-creatives` using the source directly, with an image dimension and the ad name. Never judge a creative from its name or copy alone, and show each creative you discuss to the user as an image.
- Treat ads with the same creative under different names or ids as one when the notes or the image make that clear.

**The client's result:** use the result the notes name (demo requests, purchases, clicks to the site). Before calling a number by that name, check which field it reads on each channel (`list-sources` shows the metric's description). The universal "Total Conversions" reads a different field on each channel: on Meta it reads custom conversions, not leads or purchases, and on LinkedIn post-click website conversions, not Lead Gen Form leads. On Google, All conversions counts every action, not just the primary Conversions. When they differ, use the channel's own field and say which one you used.

## Judge

- **Enough data first:** don't rank an ad before it has meaningful spend and impressions for the client's scale. Say how many you set aside.
- **Winners and losers** by the KPI, within the same objective. What do the winners share that the losers lack: format, hook, offer, people or product, text density?
- **Fatigue** is a pattern on one ad over the same window, never one number: click rate falling, frequency rising, cost per thousand and cost per result rising. Compare the second half of the window with the first, and the last 7 days with the 30. For ads live less than the window, split the days they have been live into halves instead, and compute click rate and cost per click for each half per ad.
- **Budget capture:** one ad taking more than 60% of its ad set's spend. Check whether its results held up as its share grew. If they fell, the others never got a fair test.

Ads set aside for too little data get no verdict and no adjective (not "looks weak"): say only how much they spent and that they need more time.

## Answer

Open with the headline: how many ads reviewed, winners, losers, fatigued, and ads capturing budget. Then a table of flagged ads with spend, share of ad-set spend, KPI in each half, frequency, and the action: keep, rotate, pause, or give others budget. Then three observations about what works for this client, each with numbers. Show the images: embed each creative you discuss as a markdown image, `![ad name](url)`, using the URL that `view-creatives` returns, next to what you say about it.

Recommend; never change ads from here. To act, hand over to `edit-campaigns`.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
