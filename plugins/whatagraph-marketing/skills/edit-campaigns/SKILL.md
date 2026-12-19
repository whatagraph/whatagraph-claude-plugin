---
name: edit-campaigns
description: 'Make changes in connected ad accounts through Whatagraph, with a person''s approval: pause or enable campaigns, ad sets, ad groups and ads, change budgets and bids, and add keywords or negative keywords, on Google Ads, Meta Ads, Microsoft Ads, Amazon Ads, TikTok, Snapchat, Reddit, LinkedIn and OpenAI Ads. Use for "pause these ads", "raise the budget", "add these negatives", "move budget to", "apply the changes", "undo that change".'
---

# Edit campaigns

Turn a decision into a change in the ad account, safely. Every change is shown first, approved by a person in the browser, logged, and can be undone.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## Before anything

1. **Know why.** A change should come from a finding: budget pacing, the daily check, a creative review, a search term review, or the user's own instruction. Restate the reason in one line.
2. **Check the account accepts changes:** `list-ad-campaigns` with `action=check_access` on the source. If it reports blockers, explain each one. Reconnecting only helps when the blocker says so. Team editors can't change ad accounts; a team admin or manager has to.
3. **Read what this channel can change:** `list-ad-campaigns` with `action=list_actions` lists each change as an `operation` and a `level` with its fields. The words are the same on every channel: an ad group is also a Meta ad set and a Snapchat ad squad, `status` is `enabled` or `paused`, and budgets and bids are in the account currency. Read the target's current state with `action=list` or `action=get` and its `level` (for example `level=ad_group` with `campaign_id`) to get the right ids.
4. **Check the client's rules** in the notes: campaigns that must never be touched, budget limits, who approves.

If ad changes aren't enabled for the team, say that campaign management is in early access and offer the change as a list the user can make in the platform.

If a preview is refused after `check_access` passed, read the error before explaining it. A message from the ad platform ("the user does not have permission…") means the login that connected the account can't change it: someone with edit rights on the ad account needs to reconnect it. Don't guess at roles or early access; quote the reason and offer the manual list.

## Preview, approve, apply

1. `manage-ad-campaigns` with `action=preview` for each change, with its `operation`, `level` and fields, for example `operation=set_daily_budget level=campaign campaign_id=123 daily_budget=40` or `operation=add level=negative_keyword campaign_id=123 keywords=["free"] match_type=PHRASE`. Show the user what will change: the object, the current value and the new value. Nothing is sent yet.
2. When the user wants to go ahead, call `apply`. From Claude or ChatGPT the change is stored for 24 hours and returns an approval link. Give the user the link: a signed-in team admin or manager approves it in the browser. Don't ask for a typed confirmation instead.
3. Follow up with `list-ad-campaigns` with `action=history` to confirm it was applied. If the provider didn't confirm, read the target again instead of sending the change twice.

## Limits to respect

- A budget can at most double in one change and within 24 hours, and can't fall by more than 90% in one change. Larger moves are steps over several days; propose the steps.
- Budget and bid inputs are in the account currency.
- Negative keywords take effect as soon as they're approved. Check each against active keywords first so it doesn't block terms that convert, and never exclude brand or product terms.
- Group related changes and explain them together, but preview each one.

## Undo

`manage-ad-campaigns` with `action=undo` and the change's id returns a preview of the reversal, approved the same way. Something that was created can only be undone within 24 hours while it's still paused and empty. A removal can't be undone, so say that before previewing one.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
