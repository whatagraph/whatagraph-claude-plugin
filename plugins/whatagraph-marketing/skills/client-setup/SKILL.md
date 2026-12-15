---
name: client-setup
description: 'Set up one view of a client''s marketing in Whatagraph so every answer uses the same numbers: roll many ad accounts into one source, put spend next to revenue or leads, define ROAS, CPA or CPL once, give fields one name across channels, and group campaigns by brand, region, product or funnel stage. Use for "set up a new client", "combine all our ad accounts", "blended ROAS", "total spend across channels", "group campaigns by", "one view of this client".'
---

# Set up one view of a client

Agencies lose hours reconciling the same client across ad platforms, analytics and the store or CRM. Whatagraph lets you do that once, in the data, so every later question, by anyone, reads the same totals. This playbook works out what the client needs and builds it with the user's OK.

Load the Whatagraph skill for each step with `load-skill` before calling its tools. Those skills hold the field ids, call order and limits. This playbook decides what to build and why.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## 1. Understand the client

Find the client's sources (space, tags or names; load `whatagraph-sources-and-data`). Ask once for anything missing that changes the build:

- Which accounts belong to the client, and whether any are shared with other clients.
- What counts as a result: purchases, leads, sign-ups, calls. Per campaign type if it differs. Check which field carries it on each channel; on Google, Conversions and All conversions differ.
- How campaign names are built, if they encode brand, region, product or funnel stage.
- Which currency the client reports in.

Check what already exists first (aggregated sources, blends, custom metrics and dimensions) and reuse it. Never build a second copy of something that exists under another name.

## 2. Propose the build, then wait

Show a short plan in plain words and build only after the user agrees. Pick from these, only what the client needs:

| Need | Build | Whatagraph skill |
|---|---|---|
| Several ad accounts, on one channel or many, read as one total with a split by channel and account | An aggregated source (source group) | `whatagraph-source-groups` |
| Spend next to revenue, leads or sessions from another source, matched by date or campaign | A blended source (blend) | `whatagraph-blends` |
| ROAS, CPA, CPL, cost per customer, defined once | A custom metric with a formula | `whatagraph-custom-metrics` |
| Cost in Google and Amount spent in Meta read as one Spend | A unified name (metadata metric or dimension) | `whatagraph-custom-metrics`, `whatagraph-custom-dimensions` |
| Campaigns split into brand and non-brand, regions, products or funnel stages | A condition dimension from naming rules, or an IQ dimension when names are messy | `whatagraph-custom-dimensions` |
| Accounts labelled by client, owner or region | A tag dimension | `whatagraph-custom-dimensions` |

Choosing between the two ways to combine sources: add up many accounts, or need it stored and fast, use an aggregated source. Match rows side by side, or need it live for today, use a blend. A cross-source ratio such as blended ROAS goes on top of the combined source, never on one channel.

## 3. Build and prove it

- Build in the order the skills say. Verify each piece with a real fetch for a recent period before building on it.
- An aggregated source needs a few minutes to fill after it's created. Say so, and check again before reading totals.
- For every formula, fetch its parts too and recompute it from the summed totals yourself. If the two disagree, report it and use your recomputed value. Never average a ratio across rows or channels.
- For a grouping, preview it on real campaign names and show the user five examples per group before saving.

## 4. Hand over

Tell the user what was built, by name, and what it answers: "Acme, all paid media" adds up 6 ad accounts across Google, Meta and LinkedIn; "Acme blended ROAS" is store revenue over that spend. Suggest they note the names and the client's rules in their project or notes, so later playbooks start from them.

## Ground rules

- Every build step waits for the user's OK. Show what will be created first.
- Edit what exists instead of deleting and rebuilding. A rebuild changes ids and detaches everything that used the old one.
- Don't invent field names, ids or conversions. Read them from the source.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
