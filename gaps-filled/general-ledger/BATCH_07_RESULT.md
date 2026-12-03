# Batch 07 - General Ledger gap fill (FSCRT_SS_GF_)

Date 01/12/2026, tester SS, test environment. Sitting 3 (continued run).

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| ORA_XLA_MANAGE_FORMULA | tested | 7 | 3 | FSCRT_SS_GF_FO1 (4503429), FSCRT_SS_GF_FO1F (4503469) |
| XLA_MANAGE_ACCOUNT_RULE | tested | 7 | 3 | FSCRT_SS_GF_AR1 (4503463), FSCRT_SS_GF_AR1F (4503514) |
| XLA_MANAGE_SUPPORTING_REFERENCE | tested | 10 | 5 | FSCRT_SS_GF_SR1 (4503428), FSCRT_SS_GF_SR1F (4503477), FSCRT_SS_GF_SR1R (4503513) |
| XLA_MANAGE_TRANSACTION_ACCOUNT_DEFINITION | tested | 7 | 3 | FSCRT_SS_GF_TA1 (4503471), FSCRT_SS_GF_TA1F (4503516) |

Minutes are approximate (tasks ran in parallel); each task's card (STATUS.md) holds the split.

## Problems and findings
- Supporting references: a wording that suggested a round trip of an existing row (it would re-send it) was found by the fresh tester and fixed.
- Testers' recurring suggestions (not errors): `--match` is a substring match; export logs print the environment name.

## Evidence
evidence/batch-07/<TASK_CODE>/ (01_missing .. 05_fresh_test .txt; unsafe and failed tasks have fewer files).
