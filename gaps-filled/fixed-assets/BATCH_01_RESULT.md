# Fixed Assets, batch 01 result (AB, sitting 1)

## Time log (2026-12-02)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Start session, read context, gap list, sign-in (waiting 2) | 17:35 | 17:47 | 12 |
| 18 read-only exports + REST probes (waiting) | 17:47 | 17:52 | 5 |
| Own tests (5 tasks; depreciation method needed 2 tries) | 17:50 | 17:58 | 8 working + 6 waiting |
| Skills written (5) | 17:52 | 18:00 | 8 |
| Fresh F tests (5 agents in parallel) | 17:58 | 18:04 | 6 |
| Lease lookups: 3 wording fixes, re-tests R (LL1R, LL2R, LL3R) | 18:04 | 18:33 | 6 working + 10 waiting |
| Cards, evidence, tracker | 18:30 | 18:35 | 5 |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| FA_MANAGE_BONUS_RULE | tested | FSM CSV | 9 | 3 | GAPFILL_AB_F1_BR1 (100004744494975); fresh BR1F (100004744496977) PASS |
| FA_MANAGE_CEILING | tested | FSM CSV | 8 | 3 | GAPFILL_AB_F1_CL1 (100004744497127); fresh CL1F (100004744496964) PASS |
| FA_MANAGE_DEPRECIATION_METHOD | tested | FSM CSV | 11 | 4 | try 1 100004744499070 refused (JBO-27040); GAPFILL_AB_1 (100004744500045); fresh GAPFILL_AB_F (100004744497269) PASS |
| FA_MANAGE_FIXED_ASSETS_LOOKUPS | tested | FSM CSV, REST read-back | 7 | 3 | GAPFILL_AB_F1_LK1 (100004744498049); fresh LK1F (100004744499283) PASS |
| ORA_FLA_MANAGE_LOOKUPS | tested | FSM CSV, REST + export read-back | 9 | 3 | GAPFILL_AB_F1_LL1 (100004744496903); fresh LL1F (100004744498168); R LL1R (100004744498377), LL2R (100004744499579), LL3R (100004744499769) PASS |

## Problems and findings
- **Depreciation method codes:** at most 12 characters (GUESS from the table), so test codes are PREFIX + 1 character. Two flags take one letter (Y/N); `NO` was refused with JBO-27040.
- **False IMPORT: FAIL:** for depreciation methods `read_import_log.py` prints FAIL when the last total line is "0 rows". Every object "Completed successfully" is the pass.
- **FA lookups:** the task export stays empty after the import, so REST `standardLookups` is the proof.
- **Lease lookups:** the compare printed the translation row (with the creating user name) as its key; fixed with a key on the translation file (v1.0.1). Then a literal `\n` (v1.0.2) and three misleading sentences (v1.0.3). Each fix was re-tested; the last re-test found no wrong sentence.
- The export holds fewer lookup codes than REST (4 vs 7). Only the +1 change matters.

## What is left
Nothing in this batch.
