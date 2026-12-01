task_code: ORA_CE_SPECIFY_CASH_POSITIONING_AND_FORECASTING_OPTION
task_name: Specify Cash Positioning and Forecasting Options
module: Cash Management
status: written
filled_by: AB
date: 2026-12-01
minutes_to_write: 5
minutes_to_test: 0
waiting_minutes: 2
fresh_claude_pass: n/a (written, unsafe to test)
route: FSM CSV (ORA_CE_CP_OPTION + ORA_CE_CP_OPTION_TIME_DIM)
depends_on: decision on the environment's cash positioning setup; an accounting calendar and a transaction calendar
test_records: none (not loaded)
notes: Cash Management batch 04 (sitting 2). written (unsafe to test). Which setting would change: the one cash positioning options row of the environment (Oracle table CE_CP_OPTIONS: no ledger, business unit or legal entity column), today empty (export 0 rows in both files, 2026-11-30 and 2026-12-01). A load sets cash positioning up for everyone (extraction duration, reporting currency, balance code, calendars). Why it cannot be put back: no CSV delete, no old value to restore (test-and-restore impossible), and the row locks once a cube is built (only the Cash Position Data Deletion program unlocks it; no reset documented). Safe way: none (one row per environment, no PREFIX record possible). What would make it safe: an environment where cash positioning is ours, or the owner's written OK. Held back by AB as written only. Skill steps from the export and Oracle's docs; load steps GUESS.
