task_code: ORA_FLA_MANAGE_LOOKUPS
task_name: Manage Lease Accounting Lookups
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (LL1F pass, fault fixed v1.0.1; LL1R pass, fault fixed v1.0.2; LL2R pass, wording fixed v1.0.3; LL3R pass, no wrong sentence)
route: FSM CSV (Financials generic lookup package), REST and export read-back
depends_on: an extensible lease lookup type (ORA_FLA_OBLIGATION_TYPE_CODE, level U)
test_records: GAPFILL_AB_F1_LL1, GAPFILL_AB_F1_LL1F, GAPFILL_AB_F1_LL1R, GAPFILL_AB_F1_LL2R, GAPFILL_AB_F1_LL3R (disabled codes)
notes: module key FinFunFlaCommon; compare needs a key on the translation file or it prints the creating user name; the export holds fewer codes than REST
