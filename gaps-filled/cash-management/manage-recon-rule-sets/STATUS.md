task_code: CE_MANAGE_BANK_STATEMENT_RECONCILIATION_RULE_SETS
task_name: Manage Bank Statement Reconciliation Rule Sets
module: Cash Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (fresh F PASS on v1.0.0 with 1 wrong sentence (NextRuleOrder); fixed; re-test R PASS on v1.0.1)
route: FSM CSV (CE_RECONCILIATION_RULE_SET + ORA_CE_RECONCILIATION_RULE_SET_ITEM)
depends_on: CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES; CE_MANAGE_BANK_STATEMENT_RECONCILIATION_TOLERANCE_RULES (own test rules)
test_records: GAPFILL_AB_C2_RS1 with MR1/TL1 (100004743505263, own test); GAPFILL_AB_C2_RS2F with MR2F/TL2F (100004744460473, fresh F (v1.0.0)); GAPFILL_AB_C2_RS3R (100004744460555, re-test R (v1.0.1))
notes: Cash Management batch 02 (sitting 1). Own test PASS first try (sets 9 -> 10, items 9 -> 10). Sets are on no bank account. No REST resource. F found one wrong sentence: Oracle does not keep NextRuleOrder as sent (sent 2, read-back 3 on all sets made by CSV); fixed in v1.0.1. Suggestions NOT applied: inline rule-exists check; ZIP path in reports.
