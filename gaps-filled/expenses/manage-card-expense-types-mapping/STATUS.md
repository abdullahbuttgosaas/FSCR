task_code: EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING
task_name: Manage Corporate Card Expense Types Mapping
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 12
minutes_to_test: 9
waiting_minutes: 6
fresh_claude_pass: yes (fresh F (v1.0.0) PASS; no wrong sentence)
route: FSM CSV (expense template package: EXM_EXPENSE_TEMPLATE + EXM_EXPENSE_TYPE + EXM_CARD_EXP_TYPE_MAP, one import) + REST organizations and standardLookups EXM_CARD_EXPENSE_TYPE checks
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*); EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES (an own card expense type code)
test_records: GAPFILL_AB_E6_TPL1 + TYP1 + map GAPFILL_AB_E1_CET1 on GAPFILL_AB_B15_BU3 (100004743500274, own test (try 2; try 1 100004743500205 refused EXM_SUTEM_DFLT_CC_TYPE_ERR, created nothing)); GAPFILL_AB_E6_TPL2F + TYP2F + map CET2F on GAPFILL_AB_B15_BU4F (100004743500383, fresh F (v1.0.0))
notes: Expenses batch 06 (sitting 3). Try 1 refused the whole template: a template with card mapping on needs a default expense type (ExpenseTypeName); export after showed nothing created. Try 2 PASS: templates 22 -> 23, types 82 -> 83, maps 11 -> 12. Type with no account or ledger accepted on a unit with no ledger. Round F (v1.0.0) PASS, no wrong or unclear sentence; no re-test needed. Extra own load (prerequisite for the audit-rules-by-template re-test): GAPFILL_AB_E6_TPL3R + TYP3R + map CET3R on GAPFILL_AB_B15_BU5R, ProcessId 100004744457403, IMPORT PASS, read back 1 row. Suggestions NOT applied: tell testers to hide the local ZIP path when quoting; Step 1 count order differs from the builder's print order (PREF_AGNCY / PREFER_MAP); say setting a variable inside one call is fine.
