task_code: AR_MANAGE_RECEIVABLES_PROFILE_OPTIONS
task_name: Manage Receivables Profile Options
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 4
waiting_minutes: 8
fresh_claude_pass: yes (F passed; module id sentence fixed, R passed)
route: FSM CSV task import (FND_APP_PROFILE_OPTION + 3 level rows, no value), built by scripts/profile_option_rows.py; read back by REST profileOptions and export compare
depends_on: none (module id copied from the seeded option AR_USE_INV_ACCT_FOR_CM_FLAG)
test_records: profile options GAPFILL_AB_AR12_PO1, GAPFILL_AB_AR12_PO4F, GAPFILL_AB_AR12_PO7R (application 222, no value at any level)
notes: New option definition only; seeded options and values untouched (value file changed 0). Same helper and template as the other two profile option tasks of this sitting. ProcessIds 100004743596159 (own), 100004744564437 (F), 100004743596348 (R).
