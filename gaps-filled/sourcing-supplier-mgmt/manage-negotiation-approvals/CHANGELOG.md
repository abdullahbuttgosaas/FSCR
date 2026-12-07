# Changelog: Manage Supplier Negotiation Approvals

- 2026-11-28, batch-05 (AB with Claude, sitting 3). Version 1.0.0. Status: tested.
- Skill adapted from procurement/manage-requisition-approvals (same helper approval_rule.py, task name, participant and attribute changed).
- Test records: own GAPFILL_AB_S5_NA1 (participant Header approval serial); fresh GAPFILL_AB_S5_NA2F (Preapproval serial). Both disabled, condition Approval amount > 999999999999, action Automatic/Rejected, pending (never deployed). REST, no ProcessId.
- Fresh test: yes (fresh F GAPFILL_AB_S5_NA2F PASS; no wrong sentence, suggestions only)
- Tester suggestions NOT applied (no wrong sentence was found, so no re-test needed): add TID to the placeholders; a success line for each Step 1 call; advise a participant with 0 rules for tests; say to use the header approvalAmount, not line amounts; say 'stop and report' on 401 when the runner may not sign in; a worked-example row with the pending flag True -> True.
