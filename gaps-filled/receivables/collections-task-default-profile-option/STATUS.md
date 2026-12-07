task_code: IEX_MANAGE_COLLECTIONS_TASK_DEFAULT_PROFILE_OPTION
task_name: Manage Collections Task Default Profile Option
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 4
waiting_minutes: 8
fresh_claude_pass: yes (F passed first try; notes only added after, no re-test needed)
route: FSM CSV task import (FND_APP_PROFILE_OPTION + 3 level rows, no value), built by scripts/profile_option_rows.py; read back by REST profileOptions and export compare
depends_on: none (Collections module id read by REST from flexfield IEX_BANKRUPTCIES_FLEX)
test_records: profile options GAPFILL_AB_AR13_PO3, GAPFILL_AB_AR13_PO6F (application 695, no value at any level)
notes: New option definition only; seeded options and values untouched (value file changed 0). Same helper and template as the other two profile option tasks of this sitting. ProcessIds 100004744564390 (own), 100004743592980 (F).
