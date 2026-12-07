# Receivables batch 10 result (AB, sitting 5, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR10_*`. Route: FSCR task-level FSM CSV export and import; read back by export and REST.

## Time log
| Item | Time |
|---|---|
| Start (exports made in batch 09) | 03:36 |
| PUID judged and written (unsafe) | 03:36 - 03:45 |
| Collections task lookups: 3 tries, skill, F, fix, R | 03:36 - 04:12 |
| Second sign-in (waiting time, not counted per task) | 04:02 - 04:03 |
| Task template: 4 tries, skill, F | 04:05 - 04:19 |
| Contingency assignment rules: own test, skill, F | 04:14 - 04:24 |
| Finish (cards, tracker, evidence) | 04:26 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| ORA_ZCA_MANAGE_PUID_SEQ | written (unsafe to test) | 9 | 3 | none | none |
| IEX_MANAGE_COLLECTIONS_TASK_STANDARD_LOOKUPS | tested | 22 | 14 | types GAPFILL_AB_AR10_TL3, _TL4F, _TL5R (+ TL2 with a component module id), code C1 disabled | 100004743592390 (refused), 100004744562927, 100004744564188, 100004744564205 (F), 100004743594947 (R) |
| ORA_IEX_MANAGE_COLLECTIONS_TASK_TEMPLATE | tested (header only) | 24 | 16 | templates GAPFILL_AB_AR10_TT2, _TT3, _TT5F, inactive | 100004743594874 (refused), 100004743592460, 100004744564218, 100004743593896 (F) |
| AR_MANAGE_REVENUE_CONTINGENCY_ASSIGNMENT_RULES | tested | 16 | 12 | rule sets GAPFILL_AB_AR10_QG1, _QG2F with disabled rules Q1, Q2F | 100004743593877, 100004744564242 (F) |
| **Total** | 3 tested, 1 written | **71** | **45** | | |

## Problems and findings
- **PUID sequences (written, unsafe):** one row per Oracle object sets the public ID format of every new record of that object for everyone; the export shows 0 rows (old value unknown) and the CSV cannot delete: no test-and-restore, no own-record way. Radix codes read live (`ZCA_PUID_ENCODING`).
- **Collections lookups module id:** `ModuleKey IEX` does not fill `ModuleId` (JBO-27014). No Collections lookup is visible by REST, but REST `descriptiveFlexfields` (application 695) gives module ids; `IEX_BANKRUPTCIES_FLEX` carries the application-level kind (like Receivables lookups). The task export never lists new types (same as Receivables Lookups), so REST `standardLookups` is the read-back. This is also the next step for the failed Manage Collections Lookups card (card not changed).
- **Task template:** the header needs `ConflictId 0`; task rows (`ORA_ACTIVITY.csv`) are dropped without a message (twice) and a REST task POST was refused ("You must enter a positive number"). Skill limited to the header; next step for tasks: export one screen-made template and copy its task row.
- **Contingency rules:** a new query group + disabled query under the seeded context loads with the context row unchanged (changed 0 in both compares); Oracle fills a placeholder SelectStatement. First export had no ZIP (`WinError 10060`), re-run.
- **Wrong sentence found and fixed:** the lookups skill printed the export ZIP name (it holds the environment name); fixed and re-tested once (R PASS). The contingency skill said "four" log lines (8 are listed): number only, no re-test.

## What is left
This sitting's limit of 8 tasks is reached. 27 open tasks: see MODULE_RESULT.md.
