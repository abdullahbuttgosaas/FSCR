task_code: PJF_MANAGE_PROJECT_PRIORITY_VALUES
task_name: Manage Project Priority Values
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 3
minutes_to_test: 6
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0; tester found the Step 1 sentence about an empty export out of date; fixed; re-test R PASS on v1.0.1, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/PJF_PROJECT_PRIORITY_CODE/child/lookupCodes
depends_on: none (seeded lookup type PJF_PROJECT_PRIORITY_CODE, CustomizationLevel E)
test_records: GAPFILL_AB_PF1_PR1 (100004743526771, own test); GAPFILL_AB_PF1_PR2F (100004743526891, fresh F (v1.0.0)); GAPFILL_AB_PF1_PR3R (100004744484193, re-test R (v1.0.1))
notes: PFM batch 01 (sitting 1). New code in the seeded standard lookup type PJF_PROJECT_PRIORITY_CODE (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 3 -> 4, type unchanged: READBACK PASS; export compare PASS. Own after-export made no ZIP once (network); re-run into a new folder worked. The R tester saw the same once (SSL handshake timeout) and re-ran it as the skill says. Suggestions NOT applied: give a ready after-export block in Step 4 instead of 'repeat Step 1'; set shell variables (CODE, MEANING, DESC) once per block; add the export line to the row-count block; check MEANING/DESC length and | or = in the builder; show a second worked-example row for a repeat run; cross-check the REST code count with the export code rows; a command to check RUN is empty and outside git.
