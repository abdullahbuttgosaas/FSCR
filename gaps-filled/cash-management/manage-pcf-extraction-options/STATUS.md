task_code: ORA_CE_PCF_REVIEW_CASH_FORECASTING_DATA_EXTRACTION_OPTIONS
task_name: Review Predictive Cash Forecasting Data Extraction Options
module: Cash Management
status: written
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 0
waiting_minutes: 2
fresh_claude_pass: n/a (written, unsafe to test)
route: FSM CSV (ORA_CE_PCF_DATA_EXTRACTION_CONFIGURATION)
depends_on: ORA_CE_SPECIFY_CASH_POSITIONING_AND_FORECASTING_OPTION (the options row, CpOptionId); predictive cash forecasting opt-in; a weekly accounting calendar
test_records: none (not loaded)
notes: Cash Management batch 04 (sitting 2). written (unsafe to test). Which setting would change: the environment's one predictive cash forecasting extraction row (CE_CP_OPTIONS with PCF_SETUP_FLAG), today empty (export 0 rows), tied to the cash positioning options row (itself written-unsafe). Why it cannot be put back: no CSV delete, no old value to restore; Oracle advises against changing the weekly calendar after use. Safe way: none (one row per environment; needs the options row first). What would make it safe: an environment where forecasting is ours, or the owner's written OK. Skill steps from the export and Oracle's docs; load steps GUESS.
