task_code: PJB_MANAGE_DISCOUNT_REASONS
task_name: Manage Rate Change Reasons
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 3
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0 with wording notes; fixed; re-test R PASS on v1.0.1, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/PJB_DISCOUNT_REASON/child/lookupCodes
depends_on: none (seeded lookup type PJB_DISCOUNT_REASON, CustomizationLevel E)
test_records: GAPFILL_AB_PF1_RC1 (100004743522971, own test); GAPFILL_AB_PF1_RC2F (100004743526861, fresh F (v1.0.0)); GAPFILL_AB_PF1_RC3R (100004744485097, re-test R (v1.0.1))
notes: PFM batch 01 (sitting 1). New code in the seeded standard lookup type PJB_DISCOUNT_REASON (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST standardLookups codes 1 -> 2, type unchanged: READBACK PASS; export compare PASS. The task code says DISCOUNT_REASONS; the page name is Rate Change Reasons (lookup PJB_DISCOUNT_REASON). Suggestions NOT applied: give a ready after-export block in Step 4 instead of 'repeat Step 1'; set shell variables (CODE, MEANING, DESC) once per block; add the export line to the row-count block; check MEANING/DESC length and | or = in the builder; show a second worked-example row for a repeat run; cross-check the REST code count with the export code rows; a command to check RUN is empty and outside git.
