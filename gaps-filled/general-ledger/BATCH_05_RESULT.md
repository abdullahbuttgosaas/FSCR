# Batch 05 - General Ledger gap fill (FSCRT_SS_GF_)

Date 01/12/2026, tester SS, test environment. Sitting 3 (continued run).

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| ORA_FUN_MANAGE_INTERCOMPANY_FLEXFIELD_VALUE_SET | tested | 7 | 3 | FSCRT_SS_GF_VS1 / V1 (4503342), FSCRT_SS_GF_VS1F / V1F (4503388) |
| ORA_FV_MANAGE_AGENCY_LOCATION_CODES | written (unsafe to test) | 6 | 3 | none (try FSCRT_SS_GF_AL1 refused, ProcessId 4503346, nothing created) |
| ORA_FV_MANAGE_BUSINESS_EVENT_TYPE_CODES | written (unsafe to test) | 6 | 2 | none (try FSCRT_SS_GF_BE1 refused, ProcessId 4503362, JBO-27040; nothing created) |
| ORA_FV_MANAGE_FEDERAL_LOOKUPS | tested | 7 | 4 | FSCRT_SS_GF_FL1/FC1 (4503347), FSCRT_SS_GF_FL1F/FC1F (4503387) |
| XLA_MANAGE_SUBLEDGER_ACCOUNTING_LOOKUPS | tested | 8 | 4 | FSCRT_SS_GF_XL1/XC1 (4503351), FSCRT_SS_GF_XL1F/XC1F (4503397) |

Minutes are approximate (tasks ran in parallel); each task's card (STATUS.md) holds the split.

## Problems and findings
- Federal agency location codes and BETC codes allow 8 characters, below the 12-character test prefix: written, not loaded.
- Intercompany lookups: the task export does not list user lookup types; REST is the proof (XLA lookups export does).
- Testers' recurring suggestions (not errors): `--match` is a substring match; export logs print the environment name.

## Evidence
evidence/batch-05/<TASK_CODE>/ (01_missing .. 05_fresh_test .txt; unsafe and failed tasks have fewer files).
