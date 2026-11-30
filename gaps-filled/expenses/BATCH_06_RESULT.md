# Expenses batch 06 result (sitting 3, 2026-11-30)

Module: Expenses. Filled by AB with Claude. Prefix `GAPFILL_AB_E6_`; rows on own test units `GAPFILL_AB_B15_BU*` (Common Features). Work folder outside the repo (`gw\expgf\s3`).

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Own test: card expense types mapping (try 1 refused, try 2 pass), read back | 21:03 | 21:08 | 5 |
| Own test: audit rules by templates and types, read back | 21:08 | 21:10 | 2 |
| Own test: cumulative mileage determinant, read back | 21:10 | 21:12 | 2 |
| Screen-only REST probes and cards (audit list membership, approval rules) | 21:12 | 21:16 | 4 |
| 3 skills (generator) | 21:12 | 21:15 | 3 (+ writing before) |
| Fresh round F (mapping, mileage), then audit-by-template F on the tester's template | 21:15 | 21:19 | 4 |
| Fixes, prerequisite template TPL3R, re-tests R / R2 | 21:19 | 21:24 | 5 |
| Cards, evidence, tracker, reports | 21:22 | 21:30 | 8 |

## Tasks
| Task | Status | Working min | Waiting min | Test records (ProcessId) |
|---|---|---:|---:|---|
| Manage Corporate Card Expense Types Mapping | tested | 21 | 6 | TPL1/TYP1 + map CET1 on BU3 (100004743500274; try 1 100004743500205 refused), TPL2F on BU4F (100004743500383, F); extra TPL3R on BU5R (100004744457403, prerequisite) |
| Manage Expense Report Audit Rules by Expense Templates and Types | tested | 21 | 6 | ATR1 on BU3 (100004743497378), ATR2F on BU4F (100004743499463, F), ATR3R on BU5R (100004743498856, R) |
| Manage Cumulative Mileage Determinants | tested | 20 | 5 | BU3 (100004743497403), BU4F (100004743500372, F), BU5R (100004743497464, R), BU1 (100004743498767, R2) |
| Manage Expense Audit List Membership | screen-only | 3 | 3 | none (read only) |
| Manage Expense Approval Rules | screen-only | 3 | 2 | none (read only) |

## Problems and findings
1. **Card mapping needs a default expense type:** a template with `EnableCcMappingFlag=Y` and no `ExpenseTypeName` is refused whole (`EXM_SUTEM_DFLT_CC_TYPE_ERR`); nothing created (checked with an export). With the default type set, template + type + mapping load in one import. An expense type with no account and no ledger is accepted on a unit with no ledger.
2. **Audit rules by template** reuse the own template and type of the mapping skill (same unit). Rule set + rule line + assignment load in one import.
3. **Cumulative mileage determinants are kept per business unit:** a legal entity name sent with the row was stored empty; rows without it pass (F, R, R2). The row also shows in `ORA_EXM_MILEAGE_POLICY_DETERMINANT.csv`.
4. **False `IMPORT: FAIL`:** for audit rules by template and mileage determinants, `read_import_log.py` prints FAIL (exit 1) on a successful import because its last row total is a `0 rows` line. The skills say so; the export compare is the proof. Suggestion for later: let the reader judge by `Total Objects Failed`.
5. **Screen-only with proof on their own cards:** Audit List Membership and Approval Rules (export flag N, no ZIP; 10 REST names HTTP 404; `approvalTasks` lists no Expenses task; no resource in Oracle's 26D Expenses REST list).
6. **Wording:** mileage needed two fixes (example counts; expected exit code 1; the shared log-reader line) and passed R and R2; audit-by-template's shared log-reader line was corrected and passed R. No wrong sentence left; suggestions are in each CHANGELOG.

## What is left
3 open for the next sitting: Manage Travel Partner Integrations (judge against the unsafe rule: partner credentials), Manage Corporate Cards and Link Corporate Expense Policies (flag N; route not ruled out). Card programs stays failed until a person makes a test issuer on the page.
