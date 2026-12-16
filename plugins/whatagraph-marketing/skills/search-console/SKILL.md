---
name: search-console
description: 'Google Search Console on Whatagraph: organic clicks, impressions, CTR and position by query, page, country and device, brand vs non-brand, pages and queries losing traffic, and quick-win keywords. Use for SEO and organic search questions, such as "how is organic search", "which pages lost traffic", "what do people search to find us", "SEO quick wins".'
argument-hint: "[site or question, optional]"
---

# Google Search Console

Field knowledge for Search Console sources in Whatagraph. Use it alongside the playbook for the job. Read only.

Load `fetching-marketing-metrics` before the first fetch. Confirm each field id with `list-sources` (`list_dimensions_and_metrics` with `filter`) for the report type, and copy it from there.

## Report types

Search Console sources have a report type per search surface: `web` (regular Google results, the default), `image`, `video`, `news`, `discover`, `googleNews`, and the generative AI ones (`webGenerativeAi`, `discoverGenerativeAi`). Use `web` unless the user asks about another surface.

## Fields to know

`clicks`, `impressions`, `ctr` and `position` (average rank), broken down by `query`, `page`, `country`, `device` and `date`. `brandedClassification` splits branded from non-branded queries using Google's own classification; use it, and the client's brand terms from the notes, before judging SEO.

## Pitfalls

- **Row limit:** Whatagraph reads Search Console's top rows, up to 25,000, in Search Console's own order (by clicks). When a result is marked truncated, its totals and rankings cover only the rows read. Narrow by page, country or a shorter range before ranking by impressions or position.
- **Query totals are lower than page totals:** Google hides rare and anonymised queries, so the sum of queries is less than the site's clicks. Never present the query sum as total organic clicks; fetch without the query dimension for the total.
- **Average position** is impression-weighted and doesn't add up across rows. Recalculate it from a single fetch for the range.
- **Brand vs non-brand:** split queries by the client's brand terms from the notes before judging SEO. Brand clicks track brand demand, not SEO work.
- **Delay:** Search Console data lags 2 to 3 days. Don't report the last 2 days as a drop.

## Quick wins

Queries on positions 5 to 15 with high impressions and below-average CTR are the usual quick wins: a better title and description, or content that answers the query. Pages whose clicks fell more than 30% against the same period last year, with stable impressions, are losing on CTR; with falling impressions, on ranking.

## Answer

Lead with the trend (clicks and impressions against the previous period and last year), split brand from non-brand, then the pages and queries that explain it.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
