task_code: PJC_MANAGE_CAPITALIZED_INTEREST_RATES
task_name: Manage Capitalized Interest Rates
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0; wrong sentence fixed, fresh R PASS on v1.0.1)
route: FSM CSV (PJC_CAPINT_RATE_NAME + translation), row written in full with an own expenditure type; read-back by second export
depends_on: PJF_MANAGE_EXPENDITURE_TYPES (own test expenditure type FSCRT_AA_GF_ET1)
test_records: FSCRT_AA_GF_CIR1 (100004744569844, own test); FSCRT_AA_GF_CIRF (ProcessId not kept by the stopped session) (stopped tester, not counted); FSCRT_AA_GF_CIR2F (100004744582182, fresh F (v1.0.0)); FSCRT_AA_GF_CIR2R (100004744582358, fresh R (v1.0.1))
notes: PFM batch 21 (sitting 11, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); rate name start 2026/01/01, expenditure type FSCRT_AA_GF_ET1. The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS; tester reported: the Step 2 expenditure-type check could not print its NOT FOUND branch (r[0] was read before the 'if r' test, so a missing type raised IndexError); 'held 0 rows before the test' read as the expected count; fixed and re-tested (R PASS). Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
