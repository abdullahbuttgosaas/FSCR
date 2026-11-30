task_code: EXM_LINK_CORPORATE_EXPENSE_POLICIES
task_name: Link Corporate Expense Policies
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 7
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, no wrong sentence; no re-test needed)
route: own task CSV flag N (export refused); rows loaded through FSM CSV business-unit settings (EXM_MANAGE_CASH_ADVANCE_POLICIES: EXM_SETUP_OPTION ENABLE_TA_URL + EXM_ORG_SETTING TERMS_AGREEMENTS_URL); REST organizations
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*)
test_records: GAPFILL_AB_B15_BU3 option + link https://example.invalid/gapfill-ab-e7-policy1 (100004743500477, own test); GAPFILL_AB_B15_BU4F option + link https://example.invalid/gapfill-ab-e7-policy2f (100004743497557, fresh F (v1.0.0))
notes: Expenses batch 07 (sitting 4). Was 'neither' (flag N, no REST) and judged NEEDS OUTSIDE INPUT by the assessment. Found: the corporate policy link is option ENABLE_TA_URL + setting TERMS_AGREEMENTS_URL (both set on the environment for all units; Oracle guide puts the corporate policy URL on the system options page). GUESS kept in the skill: that the link page saves these two codes (page not opened). Own test compare PASS (options 61 -> 62, settings 82 -> 83, URL stored as sent). Round F PASS, no wrong sentence. Suggestions NOT applied: add 'Total Objects Processed: 2' to Step 3; say counts in the worked example may differ; split the RUN mkdir and git check into a separate block; open the page once to make the GUESS lines VERIFIED.
