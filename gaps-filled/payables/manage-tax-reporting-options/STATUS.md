task_code: AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS
task_name: Manage Tax Reporting and Withholding Tax Options
module: Payables
status: tested
filled_by: AK
date: 2026-12-07
minutes_to_write: 8
minutes_to_test: 8
waiting_minutes: 7
fresh_claude_pass: yes (fresh F failed on another BU's incomplete payment-term data; two over-broad sentences fixed; retest R passed, no wrong sentence)
route: FSM setup CSV import, AP_SYSTEM_PARAMETER.csv (update of a BU's Payables options row; test-and-restore) + ZX_CONFIGURATION_OWNER_TAX_OPTIONS.csv (not loaded); no REST resource
depends_on: a business unit with Payables options and complete payment-term set assignments
test_records: none created (test-and-restore of CombinedFilingFlag + IncomeTaxRegionFlag on one BU: N,N -> Y,Y -> N,N; final export equals the first)
notes: the two flags are a pair (alone each is refused: AP_DEPENDENT_MANDATORY_PTO / AP_DEPENDENT_DISABLE_TAX); a BU whose payment term set assignment is incomplete refuses any real change (AP_PMT_TERM_SETUP_INCOMPLETE); withholding and configuration owner options not changed live
