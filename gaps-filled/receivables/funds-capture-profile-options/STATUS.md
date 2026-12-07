task_code: IBY_MANAGE_PROFILES:_FUNDS_CAPTURE
task_name: Manage Profiles: Funds Capture
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 4
waiting_minutes: 8
fresh_claude_pass: yes (F passed first try; notes only added after, no re-test needed)
route: FSM CSV task import (FND_APP_PROFILE_OPTION + 3 level rows, no value), built by scripts/profile_option_rows.py; read back by REST profileOptions and export compare
depends_on: none (Payments module id read by REST from flexfield IBY_PAYMENT_METHODS)
test_records: profile options GAPFILL_AB_AR12_PO2, GAPFILL_AB_AR12_PO5F (application 673, no value at any level)
notes: New option definition only; seeded options and values untouched (value file changed 0). Same helper and template as the other two profile option tasks of this sitting. ProcessIds 100004744564354 (own), 100004744565296 (F).
