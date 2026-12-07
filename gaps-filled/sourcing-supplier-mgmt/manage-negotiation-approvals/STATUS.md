task_code: ORA_PON_MANAGE_NEG_APPROVALS
task_name: Manage Supplier Negotiation Approvals
module: Sourcing and Supplier Management
status: tested
filled_by: AB
date: 2026-11-28
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (fresh F GAPFILL_AB_S5_NA2F PASS; no wrong sentence, suggestions only)
route: REST approvalRules (POST, child conditions + actions) through rest_call.py; ids read live from approvalTasks, participants, approvalAttributesLOV; helper procurement/scripts/approval_rule.py (unchanged)
depends_on: none (task 'Negotiation Approvals' rules upgraded from BPM: IsRulesUpgradedFlag True)
test_records: own GAPFILL_AB_S5_NA1 (participant Header approval serial); fresh GAPFILL_AB_S5_NA2F (Preapproval serial). Both disabled, condition Approval amount > 999999999999, action Automatic/Rejected, pending (never deployed). REST, no ProcessId.
notes: Sourcing batch 05 (sitting 3). Level 'neither': task CSV export refused (CSVExportImportSupportedFlag N), but the approval task 'Negotiation Approvals' is upgraded, so REST approvalRules works as for Procurement requisition approvals. A NEW disabled prefix rule is not unsafe. Task pending flag False -> True after the own rule (pending change, never deployed or discarded; REST has no DELETE). Read back by --readback-only: found 1 time each, EnabledFlag False. Suggestions NOT applied: add TID to the placeholders; a success line for each Step 1 call; advise a participant with 0 rules for tests; say to use the header approvalAmount, not line amounts; say 'stop and report' on 401 when the runner may not sign in; a worked-example row with the pending flag True -> True.
