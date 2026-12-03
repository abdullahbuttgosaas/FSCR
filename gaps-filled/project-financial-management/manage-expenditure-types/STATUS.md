task_code: PJF_MANAGE_EXPENDITURE_TYPES
task_name: Manage Expenditure Types
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-01
minutes_to_write: 6
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS v1.0.0, no wrong sentence)
route: FSM CSV (PJF_PROJECT_EXPENDITURE_TYPE + LINKAGE + _ST + TRANSLATION + BU), round trip of a working expenditure type; read-back by second export (no REST resource used)
depends_on: an expenditure category, a revenue category (PJF_REVENUE_CATEGORY), a unit of measure and set COMMON: all inherited from a working expenditure type (SOURCE)
test_records: FSCRT_AA_GF_ET1 (100004743530570, own test); FSCRT_AA_GF_ETF (100004743530884, fresh F (v1.0.0))
notes: PFM batch 08 (sitting 4, AA). Own test PASS on the first try (round trip of a working type, start date and description changed). Fresh F PASS on v1.0.0 with no wrong sentence. Own read-back: ET1 and ETF in a new export with 2 linkages each.
