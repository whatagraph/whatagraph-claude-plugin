---
name: get-started
description: 'First steps with Whatagraph data: what is connected, which clients and accounts exist, which combined sources, metrics and groupings are already set up, and what to ask first. Use for "get started", "what data do I have", "what can you see in Whatagraph", "which clients do we have", or when the Whatagraph tools are not connected yet.'
---

# Get started with Whatagraph data

Give the user a short map of their data and three questions worth asking next. Read only; change nothing.

## If the Whatagraph tools are missing

Say that the Whatagraph connector isn't connected in this conversation and how to add it: add the Whatagraph connector in the app's connector settings (server address `https://mcp.whatagraph.com/mcp`), then sign in with a Whatagraph account. Stop there.

## Build the map

Load `exploring-account-data` and `whatagraph-sources-and-data` with `load-skill` before the first call. They hold the tool calls and field rules. This playbook decides what to show.

1. **Channels and accounts.** Group connected sources by channel and count them. Report broken connections first, by name, with the fix: reconnecting happens in the Whatagraph app.
2. **Clients.** Use spaces and source tags to say which accounts belong to which client. If neither is set up, say so; it decides how the other playbooks find "a client".
3. **What is already organized.** List aggregated sources (source groups), blended sources (blends), custom metrics and custom dimensions, with a one-line description of each. These are what make answers agree across people, so they come before raw accounts in every other playbook.
4. **Gaps.** Point out what would make the next answers better, at most three: a client with several ad accounts and no aggregated source, ad spend and revenue in different sources with no blend, a ratio such as ROAS or CPL that has no saved definition, campaign names that encode brand, region or funnel stage with no grouping. Offer to set them up. Describe the fix in plain words; never show skill names to the user.

## Close with three questions

Suggest three questions this account can answer now, drawn from what is connected, for example pacing if there are budgets in the notes, a daily check if there are ad accounts, a weekly report for the biggest client. Add one line on what else works here: any answer can become a live Whatagraph report with a share link, a check can run on a schedule inside Whatagraph, a tracking check says whether the conversion numbers can be trusted, and with several clients "how are all my clients doing?" sweeps every account at once.

## Ground rules

- Use names, not ids, when talking to the user.
- Don't fetch performance data here unless the user asks; this is a map.
- Keep it to one screen: a short table per section, no long prose.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
