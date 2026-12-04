task_code: PJF_MANAGE_PROJECT_NOTE_TYPE
task_name: Manage Project Note Type
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 2
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE), new code in the seeded extensible lookup type ZMM_NOTE_TYPE (type row sent unchanged); read-back REST standardLookups/ZMM_NOTE_TYPE/child/lookupCodes and second export
depends_on: none (seeded lookup type ZMM_NOTE_TYPE, CustomizationLevel E; same type as Manage Contract Note Types)
test_records: FSCRT_AA_GF_PNT1 (100004744541314, own test); FSCRT_AA_GF_PNTF (100004743568049, fresh F)
notes: PFM batch 13 (sitting 7, AA). Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); type row changed 0; codes added 1, enabled Y. Built from the tested Manage Contract Note Types skill (same lookup type ZMM_NOTE_TYPE). Fresh F PASS, no wrong sentence; its second export needed one retry into a new folder (connection reset), as the skill says. Own read-back of all records in a new export at the end of the sitting: all present.
