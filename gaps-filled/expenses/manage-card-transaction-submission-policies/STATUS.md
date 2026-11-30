task_code: EXM_MANAGE_CORPORATE_CARD_TRANSACTION_SUBMISSION_POLICIES
task_name: Manage Corporate Card Transaction Submission Policies
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 4
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (EXM_ORG_SETTING, setting CC_TRX_AGE_LIMIT) + REST hcmRestApi organizations BU check
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*, Common Features test-business-unit)
test_records: GAPFILL_AB_B15_BU3 (CC_TRX_AGE_LIMIT 45) (100004743497296, own test); GAPFILL_AB_B15_BU4F (40) (100004743499088, fresh F (v1.0.0)); GAPFILL_AB_B15_BU5R (35) (100004744457165, re-test R (v1.0.1))
notes: Expenses batch 05 (sitting 3). Own test: 1 row processed, 0 failed; EXM_ORG_SETTING 76 -> 77, compare PASS. The task export holds only EXM_ORG_SETTING (all units' settings). Round F (v1.0.0) PASS but reported 2 wrong/unclear sentences: the RUN git check passes on a folder that does not exist yet (no 'create RUN first'), and Step 4 PASS did not prove the value. Fixed in v1.0.1 (mkdir first; value check with bu_rows.py on the second export; 'Total Objects Processed' line listed). Round R (v1.0.1) PASS, value check 1 row, no wrong sentence. Suggestions NOT applied: say whether --key BuName may be used when the unit has no other settings; say RUN must be empty is not checked; note the metadata XML is listed but never opened.
