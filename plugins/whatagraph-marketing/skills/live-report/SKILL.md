---
name: live-report
description: 'Turn an answer into a live Whatagraph report or dashboard that refreshes its numbers every time someone opens it, and share it by link when asked. Use when the user wants a dashboard, a report to send a client or a boss, a link to share, "make this live", "can I share this", "build a dashboard from this", "send this to the client". Offer it at the end of any analysis with two or more charts.'
argument-hint: "[what to turn into a report, optional]"
---

# Live report from an answer

A chart in chat is a snapshot. A Whatagraph report reads the client's data again each time someone opens it, so it stays current for clients, leadership and recurring reviews. This playbook builds one from an analysis you just did, on the same sources and fields.

## When to offer it

- The user asks for a dashboard, a report, a link, or something to send.
- An analysis produced two or more charts or tables the user will want again (weekly review, pacing, an executive overview, a client update).

Offer it once, in one line, after the analysis: "Want this as a live Whatagraph report you can share? It keeps itself up to date." Don't offer it again in the same conversation if they say no.

## Before building, agree three things

Ask in one message, with your suggestion for each, and wait:

1. **Format.** A dashboard (one scrolling page, scanned at a desk), a client report (A4 pages, can be sent as a PDF), or slides (16:9 for a meeting). Default: dashboard for internal use, client report for a client. The format can't be changed afterwards.
2. **Where it lives.** The client's space. If the client has none, say so and suggest one, or use the team's main space if the user prefers.
3. **What goes on it.** List the sections in one short line each, taken from the analysis: headline numbers, the trend, the breakdown, the flags. Keep the same date range logic (for example "last 7 days vs the 7 before", not fixed dates) so it stays current.

## Build it

Load the server's playbooks with `load-skill` before the first write: `whatagraph-freeform-reports` for a dashboard, client report or slides, and `whatagraph-sharing` for links. For the familiar grid of widgets the team already uses, load `whatagraph-reports` and `whatagraph-widgets` instead. They hold the tool calls and field rules; follow them.

- Bind every number to its source and field so it refreshes. Use the aggregated source or blend you read the analysis from, so the report and your answer agree. Never type a fetched number into the page as fixed text, except a written summary that says which period it describes.
- Use the field the analysis used for the client's result (the same conversion, the same currency). A report that shows a different number from your answer is worse than no report.
- Title it after its audience and purpose, for example "Acme Retail: paid media weekly".
- Check it after building: open it with the playbook's check step, compare two or three headline numbers with your analysis, and fix any block that doesn't draw.

## Sharing

Building the report doesn't share it. A share link is public to anyone who has it, so create one only when the user asks for a link, and say that in one line first. Offer a password (at least 12 characters) when the report is for a client, and say whether viewers can change the date range. Give back the share link, and separately the link to edit it in Whatagraph.

## When it can't be built

- If a report tool is refused for permissions, say the user's Whatagraph role can't create reports and who can (a team admin), then give the analysis as it is.
- If the team's plan doesn't include the feature, say so plainly and stop.
- Never create a space, source group or blend just to build the report without asking.

## Answer

One line saying what was built and where, the edit link, the share link if one was made, and what refreshes (every number) versus what doesn't (the written summary).

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
