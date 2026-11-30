task_code: EXM_MANAGE_CORPORATE_CARD_USAGE_POLICIES
task_name: Manage Corporate Card Usage Policies
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 7
waiting_minutes: 4
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: FSM CSV (EXM_SUBMISSION_LIMIT) + REST hcmRestApi organizations BU check
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*, Common Features test-business-unit)
test_records: GAPFILL_AB_B15_BU1 (MISC 100/10/20) (100004743493770, own test); GAPFILL_AB_B15_BU2F (MISC 150/10/25) (100004743498432, fresh F (v1.0.0)); GAPFILL_AB_B15_BU5R (MISC 120/5/15) (100004743498639, re-test R (v1.0.1))
notes: Expenses batch 05 (sitting 3). Own test: 1 row processed, 0 failed; EXM_SUBMISSION_LIMIT 12 -> 13, compare PASS. Round F (v1.0.0) PASS but reported: RUN git check before the folder exists proves nothing; Step 3 list left out 'Total Objects Processed: 1'. Fixed in v1.0.1. Round R (v1.0.1) PASS, no wrong or unclear sentence. Suggestions NOT applied: '12 or more' rows; a reason for the 'project' folder rule; say --key BuName stops on any category row of the unit.
