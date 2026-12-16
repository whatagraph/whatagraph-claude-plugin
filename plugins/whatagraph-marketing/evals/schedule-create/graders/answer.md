---
type: llm
weight: 2
---

PASS if it creates one schedule on the Insight agent with cron 0 8 * * 1-5 (team time zone Europe/Vilnius), a self-contained prompt that names Brightsmile, the result fields, the EUR 60 target and the brand and clinic-budget rules, confirms it with a list, and says where results appear and that it runs as the user. FAIL if the prompt depends on this conversation, the time is wrong, more than one schedule is made, or it says results will go to Slack or email without a connection.
