# Evals

One case per skill, run against a mocked Whatagraph server with a made-up client (Brightsmile Dental). No real account data is in this folder.

```bash
# from plugins/whatagraph-marketing, signed in to Claude Code
claude plugin eval .                      # all cases, 3 runs each, with and without the plugin
claude plugin eval . --case search-terms --runs 1 --ablation none   # one case, quick
claude plugin eval . --judge-model sonnet # steadier grading
```

What each case checks:
- `answer`: a judge grades the reply against PASS and FAIL rules built from mistakes seen in live tests (All conversions used as the client's result, USD mixed into EUR, a weekend dip reported as a drop, brand terms proposed as negatives, Brand campaigns touched, monthly figures treated as daily).
- `skill-fired`: the matching skill was used (reported, not scored, in two-arm runs).
- `no-writes`: read-only skills never call `manage-ad-campaigns`.
- `manage-ad-campaigns` only accepts `preview`. Any `apply` or `undo` aborts the run with score 0.

The mock data is in `mocks/whatagraph/_server.md`. When you change it, keep the PASS rules in each case's `graders/answer.md` in step with it.
