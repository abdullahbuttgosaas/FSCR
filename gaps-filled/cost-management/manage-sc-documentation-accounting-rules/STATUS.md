task_code: ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES
task_name: Manage Supply Chain Financial Orchestration Documentation and Accounting Rules
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 8
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0 PASS; v1.0.1 R PASS with one wrong sentence; v1.0.2 R2 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: none (an existing rule set is read as the copy source)
test_records: GAPFILL_AB_CM3_TA1 (own test, 100004743560289); GAPFILL_AB_CM3_TA2F (fresh F v1.0.0, 100004744521822); GAPFILL_AB_CM3_TA3R (R v1.0.1, 100004744527028); GAPFILL_AB_CM3_TA4R (R2 v1.0.2, 100004744526544)
notes: Cost Management batch 03 (sitting 2). New helper scripts/ta_rule_set_rows.py. Fresh F PASS but had to list source rule sets with own code: v1.0.1 adds --list. R PASS but found a wrong sentence (log objects are the rule set and its Document object, not the translation): fixed v1.0.2; R2 PASS, no wrong sentence. Compares PASS (own: rule sets 3 -> 4, document lines 36 -> 48, translations 3 -> 4; F: 4 -> 5, 48 -> 60; R: 5 -> 6, 60 -> 72; R2: 6 -> 7, 72 -> 84; existing changed 0). no REST read-back used (no resource name tried). Minutes are batch shares.
