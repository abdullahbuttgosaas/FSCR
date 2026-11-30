task_code: EXM_MANAGE_MERCHANT_CATEGORY_CODES
task_name: Manage Merchant Category Codes
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 3
minutes_to_test: 7
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, re-test R PASS on v1.0.1; final round found no wrong sentence)
route: FSM CSV (Financials generic lookup package: FUN_APP_GENERIC_LOOKUP + translation) + REST standardLookups/EXM_MERCHANT_CATEGORY_CODE/child/lookupCodes read-back
depends_on: none (seeded lookup type EXM_MERCHANT_CATEGORY_CODE)
test_records: GAPFILL_AB_E1_MCC1 (100004743491221, own test); GAPFILL_AB_E1_MCC2F (100004743491281, fresh F (v1.0.0)); GAPFILL_AB_E1_MCC3R (100004743493140, re-test R (v1.0.1))
notes: Expenses batch 01 (sitting 1). New code on seeded lookup type EXM_MERCHANT_CATEGORY_CODE through the Financials generic lookup package (code row + US translation row, ChangeSinceLastRefresh N, ModuleId read live from REST standardLookups/EXM_MERCHANT_CATEGORY_CODE); no type row needed. Own test PASS: 1 row processed, 0 failed; REST codes 14 -> 15, type unchanged; export compare PASS. Round F (v1.0.0, 5 testers, all PASS) reported wrong or unclear sentences: Step 3 said the result lines were 'the last lines' (three Total Objects lines follow); Step 1 said '5 files' but its command listed only the 4 CSVs; Step 1 'files may be empty' did not say earlier test codes show up; the card expense type worked example said 109 codes before (it was 108); '<L>' not explained. Fixed in v1.0.1 (all 5 skills share one template). Round R (v1.0.1, 5 testers): 5 of 5 PASS, no wrong sentence. Suggestions NOT applied (no wrong sentence; each would need a re-test): set FSCR/GAPS/RUN once as shell variables per block; add a step that lists the codes inside the payload ZIP before the import; say the import exits rc=0; a sign-in check before Step 1; note that export rows are fewer than REST codes because seeded codes are not exported. Minutes are this task's share of a 5-task batch that shared one skill template.
