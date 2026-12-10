task_code: PJF_MANAGE_REPORTING_RESOURCE_BREAKDOWN_STRUCTURES
task_name: Manage Reporting Resource Breakdown Structures
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-08
minutes_to_write: 3
minutes_to_test: 8
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (RBS header + version + formats + elements + translations), round-trip copy of a working RBS under a new name (clone_rbs_package.py); read-back by second export
depends_on: none (an existing RBS to copy)
test_records: FSCRT_AA_GF_RBS1 (100004744570401, own test); FSCRT_AA_GF_RBSF (100004743605354) (stopped tester, not counted); FSCRT_AA_GF_RBS2F (100004743613710, fresh F (v1.0.0))
notes: PFM batch 21 (sitting 11, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); copy of Planning Resource: version 1, 5 formats, 6 elements (the element that names a person dropped). The first fresh test of the stopped session did not finish and is not counted; fresh test run again. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
