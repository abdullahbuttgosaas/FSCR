task_code: ORA_FV_MANAGE_FEDERAL_LOOKUPS
task_name: Manage Federal Lookups
module: General Ledger
status: tested
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FL1F pass, no wrong sentence)
route: FSM CSV import (FSCR Data Loader, task-routed), rows written in full; read back by REST
depends_on: none
test_records: FSCRT_SS_GF_FL1/FC1 (4503347), FSCRT_SS_GF_FL1F/FC1F (4503387)
notes: Built by a builder agent. The task export does not list user lookup types; REST standardLookups is the proof. Federal module id read live (the module most ORA_FV types use). Codes disabled. Minutes approximate.
