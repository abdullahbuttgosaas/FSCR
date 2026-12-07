# Changelog: Manage Supplier Negotiation Award Approvals

- 2026-11-28, batch-05 (AB with Claude, sitting 3). Version 1.0.0. Status: tested.
- Skill adapted from procurement/manage-requisition-approvals (same helper approval_rule.py, task name, participant and attribute changed).
- Test records: own GAPFILL_AB_S5_AA1 (participant Award header approval serial); fresh GAPFILL_AB_S5_AA2F (Award header approval serial2). Both disabled, condition Approval amount > 999999999999, action Automatic/Rejected, pending (never deployed). REST, no ProcessId.
- Fresh test: yes (fresh F GAPFILL_AB_S5_AA2F PASS; no wrong sentence, suggestions only)
- Tester suggestions NOT applied (no wrong sentence was found, so no re-test needed): say plainly 'use approvalAmount / AwardApprovalHeader' for a test rule; wrap calls in timeout 300; copy the participant name exactly (mixed case); why RUN is outside git; say the helpers live in procurement and common-features; repeat in the example that the pending flag may already be True; note the dry-run rule count before Step 3.
