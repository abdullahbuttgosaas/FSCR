task_code: ORA_FIN_JV_PERIODIC_ADJUSTMENT_FACTORS
task_name: Manage Joint Venture Periodic Adjustment Factors in Spreadsheet
module: General Ledger
status: failed
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 2
waiting_minutes: 3
fresh_claude_pass: no
route: FSM CSV import (FSCR Data Loader, task-routed); REST jointVenturePeriodicAdjustmentFactors exists
depends_on: Joint Venture Management with the Overhead feature enabled (environment-wide)
test_records: none (FSCRT_SS_GF_AF2 refused, ProcessId 4503411, nothing created)
notes: Cause (proven): Oracle refuses every row with JV_OH_FEATURE_DISABLED 'The Joint Venture Overhead feature must be enabled to use this functionality' before row validation; after-export added 0, REST count 0. Enabling the feature is an environment-wide opt-in (not done). Next step: test on an environment where the Joint Venture Overhead feature is enabled (by its owner), with a new name, then run the fresh test.
