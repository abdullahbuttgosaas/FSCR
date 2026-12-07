task_code: PJC_MANAGE_CAPITALIZED_INTEREST_RATE_SCHEDULES
task_name: Manage Capitalized Interest Rate Schedules
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (PJC_CAPINT_RATE_SCHEDULE + _VERSION + _MULTIPLIER), rows written in full, organization hierarchy read from the read-only business-unit options export; read-back by second export
depends_on: project organization hierarchy of the BU options (read only)
test_records: FSCRT_AA_GF_CIS1 (100004744568913, own test); FSCRT_AA_GF_CISF (100004743603003, fresh F (v1.0.0))
notes: PFM batch 20 (sitting 10, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); version _V1 not compiled, no hierarchy (All Organizations), no multipliers. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
