task_code: ORA_GL_MANAGE_ENCUMBRANCE_TYPES
task_name: Manage Encumbrance Types
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 8
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (ET1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed)
depends_on: none
test_records: FSCRT_SS_GF_ET1 (4489827), FSCRT_SS_GF_ET1F (4489869)
notes: Test types disabled. REST encumbranceTypesLOV shows EnabledFlag as a boolean. Minutes approximate.
