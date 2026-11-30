# Expenses batch 05 result (sitting 3, 2026-11-30)

Module: Expenses. Filled by AB with Claude. Prefix `GAPFILL_AB_E5_`; business-unit rows on own test units `GAPFILL_AB_B15_BU*` (Common Features). Work folder outside the repo (`gw\expgf\s3`).

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Read context, assessment, cards; sign-in (waiting) | 18:50 | 18:58 | 8 |
| 11 read-only exports (waiting) | 18:58 | 19:00 | 2 |
| Own tests: 4 imports in parallel, terms lookup + settings, read-back exports | 19:00 | 19:06 | 6 |
| 5 skills (generator) + helper `bu_rows.py` | 19:06 | 19:08 | 2 (+ about 10 writing before) |
| Fresh round F: stopped by the org's monthly Claude spend limit before any import | 19:08 | 19:09 | 1 |
| Pause until the limit reset (not task time) | 19:09 | 21:00 | — |
| Sign-in again (waiting) | 21:01 | 21:01 | 1 |
| Fresh round F (5 in parallel) | 21:01 | 21:07 | 6 |
| Fixes v1.0.1, re-test round R (5 in parallel) | 21:08 | 21:16 | 8 |
| Cards, evidence, tracker | 21:16 | 21:22 | 6 |

## Tasks
| Task | Status | Working min | Waiting min | Test records (ProcessId) |
|---|---|---:|---:|---|
| Manage Corporate Card Transaction Submission Policies | tested | 14 | 4 | BU3 45 days (100004743497296), BU4F (100004743499088, F), BU5R (100004744457165, R) |
| Manage Corporate Card Usage Policies | tested | 12 | 4 | BU1 MISC (100004743493770), BU2F (100004743498432, F), BU5R (100004743498639, R) |
| Manage Expense Report Audit Selection Rules | tested | 14 | 4 | AS1 -> BU1 (100004743499028), AS2F -> BU2F (100004743498444, F), AS3R -> BU5R (100004743497414, R) |
| Manage Expense Report Audit and Receipt Rule Assignments | tested | 12 | 4 | RA1 -> BU1 (100004743500170), RA2F -> BU2F (100004743497354, F), RA3R -> BU5R (100004744457154, R) |
| Manage Terms and Conditions of Expense Reimbursement | tested | 19 | 6 | TC1 code (100004743499051) + BU1 (100004743499066); TC2F (100004743500248) + BU2F (100004744457073, F); TC3R (100004743500336) + BU5R (100004743498650, R) |

Records: settings and rules on own test units only (`GAPFILL_AB_B15_BU1/BU2F/BU3/BU4F/BU5R`), new rules `GAPFILL_AB_E5_AS1/AS2F/AS3R`, `GAPFILL_AB_E5_RA1/RA2F/RA3R`, terms lookup codes `GAPFILL_AB_E5_TC1/TC2F/TC3R` (type `ORA_EXM_TERMS_AGRMT`). Nothing existing was changed (every compare: removed 0, changed 0).

## Problems and findings
1. **Terms and Conditions is not screen-only** (flag N on its own task): the terms text is a code of lookup `ORA_EXM_TERMS_AGRMT`; the unit uses it through option `ENABLE_TERMS_AGREEMENTS` and setting `TERMS_AGREEMENTS_MSG`. Both load through other Expenses packages (lookups, then cash advance settings). Tested.
2. **Assignment tasks:** a new own rule and its assignment to an own test unit go in ONE import (parent rule row + child assignment row). Both rows are proven by the after-export.
3. **New helper `scripts/bu_rows.py`:** counts rows for a unit + code (e.g. `BuName` + `SettingCode`), so an own unit that already has OTHER settings can still get a new code; the builder's `--key BuName` would refuse it.
4. **Spend limit:** the first fresh round stopped at the org's monthly Claude spend limit before any tester had imported (nothing created); after the reset the testers were resumed and the sign-in renewed.
5. **Wording:** round F found real errors (the RUN git check passes on a folder that does not exist; the terms own-task check printed 'run again' where the skill says do not retry; no value check for card submission). All fixed in v1.0.1; round R 5 of 5 PASS, no wrong sentence left. Unclear-only notes and suggestions are listed in each CHANGELOG.

## What is left
After batch 05: 8 open. Batch 06 takes the next 5: card expense types mapping, audit rules by templates and types, cumulative mileage determinants, audit list membership and approval rules (screen-only checks).
