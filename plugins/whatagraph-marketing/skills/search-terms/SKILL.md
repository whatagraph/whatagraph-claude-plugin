---
name: search-terms
description: 'Review Google Ads and Microsoft Ads search terms: wasted spend on terms that never convert, recurring words to exclude, terms that don''t fit the audience, new keyword ideas, and conflicts with existing keywords. Use for "search terms", "negative keywords", "wasted spend on search", "what are people searching", "keyword ideas".'
argument-hint: "[client or account, optional]"
---

# Search terms

Review search terms for: $ARGUMENTS (default: every Google Ads and Microsoft Ads account of the client, last 30 days). Read only.

Load `fetching-marketing-metrics` and `whatagraph-sources-and-data` before fetching. Search term data sits in its own report type on each channel; the skills say which.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## Inputs, from the notes or asked once

- Who the client sells to and who they don't.
- Brand, product and competitor terms that must never be excluded.
- The spend level that makes a term worth a look, and what counts as no conversions (zero, or close to zero).
- Campaigns the client says not to touch. Don't recommend keywords or negatives inside those.

## Analyse

First compare total search term spend with campaign spend. The gap is spend on terms the channel doesn't show. State it as a share, and say it can't be checked: it may hold any kind of query, so don't make claims about "all" search terms.

1. **Wasted spend:** terms above the spend level with no conversions, sorted by spend, with campaign, ad group and match type.
2. **Recurring words:** split terms into one, two and three-word phrases and total their spend and conversions. A word that recurs across many non-converting terms is a better negative than any single term.
3. **Audience fit:** label terms that point to the wrong audience (jobs, free, DIY, wrong location or product) with the reason. An IQ dimension can keep these labels for next time; offer it if the account is large.
4. **New keywords:** converting terms not yet added as keywords.
5. **Conflicts:** proposed negatives that would block a keyword you already bid on, or terms showing in two campaigns that compete with each other.

## Answer

Lead with the answer in one or two sentences: money on non-converting terms, the top recurring words, and whether anything should be excluded. Then up to three tables: negatives to add (term or phrase, match type, campaign or list, spend, reason), keywords to add, and conflicts. Leave out a table that would be empty and say "none" in one line instead. When nothing needs excluding, say so and keep the answer short. Never propose a brand or product term as a negative.

Recommend only. To add the negatives or keywords, hand over to `edit-campaigns`.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
