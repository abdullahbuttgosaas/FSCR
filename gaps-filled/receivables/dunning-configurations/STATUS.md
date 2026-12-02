task_code: IEX_MANAGE_DUNNING_CONFIGURATIONS
task_name: Manage Dunning Configurations
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 7
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_DNF, first run)
route: FSM CSV task import (IEX_DUNNING_PLAN, IEX_DUN_CONF_DETAIL, _TRANSLATION)
depends_on: an existing dunning letter template (by name)
test_records: FSCRT_AM_GF_DN1, FSCRT_AM_GF_DNF
notes: Test configurations are disabled (EnabledFlag N). No REST resource.
