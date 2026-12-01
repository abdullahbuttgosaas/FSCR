task_code: OKC_MANAGE_CONTRACTS_NOTE_TYPES
task_name: Manage Contract Note Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/ZMM_NOTE_TYPE/child/lookupCodes
depends_on: none (seeded lookup type ZMM_NOTE_TYPE, CustomizationLevel E)
test_records: GAPFILL_AB_PF3_NT1 (100004744483639, own test); GAPFILL_AB_PF3_NT2F (100004744484583, fresh F (v1.0.0))
notes: PFM batch 03 (sitting 2). New code in the seeded standard lookup type ZMM_NOTE_TYPE (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 65 -> 66, type unchanged: READBACK PASS; export compare PASS. Fresh tester notes (suggestions only, NOT applied): the row count lists only CSV files (XML needs ls); a ready variable block per step (CODE, MEANING, DESC, PREFIX, FSCR, GAPS, RUN); a check that RUN is empty; add a re-test row to the worked example.
