task_code: ORA_CE_CREATE_CASH_POSITIONING_REPORT
task_name: Create Cash Positioning Report
module: Cash Management
status: screen-only
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 2
waiting_minutes: 3
fresh_claude_pass: n/a (screen-only, nothing created)
route: none (no FSM CSV, no REST resource); Cash Positioning work area only
depends_on: cash positioning set up (options, groupings, cube)
test_records: none
notes: Cash Management batch 04 (sitting 2). screen-only. Proof (read only): (1) FSCR read-only export of ORA_CE_CREATE_CASH_POSITIONING_REPORT on 2026-11-30 and again on 2026-12-01: 'CSVExportImportSupportedFlag is N for ORA_CE_CREATE_CASH_POSITIONING_REPORT', no ZIP. (2) REST GET, all HTTP 404: on 2026-11-30 cashPositions, cashPositioningReports, cashForecasts, cashPositioningOptions, cashPositioningTransactionGroupings; on 2026-12-01 again cashPositions, cashPositioningReports, cashPositioningReport, cashForecasts, cashPositioningOptions, cashPositioningTransactionGroupings, cashPositionReports, cashPositioning, cashForecastingOptions, cashPositioningDimensions. (3) Oracle Financials 26D 'All REST Endpoints': no cash positioning resource (C section goes Cash Pools then Chart of Accounts Filters; assessment 2026-11-30). (4) Oracle docs: the report is created and run in the Cash Positioning work area on the cube (setup overview 'How You Set Up Cash Positioning and Forecasting'); cash positioning is not set up on this environment (options and grouping exports 0 rows). Same reason in screen-only.csv.
