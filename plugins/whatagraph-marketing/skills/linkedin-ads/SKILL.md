---
name: linkedin-ads
description: 'LinkedIn Ads on Whatagraph: spend, Lead Gen Form leads and cost per lead, website conversions, campaign groups, objectives and reach, with the right field for each. Use for any LinkedIn Ads question, such as "how is LinkedIn doing", "cost per lead on LinkedIn", "are LinkedIn leads any good", "LinkedIn vs Google for B2B".'
argument-hint: "[account or question, optional]"
---

# LinkedIn Ads

Field knowledge for LinkedIn Ads sources in Whatagraph. Use it alongside the playbook for the job. Read only.

Load `fetching-marketing-metrics` before the first fetch. LinkedIn sources have two report types: `ACCOUNT` (account totals) and `CAMPAIGN` (by campaign, with campaign group). Pass one. Confirm each field id with `list-sources` (`list_dimensions_and_metrics` with `filter`) and copy it from there.

## The result field is the trap

The universal "Total Conversions" on LinkedIn reads **post-click website conversions** (`externalWebsitePostClickConversions`). It does not include Lead Gen Form leads, which is where most B2B campaigns get their results. Pick the field that matches the goal:

| Goal | Field |
|---|---|
| Lead Gen Form leads | `oneClickLeads`, cost `costPerLead` |
| Leads the client qualified in LinkedIn | `qualifiedLeads`, cost `costPerQualifiedLead` |
| Leads with a work email | `validWorkEmailLeads` |
| Form opens and completion | `oneClickLeadFormOpens`, `leadFormCompletionRate` |
| Website conversions (Insight Tag) | `externalWebsiteConversions` |

Spend: `costInLocalCurrency` (account currency; the universal "Spend") or `costInUsd`. Objective: `campaign.objectiveType` and `campaign_group.objectiveType`. Reach: `approximateMemberReach`, available only for ranges up to 92 days and never addable across rows.

## Pitfalls

- **Expensive by design:** LinkedIn's cost per click and cost per lead are often 3 to 10 times Google's or Meta's. Compare LinkedIn with its own past and with lead quality from the CRM, not with other channels' CPL.
- **Lead quality:** form leads are cheap to submit. When the client has CRM data in Whatagraph, judge LinkedIn on qualified leads or pipeline, not raw leads.
- **Small numbers:** B2B accounts often get a handful of leads a week. Treat moves on fewer than 10 leads as noise and use 30 or 90 days.
- **Viral metrics** (`viral...` fields) count actions from people who saw a colleague's interaction. Leave them out unless the user asks.
- **Data lag:** LinkedIn can revise the last 1 or 2 days. Treat yesterday as provisional.

## Answer

Lead with cost per lead or per qualified lead against the client's target, name the lead field you used in plain words, then the numbers.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
