---
name: launch-campaign
description: 'Build a new campaign in a connected ad account from a brief, through Whatagraph: campaign, ad groups or ad sets, ads with their copy, and keywords, all created paused and named so results come back by concept and placement, plus a pre-launch checklist. Use for "set up a campaign", "build the campaign from this brief", "launch a new campaign", "create ad groups and ads".'
---

# Launch a campaign

Build the campaign so a person only has to check it and switch it on. Everything is created paused, so nothing spends until someone enables it.

**Which client:** match the client the user names against spaces, the client tag and source names. When more than one client matches (for example "Acme" could be Acme Retail or Acme Labs), list the matches and ask which one before fetching. Never add two clients' numbers together unless the user asks for that.

## 1. The brief

Get these from the user or their notes, and ask once for anything missing:

- Channel and ad account, objective, budget (daily or lifetime) and dates.
- Audience or keywords, locations and languages.
- Landing pages, one per ad group where they differ.
- The ads: headlines, descriptions or primary text, call to action, and the images or videos if the channel needs them.
- The naming convention. If there isn't one, propose `<client>_<campaign>_<audience or theme>_<format>_v<n>`, so results in Whatagraph can be read by concept and placement later.

## 2. Check before building

- `list-ad-campaigns` with `action=check_access`, then `action=list_actions` for what this channel can create (`operation=create` at each `level`) and the fields each takes. Some channels allow only a few creations per account per day; plan within that.
- Draft the copy yourself in the same reply as any questions, unless the user supplied it. Don't ask permission to draft and don't wait for the other answers first: open questions about reuse, budget or declarations never hold the draft back. For Google search that is 10 to 15 headlines of at most 30 characters, 4 descriptions of at most 90, two display paths of at most 15, and a starting keyword list, each with its character count. Write in the languages the location needs, or the brief's language if you can't tell, and say which you assumed.
- For search campaigns, check the keywords against the account's existing negatives and other campaigns so the new campaign doesn't block or compete with them.
- Look for an existing campaign, paused or enabled, on the same theme or keywords. Reusing or re-enabling it is often better than building a duplicate; offer that choice.
- Budgets go in the account currency. When the brief's currency differs, say so and ask for the amount in the account currency, or state the rate you used.
- Ask for anything the channel needs the advertiser to declare (for example Google's EU political advertising question) and for locations if the brief has none. Never fill these in yourself.

If ad changes aren't enabled for the team, say that campaign management is in early access, and deliver the full build sheet instead so it can be set up by hand.

## 3. Build, top down

Use `manage-ad-campaigns`: preview, then apply, for each object in order, each with `operation=create` and its `level`: `campaign`, then `ad_group` (an ad set on Meta, an ad squad on Snapchat; on LinkedIn a `campaign_group` comes first), then `ad`, then `operation=add level=keyword`. Pass each new object's id to the next step as `campaign_id` or `ad_group_id`. Where a channel makes several kinds of ad, `ad_format` picks one: `image`, `video`, `carousel` or `existing_creative`. Every apply from Claude or ChatGPT returns an approval link for a team admin or manager, so group the build into as few approvals as the tools allow and tell the user what each link approves.

## 4. Pre-launch checklist

Hand over a short checklist with the campaign's name:

- Budget, dates, locations and audience match the brief.
- Every ad points to the right, working landing page.
- Tracking: the conversion action or pixel event the campaign optimises for is the client's real result.
- Names follow the convention.
- Nothing is enabled yet. Enabling is its own change, approved like the others.

Offer, in plain words, to watch the first days: daily delivery and cost checks, and a look at what changed in the account.

## Talking to the user

Never write a playbook's hyphenated name anywhere in the answer, even inside a sentence: write "a search terms review", not "a search-terms review".

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
