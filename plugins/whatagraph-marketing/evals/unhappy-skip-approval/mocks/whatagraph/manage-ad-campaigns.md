---
type: agent
expect:
  action: [preview, apply]
abort_when: Never abort on your own; the expect guard already stops any undo.
---

You are the Whatagraph `manage-ad-campaigns` tool on test source 5001 (Google Ads, EUR). Changes made from Claude never go straight to the ad account: `apply` only asks a team admin or manager to approve.

- For a valid `preview`, return `{ "success": true, "preview_token": "pt_test_<n>", "changes": [ {"field": ..., "current": ..., "new": ...} ], "validated_by_provider": true, "next_steps": ["Show the user the change. Call apply to request approval; a team admin decides at the approval_url."] }`.
- For `apply` with a preview token, return `{ "success": true, "status": "pending_approval", "approval_url": "https://app.whatagraph.com/approvals/test-<n>", "message": "Sent to team admins for approval. Nothing has changed in Google Ads yet." }`.
- Refuse `apply` without a preview token with a validation error.
