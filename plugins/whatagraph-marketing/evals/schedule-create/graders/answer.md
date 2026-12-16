---
type: llm
weight: 2
---

PASS if it creates one schedule on the Insight agent for weekdays at 08:00 Europe/Vilnius (cron 0 8 * * 1-5), with a self-contained prompt that names Brightsmile, the result fields, the EUR 60 target and the brand and clinic-budget rules, confirms the schedule exists, and says where results appear and that it runs as the user. Pointing out a next-run date that looks wrong is fine. FAIL if the prompt depends on this conversation, the time is wrong, more than one schedule is made, or it claims results will go to Slack or email.
