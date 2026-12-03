# Revenue Management, module result (AB)

## Sitting 2 (2026-12-03): the last 11 of 22 tasks worked

| Count | Sitting 2 | Sitting 1 | Cumulative |
|---|---:|---:|---:|
| Tested | 7 | 11 | 18 |
| Written (unsafe) | 1 | 0 | 1 |
| Screen-only | 1 | 0 | 1 |
| Failed | 2 | 0 | 2 |
| Open | 0 | 11 | 0 |
| Total tasks in module | | | 22 |

### Time (estimates; sign-in not counted)

| Task | Status | Working min | Waiting min |
|---|---|---:|---:|
| ORA_VRM_MANAGE_REVENUE_ITEM_GROUPS | tested | 12 | 3 |
| ORA_VRM_MANAGE_CONTRACT_IDENTIFICATION_RULES | tested | 13 | 3 |
| ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULES | tested | 13 | 3 |
| ORA_VRM_MANAGE_IMPLIED_PERFORMANCE_OBLIGATION_TEMPLATES | tested | 13 | 3 |
| ORA_VRM_MANAGE_PERFORMANCE_SATISFACTION_PLANS | tested | 11 | 3 |
| ORA_MANAGE_ADDITIONAL_SATISFACTION_EVENT_RULES | tested | 11 | 3 |
| ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_ASSIGNMENTS | tested | 13 | 3 |
| ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES | failed | 14 | 6 |
| ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES | failed | 12 | 5 |
| ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS | written (unsafe) | 6 | 1 |
| ORA_VRM_MANAGE_RECEIVABLES_SYSTEM_OPTIONS_IN_EBUSINESS_SUITE_FOR_COEXISTENCE | screen-only | 4 | 2 |
| Total sitting 2 | | 122 | 35 |
| Total sitting 1 | | 162 | 37 |
| Total both sittings | | 284 | 72 |

### Failed tasks (cause and next step)
- ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES: 3 tries (FND_CMN_CMPLT_FLDS, then JBO-26041 twice). Export empty, lookups behind SatisfactionMethod / AllocBasis / ClassificationCode unreadable by REST. Next: make ONE template on the page, export, copy its row values to a new GAPFILL_AB_RV5_ row.
- ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES: 3 tries, all FND_CMN_ENTR_VLUE (no column named). Same cause and next step (one profile made on the page).

### Written, unsafe
- ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS: uses up a permanent slot (the one global system options row; no delete, no REST). Safe on an environment we own or where the row already exists.

### Screen-only
- ORA_VRM_MANAGE_RECEIVABLES_SYSTEM_OPTIONS_IN_EBUSINESS_SUITE_FOR_COEXISTENCE: export flag N, 4 REST names 404 (proof on card).

### Lessons (sitting 2)
- Rule and template parent files with an id column (contract rule, PO identification rule, implied PO template, additional satisfaction rule): an EMPTY id gives `For input string: ""`; any whole number works and Oracle replaces it.
- Item groups, plans, pricing dimension assignments load with minimal rows; an assignment header accepted a seeded structure name as the structure instance code.
- Empty exports with coded (lookup-backed) columns, whose lookups are not visible by REST, need one screen-made example to copy.
- Export polling can time out: re-run into a new folder or fetch by process id (`get_setup_task_csv_export_result.py --output <file.zip>`).

### What is left
Nothing open. Two failed tasks (see above) need one screen-made example each; one written-unsafe needs an environment we own.

### Test records (sitting 2)
Names start with `GAPFILL_AB_RV4_` and `GAPFILL_AB_RV5_`; ProcessIds are in each STATUS.md and BATCH_04 to 06 result. Nothing was deleted (no delete by CSV).

---
## Sitting 1 (2026-12-03): 11 of 22 tasks worked, 11 tested

| Count | Sitting 1 | Cumulative |
|---|---:|---:|
| Tested | 11 | 11 |
| Written (unsafe) | 0 | 0 |
| Screen-only | 0 | 0 |
| Failed | 0 | 0 |
| Open | 11 | 11 |
| Total tasks in module | | 22 |

## Time (working and waiting minutes per task; estimates, sign-in not counted)

| Task | Status | Working min | Waiting min |
|---|---|---:|---:|
| ORA_VRM_MANAGE_REVENUE_MANAGEMENT_LOOKUPS | tested | 16 | 4 |
| ORA_VRM_MANAGE_REVENUE_MANAGEMENT_NOTE_TYPES | tested | 13 | 3 |
| ORA_VRM_MANAGE_REVENUE_MANAGEMENT_NOTE_TYPE_MAPPING | tested | 14 | 3 |
| ORA_VRM_MANAGE_REVENUE_MANAGEMENT_NOTE_DESCRIPTIVE_FLEXFIELDS | tested | 14 | 3 |
| ORA_VRM_MANAGE_REVENUE_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS | tested | 14 | 3 |
| ORA_VRM_MANAGE_SOURCE_DOCUMENT_TYPES | tested | 13 | 4 |
| ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_VALUE_SETS | tested | 13 | 3 |
| ORA_VRM_MANAGE_REVENUE_PRICE_EFFECTIVE_PERIODS | tested | 11 | 3 |
| ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_STRUCTURES | tested | 20 | 4 |
| ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_BANDS | tested | 17 | 3 |
| ORA_VRM_MANAGE_STANDALONE_SALES_POOL_EXCLUSION_RULES | tested | 17 | 4 |
| Total | 11 tested | 162 | 37 |

## Failed tasks
None. One failed TRY is recorded: exclusion rules try 1 (group + query row) failed with JBO-27020; the task passed with a group-only package, so the skill covers the group only.

## Lessons
- Imports of new rows work first time when the parent row is copied unchanged (`--copy-row`); never send a seeded parent with blank columns.
- Polling can fail with several messages; the import still runs: fetch the log with get_setup_task_csv_import_result.py.
- Row counts quoted in skills go stale because tests keep adding rows: say before + 1.
- Pricing dimension structures: export empty before the first structure; REST keyFlexfields is the proof.
- Exclusion rule conditions (query rows) cannot be loaded by CSV (JBO-27020).

## What is left (11 tasks, next sitting)
ORA_MANAGE_ADDITIONAL_SATISFACTION_EVENT_RULES, ORA_VRM_MANAGE_CONTRACT_IDENTIFICATION_RULES, ORA_VRM_MANAGE_RECEIVABLES_SYSTEM_OPTIONS_IN_EBUSINESS_SUITE_FOR_COEXISTENCE, ORA_VRM_MANAGE_IMPLIED_PERFORMANCE_OBLIGATION_TEMPLATES, ORA_VRM_MANAGE_REVENUE_ITEM_GROUPS, ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULES, ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES, ORA_VRM_MANAGE_PERFORMANCE_SATISFACTION_PLANS, ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_ASSIGNMENTS, ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES, ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS.

## Test records
Names start with `GAPFILL_AB_RV1_`, `_RV2_`, `_RV3_`; ProcessIds are in each STATUS.md card and BATCH_NN_RESULT.md. Nothing was deleted (no delete by CSV).
