task_code: ORA_EXM_MANAGE_PERSONAL_EXPENSE
task_name: Manage Personal Expense Categorization
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 4
minutes_to_test: 7
waiting_minutes: 3
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (ORA_EXM_PERSONAL_EXPENSE) + REST standardLookups check of the own code
depends_on: EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES (an own card expense type code)
test_records: EXM_CARD_EXPENSE_TYPE+GAPFILL_AB_E1_CET1 (100004743494530, own test); EXM_CARD_EXPENSE_TYPE+GAPFILL_AB_E1_CET2F (100004743491767, fresh F (v1.0.0)); EXM_CARD_EXPENSE_TYPE+GAPFILL_AB_E1_CET3R (100004743492687, re-test R (v1.0.1))
notes: Expenses batch 03 (sitting 2). Own test PASS: 1 row processed, 0 failed; export compare PASS (93 -> 94, only the own row added). Only own test codes are marked personal. Round F (v1.0.0) PASS but reported wrong/unclear sentences: Step 1 second block lacked the export line; builder key LookupCode vs real key LookupType+LookupCode not explained; '93 rows' wording. Fixed in v1.0.1; round R (v1.0.1): PASS, no wrong sentence. Suggestions NOT applied: say what to do when the prerequisite REST check gives rc not 0; wrap the conditional in the file-count script in brackets.
