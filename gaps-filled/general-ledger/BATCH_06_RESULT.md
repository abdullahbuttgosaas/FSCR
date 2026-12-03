# Batch 06 - General Ledger gap fill (FSCRT_SS_GF_)

Date 01/12/2026, tester SS, test environment. Sitting 3 (continued run).

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| ORA_FIN_JV_MANAGE_MEASURE_TYPES | failed | 6 | 4 | none (FSCRT_SS_GF_MT1 refused, ProcessId 4503378, nothing created) |
| ORA_FIN_JV_MANAGE_PERIODIC_ADJUSTMENT_FACTORS | failed | 6 | 3 | none (FSCRT_SS_GF_AF1 refused, ProcessId 4503384, nothing created) |
| ORA_FIN_JV_OPERATIONAL_MEASURE_TYPES | failed | 6 | 4 | none (FSCRT_SS_GF_MT2 refused, ProcessId 4503407, nothing created) |
| ORA_FIN_JV_PERIODIC_ADJUSTMENT_FACTORS | failed | 6 | 3 | none (FSCRT_SS_GF_AF2 refused, ProcessId 4503411, nothing created) |
| XLA_MANAGE_DESCRIPTION_RULE | tested | 7 | 3 | FSCRT_SS_GF_DR1 (4503409), FSCRT_SS_GF_DR1F (4503466) |
| XLA_MANAGE_MAPPING_SET | tested | 7 | 3 | FSCRT_SS_GF_MS1 (4503414), FSCRT_SS_GF_MS1F (4503475) |

Minutes are approximate (tasks ran in parallel); each task's card (STATUS.md) holds the split.

## Problems and findings
- Joint Venture Management is not opted in on this environment: every JV load is refused (JV_FEATURE_DISABLED / JV_OH_FEATURE_DISABLED). The four JV tasks are failed for that reason, not because of the rows.
- Subledger transaction account types cannot be created through the CSV package (screen-only, not counted here).
- The two calendar tasks (Open First Period, Budget Calendars) started here and finished in batch 08.
- Testers' recurring suggestions (not errors): `--match` is a substring match; export logs print the environment name.

## Evidence
evidence/batch-06/<TASK_CODE>/ (01_missing .. 05_fresh_test .txt; unsafe and failed tasks have fewer files).
