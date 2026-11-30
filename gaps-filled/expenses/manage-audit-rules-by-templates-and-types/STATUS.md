task_code: EXM_MANAGE_AUDIT_RULES_BY_TEMPLATES_AND_TYPES
task_name: Manage Expense Report Audit Rules by Expense Templates and Types
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 11
minutes_to_test: 10
waiting_minutes: 6
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (shared audit package: ORA_EXM_EXPENSE_TYPE_RULE_SET + EXM_EXPENSE_TYPE_RULE + ORA_EXM_EXPENSE_TYPE_AUDIT_RULE_SET_ASSIGN, one import) + REST organizations BU check
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*); EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING (an own expense template and type on the same unit)
test_records: GAPFILL_AB_E6_ATR1 on GAPFILL_AB_B15_BU3 (TPL1/TYP1, 999999 USD) (100004743497378, own test); GAPFILL_AB_E6_ATR2F on GAPFILL_AB_B15_BU4F (TPL2F/TYP2F) (100004743499463, fresh F (v1.0.0)); GAPFILL_AB_E6_ATR3R on GAPFILL_AB_B15_BU5R (TPL3R/TYP3R) (100004743498856, re-test R (v1.0.1))
notes: Expenses batch 06 (sitting 3). Own test: 3 objects Completed successfully, the log reader printed IMPORT: FAIL (its last row total is a 0 rows line); compare PASS: rule sets 2 -> 3, rule lines 2 -> 3, assignments 1 -> 2. Template and type come from the card expense types mapping skill. Round F (v1.0.0) PASS but reported that the shared log line ('judges the last status line of each object') disagreed with Step 3 (it judges the LAST row total and prints a false IMPORT: FAIL here). Line corrected in v1.0.1; round R PASS, no wrong sentence. Suggestions NOT applied: Step 3: say plainly 'the last A total line is the 0-row one; ignore it when 3 objects succeeded and 0 failed' (the 'counted inside another object' reason is a GUESS); show the builder's STOP text; counts will be higher than the example; let read_import_log.py judge by Total Objects Failed.
