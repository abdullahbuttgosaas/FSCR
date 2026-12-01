task_code: ORA_CE_MANAGE_CASH_POSITIONING_AND_FORECASTING_TRANSACTION_GROUPING
task_name: Manage Cash Positioning and Forecasting Transaction Grouping
module: Cash Management
status: written
filled_by: AB
date: 2026-12-01
minutes_to_write: 6
minutes_to_test: 0
waiting_minutes: 2
fresh_claude_pass: n/a (written, unsafe to test)
route: FSM CSV (ORA_CE_CP_TRANSACTION_GROUPING + ORA_CE_CP_DIMENSION_SOURCE)
depends_on: decision on the environment's cash positioning setup; ORA_CE_SPECIFY_CASH_POSITIONING_AND_FORECASTING_OPTION first on the setup page (GUESS: not a hard prerequisite)
test_records: none (not loaded)
notes: Cash Management batch 03 (sitting 2). written (unsafe to test). Which setting would change: a transaction grouping is a dimension of the environment's one cash positioning cube (Oracle table CE_CP_CUBE_DIMENSIONS); a test dimension would be part of that cube for everyone who later sets up or runs cash positioning. Why it cannot be put back: the CSV route has no delete, there is no old value to restore (export 0 rows: not set up), and once the cube is built the page is locked until all cube data is deleted (Oracle setup overview). Safe way tried: none exists (a new PREFIX grouping is still a dimension of the one shared cube). Also unknown: allowed InterfaceColumn slots and Source codes (not published; not readable by REST). What would make it safe: an environment where cash positioning is ours, or the owner's written OK. Skill steps from the export and Oracle's table docs, load steps GUESS.
