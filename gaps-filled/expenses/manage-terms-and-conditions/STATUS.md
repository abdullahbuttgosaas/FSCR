task_code: EXM_MANAGE_TERMS_AND_CONDITIONS_OF_EXPENSE_REIMBURSEMENT
task_name: Manage Terms and Conditions of Expense Reimbursement
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 9
minutes_to_test: 10
waiting_minutes: 6
fresh_claude_pass: yes (fresh F (v1.0.0) PASS, re-test R (v1.0.1) PASS; final round found no wrong sentence)
route: own task CSV flag N (export refused); rows loaded through other Expenses packages: FSM CSV lookups (EXM_MANAGE_AUDIT_LOOKUP_TYPES, FUN_APP_GENERIC_LOOKUP, type ORA_EXM_TERMS_AGRMT) then FSM CSV business-unit settings (EXM_MANAGE_CASH_ADVANCE_POLICIES: EXM_SETUP_OPTION ENABLE_TERMS_AGREEMENTS + EXM_ORG_SETTING TERMS_AGREEMENTS_MSG); REST standardLookups and organizations
depends_on: own GAPFILL test business units (GAPFILL_AB_B15_*); own lookup code in ORA_EXM_TERMS_AGRMT (made in part A of the skill)
test_records: GAPFILL_AB_E5_TC1 code (100004743499051) + GAPFILL_AB_B15_BU1 option and setting (100004743499066, own test); GAPFILL_AB_E5_TC2F code (100004743500248) + GAPFILL_AB_B15_BU2F (100004744457073, fresh F (v1.0.0)); GAPFILL_AB_E5_TC3R code (100004743500336) + GAPFILL_AB_B15_BU5R (100004743498650, re-test R (v1.0.1))
notes: Expenses batch 05 (sitting 3). Was 'neither' (flag N) and judged MEDIUM by the assessment: the route goes through two other tasks' packages. Own test: part A READBACK PASS (codes 2 -> 3), part B compare PASS (options 58 -> 59, settings 77 -> 78). Round F (v1.0.0) PASS but reported 2 wrong sentences: the RUN git check before the folder exists proves nothing, and the own-task check printed 'NO ZIP: run again into a new folder' while the skill says do not retry. Fixed in v1.0.1 (mkdir first; own message 'NO ZIP (expected for this task: do not retry)'; sub-folders made right after RUN). Round R (v1.0.1) PASS, no wrong sentence. Suggestions NOT applied: put the sub-folder mkdir inside the Placeholders RUN line; start the RUN commands with the export line; list the unzipped files in B1.
