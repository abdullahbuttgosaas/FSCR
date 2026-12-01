# Project Financial Management, batch 01 result (AB, sitting 1)

All 5 tasks add one new code to a seeded lookup type. 3 are set-enabled lookups (contract reasons, set COMMON) and 2 are standard lookups. Prefix `GAPFILL_AB_PF1_`.

## Time log

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Sign-in (waiting, not task time) | 18:30 | 18:31 | 1 |
| Read-only exports, REST type reads (5 tasks) | 18:31 | 18:33 | 2 |
| Helper extended (`lookup_type_row.py` set-enabled kind), packages built | 18:33 | 18:34 | 1 |
| Own imports (4 PASS, 1 network drop) and read-back | 18:34 | 18:39 | 5 |
| Skills written (v1.0.0) | 18:39 | 18:40 | 1 |
| Fresh F tests (4 agents in parallel) | 18:40 | 18:44 | 4 |
| Network-drop check (10 minutes) and own retry of cancellation reasons | 18:34 | 18:46 | waiting 10, working 2 |
| Wording fix (v1.0.1), R re-tests (4) and fresh F for cancellation reasons | 18:46 | 18:53 | 7 |
| Cards, evidence, tracker | 18:58 | 19:02 | 4 |

## Table

| Task | Status | Lookup type | Own test | Fresh F | Re-test R | Write / test / wait min |
|---|---|---|---|---|---|---|
| OKC_MANAGE_CONTRACTS_CANCELLATION_REASONS | tested | OKC_CANCEL_REASON (set-enabled) | GAPFILL_AB_PF1_CR2 (try 2, 100004744482178) | CR3F (100004744482227) PASS on v1.0.1 | not needed | 4 / 4 / 14 |
| OKC_MANAGE_CONTRACTS_CLOSE_REASONS | tested | OKC_CLOSE_REASON (set-enabled) | GAPFILL_AB_PF1_CL1 (100004744483146) | CL2F (100004744483284) PASS, wording notes | CL3R (100004744484174) PASS | 3 / 5 / 4 |
| OKC_MANAGE_CONTRACTS_HOLD_REASONS | tested | OKC_APPLY_HOLD_REASON (set-enabled) | GAPFILL_AB_PF1_HR1 (100004743526744) | HR2F (100004743526876) PASS, wording notes | HR3R (100004744485082) PASS | 3 / 5 / 4 |
| PJF_MANAGE_PROJECT_PRIORITY_VALUES | tested | PJF_PROJECT_PRIORITY_CODE (standard) | GAPFILL_AB_PF1_PR1 (100004743526771) | PR2F (100004743526891) PASS, one out-of-date sentence | PR3R (100004744484193) PASS | 3 / 6 / 5 |
| PJB_MANAGE_DISCOUNT_REASONS (Manage Rate Change Reasons) | tested | PJB_DISCOUNT_REASON (standard) | GAPFILL_AB_PF1_RC1 (100004743522971) | RC2F (100004743526861) PASS, wording notes | RC3R (100004744485097) PASS | 3 / 5 / 4 |

## Problems and findings

- **Network drop before a ProcessId** (cancellation reasons, try 1 `GAPFILL_AB_PF1_CR1`): `WinError 10060`, no ProcessId. Not imported again at once. REST codes and a new export at 18:35, 18:39 and 18:43 showed nothing was created. Try 2 used a new code (`CR2`) and passed. The rule is now in every lookup skill.
- **Set-enabled lookups** (`FND_APP_SET_ENABLED_LOOKUP`): new for this pack. REST `setEnabledLookups/<TYPE>` and `.../child/lookupCodes` work for read-back. The type row carries `ReferenceGroupName`; the code row needs `SetCode` (COMMON, like the seeded codes). `lookup_type_row.py` now has `--kind set-enabled`, takes the full code list (`--codes-json`) and checks the meaning too.
- **Export before the first import is empty** (0 rows, although the type has seeded codes). After a first import the export lists the type row and all codes. The first skill version described only the empty case: a fresh tester called that sentence out of date. Fixed in v1.0.1, re-tested.
- One after-export (own test) and one tester export made no ZIP (network). A re-run into a new folder worked both times.

## What is left

Nothing in this batch. All 5 tasks are tested.
