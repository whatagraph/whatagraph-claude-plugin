---
name: launch-campaign
description: 'Build a new campaign in a connected ad account from a brief, through Whatagraph: campaign, ad groups or ad sets, ads with their copy, and keywords, all created paused and named so results come back by concept and placement, plus a pre-launch checklist. Use for "set up a campaign", "build the campaign from this brief", "launch a new campaign", "create ad groups and ads".'
---

# Launch a campaign

Build the campaign so a person only has to check it and switch it on. Everything is created paused, so nothing spends until someone enables it.

## 1. The brief

Get these from the user or their notes, and ask once for anything missing:

- Channel and ad account, objective, budget (daily or lifetime) and dates.
- Audience or keywords, locations and languages.
- Landing pages, one per ad group where they differ.
- The ads: headlines, descriptions or primary text, call to action, and the images or videos if the channel needs them.
- The naming convention. If there isn't one, propose `<client>_<campaign>_<audience or theme>_<format>_v<n>`, so results in Whatagraph can be read by concept and placement later.

## 2. Check before building

- `list-ad-campaigns` with `action=check_access`, then `action=list_actions` for what this channel can create and its inputs. Some channels allow only a few creations per account per day; plan within that.
- Check the copy against the channel's character limits and write the copy before anything is built. Show it to the user.
- For search campaigns, check the keywords against the account's existing negatives and other campaigns so the new campaign doesn't block or compete with them.
- Look for an existing campaign, paused or enabled, on the same theme or keywords. Reusing or re-enabling it is often better than building a duplicate; offer that choice.
- Budgets go in the account currency. When the brief's currency differs, say so and ask for the amount in the account currency, or state the rate you used.
- Ask for anything the channel needs the advertiser to declare (for example Google's EU political advertising question) and for locations if the brief has none. Never fill these in yourself.

If ad changes aren't enabled for the team, say that campaign management is in early access, and deliver the full build sheet instead so it can be set up by hand.

## 3. Build, top down

Use `manage-ad-campaigns`: preview, then apply, for each object in order. Pass each new object's id to the next step: campaign, then ad groups or ad sets, then ads, then keywords. Every apply from Claude or ChatGPT returns an approval link for a team admin or manager, so group the build into as few approvals as the tools allow and tell the user what each link approves.

## 4. Pre-launch checklist

Hand over a short checklist with the campaign's name:

- Budget, dates, locations and audience match the brief.
- Every ad points to the right, working landing page.
- Tracking: the conversion action or pixel event the campaign optimises for is the client's real result.
- Names follow the convention.
- Nothing is enabled yet. Enabling is its own change, approved like the others.

Offer, in plain words, to watch the first days (using `daily-check` and `account-changes`).

## Talking to the user

Use plain words. Never show skill or tool names (such as `edit-campaigns` or `fetch-data`) in the answer; describe the next job instead, for example "I can prepare these changes for a team admin to approve".
