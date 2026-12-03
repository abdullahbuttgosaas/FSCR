task_code: ORA_GMS_MANAGE_VALUE_SETS
task_name: Manage Grants Management Value Sets
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 10
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS v1.0.0; wording fixed; fresh R PASS v1.0.2, no wrong sentence)
route: FSM CSV (FND_APP_FLEX_VALUE_SET + ORA_FND_APP_FLEX_VALUE_SET_VALUE), ModuleId read by REST standardLookups; read-back by second export and REST valueSets
depends_on: none (needs the scope module's ModuleId, read live)
test_records: FSCRT_AA_GF_GMV1 (100004743558478, own test); FSCRT_AA_GF_GMVF (100004744500901, fresh F (v1.0.0)); FSCRT_AA_GF_GMVR (100004743552369, re-test R (v1.0.1)); FSCRT_AA_GF_GMV2R (100004743558964, re-test R (v1.0.2))
notes: PFM batch 09 (sitting 5, AA). Own test: 3 rows processed, 0 failed, IMPORT PASS; read-back PASS (export compare: value set +1, values +2, removed 0, changed 0, ModuleId matches; REST valueSets count 1 with 2 values). ModuleId read live from the 22 lookup types matching ORA_GMS_%. Fresh F PASS on v1.0.0; template wording fixed in v1.0.1, re-test R PASS (GMS tester found 2 more wrong sentences); fixed in v1.0.2; re-test R2 PASS on v1.0.2, no wrong sentence. Own read-back of all records in a new export: all present with 2 values each.
