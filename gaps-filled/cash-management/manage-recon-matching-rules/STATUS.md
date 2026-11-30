task_code: CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES
task_name: Manage Bank Statement Reconciliation Matching Rules
module: Cash Management
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (CE_RECONCILIATION_RULE)
depends_on: none (new rule, in no rule set)
test_records: GAPFILL_AB_C1_MR1 (100004743500828, own test); GAPFILL_AB_C1_MR2F (100004743500917, fresh F (v1.0.0))
notes: Cash Management batch 01 (sitting 1). Own test PASS first try (25 -> 26, compare PASS). No REST resource (3 names 404). F PASS, no wrong sentence. MR1 and MR2F were later used in own test rule sets GAPFILL_AB_C2_RS1 / RS2F (batch 02, on no bank account). Suggestions NOT applied: print column count; say counts grow; say RUN must be empty; ZIP path in reports; compare caveat when others add rules.
