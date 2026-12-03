task_code: AR_MANAGE_RECEIVABLES_LOOKUPS
task_name: Manage Receivables Lookups
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-12-03
minutes_to_write: 15
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (FSCRT_AM_GF_RLF first run; FSCRT_AM_GF_RLR after a wording fix)
route: FSM CSV task import (lookup type, code and translations); read-back by REST standardLookups
depends_on: module ID read live by REST
test_records: FSCRT_AM_GF_RL1, FSCRT_AM_GF_RLF, FSCRT_AM_GF_RLR
notes: The task export does not list new types (0 types before and after), so the read-back is REST. Module ID is read live from a seeded Receivables lookup type; which module the task's own screen filters on is unknown.
