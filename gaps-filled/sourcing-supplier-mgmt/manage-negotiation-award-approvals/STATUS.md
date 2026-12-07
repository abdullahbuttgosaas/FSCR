task_code: ORA_PON_MANAGE_NEG_AWARD_APPROVALS
task_name: Manage Supplier Negotiation Award Approvals
module: Sourcing and Supplier Management
status: tested
filled_by: AB
date: 2026-11-28
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (fresh F GAPFILL_AB_S5_AA2F PASS; no wrong sentence, suggestions only)
route: REST approvalRules (POST, child conditions + actions) through rest_call.py; ids read live from approvalTasks, participants, approvalAttributesLOV; helper procurement/scripts/approval_rule.py (unchanged)
depends_on: none (task 'Negotiation Award Approvals' rules upgraded from BPM: IsRulesUpgradedFlag True)
test_records: own GAPFILL_AB_S5_AA1 (participant Award header approval serial); fresh GAPFILL_AB_S5_AA2F (Award header approval serial2). Both disabled, condition Approval amount > 999999999999, action Automatic/Rejected, pending (never deployed). REST, no ProcessId.
notes: Sourcing batch 05 (sitting 3). Level 'neither': task CSV export refused (CSVExportImportSupportedFlag N), but the approval task 'Negotiation Award Approvals' is upgraded, so REST approvalRules works as for Procurement requisition approvals. A NEW disabled prefix rule is not unsafe. Task pending flag False -> True after the own rule (pending change, never deployed or discarded; REST has no DELETE). Read back by --readback-only: found 1 time each, EnabledFlag False. Suggestions NOT applied: say plainly 'use approvalAmount / AwardApprovalHeader' for a test rule; wrap calls in timeout 300; copy the participant name exactly (mixed case); why RUN is outside git; say the helpers live in procurement and common-features; repeat in the example that the pending flag may already be True; note the dry-run rule count before Step 3.
