# Batch 08 result (Project Financial Management, sitting 4, AA, 2026-12-01)

## Time log
| Time | Step |
|---|---|
| 21:36-21:49 | PJT and PJR attachment categories: own test, skill, fresh F, wording fix, fresh R, own read-back (run together with batch 07; see `BATCH_07_RESULT.md`) |
| 21:39-21:40 | Read-only exports: Event Types (0 rows), Expenditure Types (8 types), Financial Plan Types (6 types) |
| 21:41-21:42 | Expenditure Types own test (round trip of a working type): IMPORT PASS, RESULT PASS |
| 21:44-21:46 | Financial Plan Types (round trip of a non-default type) and Event Types (rows written in full) own tests in parallel: both PASS |
| 21:46-21:47 | 3 SKILL.md files (one template) |
| 21:47-21:51 | 3 fresh F tests in parallel: all PASS; Event Types one wrong sentence, Financial Plan Types one out-of-date sentence + flag suggestion |
| 21:51-21:52 | Event Types and Financial Plan Types fixed (v1.0.1) |
| 21:51-21:55 | 2 fresh R tests: both PASS, no wrong sentence |
| 21:53-21:56 | Own read-back of every own, F and R record in new exports: all present |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Project Management Attachment Categories | tested | FSCRT_AA_GF_PTA1 (100004743531347) | PTAF (100004744490306) | PTAR (100004744490442) | 2 / 9 / 6 |
| Manage Project Resource Management Attachment Categories | tested | FSCRT_AA_GF_PRA1 (100004744488238) | PRAF (100004743530505) | PRAR (100004744490427) | 2 / 9 / 6 |
| Manage Expenditure Types | tested | FSCRT_AA_GF_ET1 (100004743530570) | ETF (100004743530884) | not needed (no wrong sentence) | 6 / 8 / 6 |
| Manage Financial Plan Types | tested | FSCRT_AA_GF_FP1 (100004743530678) | FPF (100004744488636) | FPR (100004744490779) | 6 / 12 / 8 |
| Manage Event Types | tested | FSCRT_AA_GF_EV1 (100004743531526) | EVF (100004743531761) | EVR (100004744489453) | 5 / 10 / 8 |
| **Total** | 5 tested | | | | **21 / 48 / 34** |

## Problems and findings
1. **Round trip works for expenditure types and financial plan types**: a working record copied unchanged under a new PREFIX name (only name, description, start date and risky flags changed) went in on the first try with blank audit columns. New helper `scripts/clone_record_package.py` copies the top row and every child row that points to it.
2. **Expenditure types**: the copy inherits the expenditure category, revenue category, unit of measure and classes of SOURCE; the import made 4 business objects (type, class linkage, set, tax code). Only the COMMON set row is kept.
3. **Financial plan types**: 7 business objects in the log. Never copy the default, approved or primary-forecast flags: Step 3 sets them to N (verified on FPR). FP1 and FPF were made before that change and keep the source's `PrimaryCostForecastFlag=Y`; 4 standard forecast types already have it Y, and neither record is default or approved, so no shared setting changed.
4. **Event types**: export empty (seeded types are not exported) and no REST resource (`projectEventTypes` returns 404); rows written in full were accepted on the first try with the revenue category read live from `PJF_REVENUE_CATEGORY`.
5. Fresh testers' fixes: Event Types Step 1 (export is not empty on a shared environment); Financial Plan Types worked-example count. Both re-tested (R) with no wrong sentence.

## Test records (all new, nothing existing changed)
- Attachment categories: PJT `FSCRT_AA_GF_PTA1`, `PTAF`, `PTAR`; PJR `PRA1`, `PRAF`, `PRAR`.
- Expenditure types (copy of a labor type, classes OT and ST, set COMMON, start 2026/01/01): `FSCRT_AA_GF_ET1`, `ETF`.
- Financial plan types (copy of a cost-only forecast type, default and approved N): `FSCRT_AA_GF_FP1`, `FPF`, `FPR`.
- Event types (invoice Y, revenue Y, revenue category ORA_OTHER, start 2026/01/01): `FSCRT_AA_GF_EV1`, `EVF`, `EVR`.

## What is left
Sitting limit reached (10 tasks). 159 open tasks; see `MODULE_RESULT.md`.
