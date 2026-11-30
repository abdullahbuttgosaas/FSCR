task_code: EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPE_MAPPING_RULES
task_name: Manage Corporate Card Expense Type Mapping Rules
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 7
waiting_minutes: 3
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (EXM_MAP_TYPE + translation + ORA_EXM_MAP_CODE) + REST standardLookups checks of the own codes
depends_on: EXM_MANAGE_STANDARD_INDUSTRIAL_CLASSIFICATION_CODES (own SIC code), EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES (own card expense type code)
test_records: GAPFILL_AB_E3_MAP1 (SIC1 -> CET1) (100004744454829, own test); GAPFILL_AB_E3_MAP2F (SIC2F -> CET2F) (100004743491740, fresh F (v1.0.0)); GAPFILL_AB_E3_MAP3R (SIC3R -> CET3R) (100004743491953, re-test R (v1.0.1))
notes: Expenses batch 03 (sitting 2). Own test PASS: 1 row processed, 0 failed, 2 objects; export compare PASS (map types 5 -> 6, translations 5 -> 6, code rows 1,910 -> 1,911). No card program uses the test rules. Round F (v1.0.0) PASS; tester noted Step 1 second block lacked the export line (shared template, fixed in v1.0.1). Round R (v1.0.1): PASS, no wrong sentence. Suggestions NOT applied: say the import waits for the result; say export counts are an example.
