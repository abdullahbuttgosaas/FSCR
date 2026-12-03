task_code: PJF_MANAGE_EVENT_TYPES
task_name: Manage Event Types
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-01
minutes_to_write: 5
minutes_to_test: 10
waiting_minutes: 8
fresh_claude_pass: yes (fresh F PASS v1.0.0; Step 1 wording fixed; fresh R PASS v1.0.1, no wrong sentence)
route: FSM CSV (PJF_PROJECT_EVENT_TYPE + TRANSLATION; TAX_CODE empty), rows written in full; revenue category read by REST standardLookups/PJF_REVENUE_CATEGORY; read-back by second export (REST projectEventTypes: 404)
depends_on: an enabled revenue category code (PJF_REVENUE_CATEGORY; seeded ORA_OTHER used; manage-revenue-categories can add one)
test_records: FSCRT_AA_GF_EV1 (100004743531526, own test); FSCRT_AA_GF_EVF (100004743531761, fresh F (v1.0.0)); FSCRT_AA_GF_EVR (100004744489453, re-test R (v1.0.1))
notes: PFM batch 08 (sitting 4, AA). Own test PASS on the first try with rows written in full. Fresh F PASS v1.0.0; one wrong sentence (Step 1: export is empty) fixed in v1.0.1 with Step 5; fresh R PASS v1.0.1 with no wrong sentence. Own read-back: EV1, EVF, EVR in a new export.
