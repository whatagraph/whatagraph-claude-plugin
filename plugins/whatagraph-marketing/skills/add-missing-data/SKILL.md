---
name: add-missing-data
description: 'Bring spend, revenue, leads or plans that live outside the connected ad platforms into Whatagraph so totals cover the whole budget: TV, radio, print, influencer, affiliate and retail media spend, revenue from a booking system, CRM or back office, media plans and targets. From a sheet, a file, rows sent from another system, or a new connection to a tool with an API. Use for "this spend isn''t in Whatagraph", "add our offline spend", "true ROAS", "connect a tool you don''t support", "bring in our media plan".'
---

# Add missing data

Answers are only as complete as the data behind them. When a client pays for media or earns revenue that no connected channel shows, blended ROAS, cost per customer and pacing are all wrong in the same direction. This playbook gets that data in, in the simplest way that will keep working.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## 1. Pin down what's missing

Ask once, in plain terms:

- What it is (spend, revenue, leads, a plan or targets), for which client, and over which period.
- What it should be added to: which existing sources make up the "total" it joins.
- Where it lives today: a spreadsheet, an export from a tool, a tool's name, or someone's inbox.
- How often it changes: once, monthly, or daily.
- The level of detail needed: per day or per month, per campaign or channel or in total.

Check first that it isn't already connected under another name (load `whatagraph-sources-and-data`). Many tools are native channels.

## 2. Pick the simplest way in

| Situation | Way in | Whatagraph skill |
|---|---|---|
| Lives in a Google Sheet, or changes monthly | Connect the sheet as a source | `whatagraph-integrations-admin` |
| A one-off export (CSV or Excel) | Upload it as a file source | `whatagraph-sources-and-data` |
| Another system can send rows on a schedule | Push rows to a Custom API source | `whatagraph-custom-api` |
| A tool with an API, data that updates daily, no native connector | Build a connection from the tool's API docs (Smart Source, early access). Not available in ChatGPT: there, use a sheet or a Custom API source instead | `whatagraph-dynamic-integrations` |

Say why you picked it. A sheet someone has to update by hand goes stale; a connection doesn't, but takes longer to set up.

## 3. Make it line up with the ad data

Before anything is joined:

- **Dates:** a source you fill yourself takes one row per day. For a monthly figure, either put it on the month's first day (exact by month, empty on other days) or spread it evenly over the month's days (smooth, approximate by day and week). Pick by how it will be read, and tell the user which, because a monthly figure can't become real daily data.
- **Currency** matches the client's reporting currency, or is converted.
- **Names** that will be matched (campaign, channel, location) are spelled the same way on both sides. Show mismatches.
- **Definitions:** spend is spend, revenue is gross or net as the client defines it. Write the definition down.

## 4. Put it to work

- To read it next to ad spend, blend it with the client's ad data on date (and campaign or channel where both have it), using `whatagraph-blends`. Then define the totals once with `whatagraph-custom-metrics`, for example total spend including offline, or ROAS on booking revenue.
- Fetch a recent period and show the result next to the numbers the user already knows. Ask them to confirm one figure before relying on it.
- If reading the blend fails, fetch both sources separately and combine them here, and tell the user the blend needs attention.

## 5. Keep it fresh

Tell the user how it will stay current and who updates it. For sheets and pushed data, the other playbooks check the latest date and say when a feed has stopped updating.

## Ground rules

- In the plan, name exactly which sources the new total adds up (for example "Brightsmile all paid" plus radio) and ask the user to confirm that list.
- Creating a source, a connection or a blend waits for the user's OK.
- Never type figures from a file or message into Whatagraph by hand; load them from the file or source so they can be traced.
- Building a connection from a tool's API is in early access. If it isn't available on the account, say so and use a sheet or pushed rows instead.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
