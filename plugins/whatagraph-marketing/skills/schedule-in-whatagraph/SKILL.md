---
name: schedule-in-whatagraph
description: 'Run a check or report on a schedule inside Whatagraph, so it keeps going when Claude is closed: a Whatagraph IQ agent runs the daily check, pacing or weekly summary at a set time and the results wait in Whatagraph. Use for "run this every morning", "check this every Monday", "schedule this", "send me this weekly", "keep an eye on this", "alert me when".'
argument-hint: "[what to run and when, optional]"
---

# Run it on a schedule in Whatagraph

Whatagraph IQ agents can run a prompt on a schedule, on Whatagraph's side. Each run starts a new conversation in Whatagraph with the result, so the check happens even when nobody has Claude open. This playbook sets that up for a job the user just ran or describes.

If this conversation can schedule its own tasks (some Claude apps can), mention it as the other option in one line: a Claude scheduled task runs these same playbooks with Claude, while a Whatagraph schedule runs inside Whatagraph for the whole team to see. Let the user pick; default to Whatagraph when they say "in Whatagraph" or want the team to see the results.

## Agree before creating

Ask in one message, with your suggestion for each, and wait for a yes:

1. **What runs.** Write the prompt the agent will get, self-contained: the client (by name), the sources or aggregated source, the date range in relative terms ("yesterday vs the 7 days before"), the result field on each channel and the currency, the target and known exceptions from the notes (brand terms, off-limits campaigns, fixed budgets), the checks themselves, and the answer format (open with "All clear" or "Needs a look (N)"). For a daily check, spell the checks out in the prompt: possible tracking breaks first (spend with zero results while it normally converts), campaigns that stopped delivering (check the connection before blaming the campaign), spend moves above about 50% at a level that matters, cost per result against the target, weekend and holiday dips treated as normal by comparing with the same weekday, fewer than 10 results treated as noise, and nothing changed in the ad accounts. The agent has no memory of this conversation, so everything it needs goes in the prompt.
2. **When.** A time and days, in the team's time zone. Suggest a sensible default: daily checks at 08:00 on weekdays, pacing on weekday mornings, weekly summaries on Monday at 09:00.
3. **Which agent.** Use a pre-made agent that answers data questions (find it with `list-agents`, by its description, such as the one that answers questions about marketing data) unless the team has its own agent for this client. Don't create a new agent unless the user asks for one.

## Create it

- Find the agent with `list-agents action=list` (search by what it does) and read it with `action=show`.
- Create the schedule with `manage-agent-schedules action=create`: the agent's id, a short name ("Acme Retail daily check"), the prompt, and a 5-field cron in the team's time zone (`0 8 * * 1-5` for weekdays at 08:00, `0 9 * * 1` for Mondays at 09:00).
- The schedule runs as the person who created it, with their access. Say so.
- Then list the schedules (`action=list`) to confirm it's there and show the next run.

Never change or cancel a schedule someone else created; only the creator can, and others can only pause it. Never schedule anything that changes ad accounts. Scheduled runs are read-only checks and reports.

## Getting the results somewhere

Results appear as conversations with the agent in Whatagraph. If the user wants them in Slack or by email, say that the agent can post there only when that connection is set up for the agent in Whatagraph, and don't set connections up from here. For a scheduled PDF of an existing report by email, the report's own automated delivery is simpler; offer it instead.

## When it can't be set up

If the agent or schedule tools are missing or refused, say that scheduled agents need IQ Agents on the team's Whatagraph plan or a role that can manage agents, and offer the Claude scheduled task instead if this app has one.

## Answer

One short block: what runs, when (with the time zone), which agent, where the results appear, and how to pause it (in Whatagraph, on the agent's schedules).

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
