# Expenses batch 01 result (sitting 1, 2026-11-30)

Module: Expenses. Filled by AB with Claude. Prefix `GAPFILL_AB_E1_`. Work folder outside the repo (`gw\expgf\s1`).

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Read context, assessment, gap list, helpers; my_gaps.csv and tracker | 16:40 | 16:58 | 18 (sitting set-up, not task time) |
| Sign-in (waiting, not task time) | 16:59 | 16:59 | 0.5 |
| Read-only exports of the 5 tasks (waiting) | 17:02 | 17:02 | 1 |
| Own live tests (card expense types first, 2 tries; then 3 in parallel; matching rules probe) | 17:02 | 17:09 | 7 |
| Builder and read-back helpers, skills from one template | 17:09 | 17:11 | 2 |
| Fresh round F (5 in parallel) | 17:11 | 17:14 | 3 |
| Wording fix v1.0.1; round R (5 in parallel) | 17:14 | 17:18 | 4 |
| Read back of all 15 codes by REST; cards, evidence, tracker | 17:18 | 17:24 | 6 |

## Tasks
| Task | Status | Working min | Waiting min | Test records (ProcessId) |
|---|---|---:|---:|---|
| Manage Corporate Card Expense Types | tested | 15 | 5 | CET1 (100004743492110; try 1 100004743491169 refused, nothing created), CET2F (100004744454202), CET3R (100004743492270) |
| Manage Merchant Category Codes | tested | 10 | 4 | MCC1 (100004743491221), MCC2F (100004743491281), MCC3R (100004743493140) |
| Manage MIS Industry Codes | tested | 10 | 4 | MIS1 (100004744444919), MIS2F (100004743491296), MIS3R (100004743491453) |
| Manage Standard Industrial Classification Codes | tested | 10 | 4 | SIC1 (100004743492162), SIC2F (100004743490761), SIC3R (100004743490966) |
| Manage Employee Matching Rules | tested | 11 | 4 | EMR1 (100004744444945, enabled), EMR2F (100004743493024, disabled), EMR3R (100004744454343, disabled) |

All codes start with `GAPFILL_AB_E1_`. Minutes are each task's share of the batch (one shared template, tests in parallel). Working = writing + own test + fresh tests; waiting = Oracle export/import/REST.

## Problems and findings
1. **Package:** the Expenses lookup tasks use the **Financials generic lookup** package (`FUN_APP_GENERIC_LOOKUP` + translation, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE` + translation), not the standard lookup package of Procurement and Sourcing. The code row is a top-level object: no type row is needed. `ViewApplicationId` 0, `SetCode` COMMON, `ModuleKey` EXM, `ModuleId` read live from REST `standardLookups/<TYPE>`. New helper `scripts\generic_lookup_package.py`.
2. **`ChangeSinceLastRefresh` is required** on the code and the translation rows: empty gives `JBO-27014 ... is required` (try 1, nothing created). Send `N`.
3. **REST `expand=lookupCodes` returns only 25 codes.** `EXM_CARD_EXPENSE_TYPE` has over 100; the first read-back showed a false "removed 1". Read `standardLookups/<TYPE>/child/lookupCodes?limit=500` instead (new helper `scripts\lookup_readback.py`). The full read proved every earlier code was still there.
4. **Level S does not stop the CSV:** `EXM_EMP_MATCH_RULE` is `CustomizationLevel S`, yet the import accepted a new code. A new matching rule code has no matching logic behind it (GUESS), so its skill loads test codes **disabled**. Our own `EMR1` was loaded enabled before that rule; no card program uses it.
5. **Log reader:** the Expenses import logs hold progress lines (`Status: In progress`, `A total of 0 rows were processed`). The Expenses copy of `read_import_log.py` judges the last status per object and the last row total.
6. **Wording:** round F (5 of 5 PASS) found wrong or unclear sentences in the shared template (Step 3 "last lines", Step 1 "5 files" not shown, empty-export wording, one worked-example count 109 instead of 108). Fixed in v1.0.1; round R: 5 of 5 PASS, no wrong sentence. Suggestions not applied are on each card.
7. The Travel Policy Lookup Types task exports **all** Expenses lookups (module scope): its imports must not overlap with the other lookup tasks (done in batch 02 after round R).

## What is left
Batch 02 (travel policy lookups, audit rules, audit list rules, receipt rules, expense report flexfield) runs next in this sitting. 28 tasks open after this batch.
