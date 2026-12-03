task_code: ORA_PJT_MANAGE_VALUE_SETS
task_name: Manage Project Management Value Sets
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 5
minutes_to_test: 14
waiting_minutes: 9
fresh_claude_pass: yes (fresh F PASS v1.0.1; wording fixed; fresh R PASS v1.0.2, no wrong sentence)
route: FSM CSV (FND_APP_FLEX_VALUE_SET + ORA_FND_APP_FLEX_VALUE_SET_VALUE), ModuleId read by REST standardLookups; read-back by second export and REST valueSets
depends_on: none (needs the scope module's ModuleId, read live)
test_records: FSCRT_AA_GF_PTV1 (100004743552141, own try 1 with the PJT lookup types' ModuleId: created, REST shows it, but not in this task's export: wrong scope module); FSCRT_AA_GF_PTV2 (100004744500855, own test); FSCRT_AA_GF_PTVF (100004743558859, fresh F (v1.0.1)); FSCRT_AA_GF_PTV2R (100004744520415, re-test R (v1.0.2))
notes: PFM batch 10 (sitting 5, AA). Scope module PJF, not PJT (proven: try 1 with the PJT ModuleId was created but not listed; try 2 with the PJF ModuleId listed). Own test: 3 rows processed, 0 failed, IMPORT PASS; read-back PASS (export compare: value set +1, values +2, removed 0, changed 0, ModuleId matches; REST valueSets count 1 with 2 values). ModuleId read live from the 104 lookup types matching PJF_% (task scoped to PJF). Fresh F PTVF on v1.0.1 PASS; GMS re-tester then reported 2 wrong sentences in the shared template (hang rule, full-path rule): fixed in v1.0.2; fresh R PTV2R on v1.0.2 PASS, no wrong sentence. Own read-back of all records in a new export: all present with 2 values each.
