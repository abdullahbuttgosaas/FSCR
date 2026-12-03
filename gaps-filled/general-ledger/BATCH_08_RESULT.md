# Batch 08 - General Ledger gap fill (FSCRT_SS_GF_)

Date 01/12/2026 - 02/12/2026, tester SS, test environment. Sitting 3, finished in sitting 4 after the stop.

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| FUN_MANAGE_LEDGER_BALANCING_OPTIONS | tested | 30 | 15 | JS1/JC1 try 1 failed (4504081), JS1/JC1 (4507092), JS1F/JC1F (4507136) |
| GL_MANAGE_ACCOUNTING_PERIODS | tested | 30 | 15 | FSCRT_SS_GF_CA1 (4503417), FSCRT_SS_GF_CAR (4504071) |
| GL_MANAGE_HISTORICAL_RATES | tested | 23 | 12 | FSCRT_SS_GF_RT1 (4503501), FSCRT_SS_GF_RT1F (4504098) |
| GL_MANAGE_SUSPENSE_ACCOUNTS | tested | 25 | 12 | rule JS1/JC1 (4504073), JS1F/JC1F (4507101), JS1R/JC1R (4507129) |
| ORA_XCC_MANAGE_BUDGETS_CALENDARS | tested | 18 | 12 | FSCRT_SS_GF_CA2 (4503452), FSCRT_SS_GF_CBR (4507099) |
| XLA_MANAGE_ACCOUNTING_CLASS_USAGES | tested | 23 | 12 | FSCRT_SS_GF_CU1 (4504075, 0 rows), FSCRT_SS_GF_CU2 (4504094), FSCRT_SS_GF_CU3F (4507114) |
| XLA_MANAGE_JOURNAL_LINE_RULE | tested | 32 | 15 | FSCRT_SS_GF_JL1 (4503461), FSCRT_SS_GF_JL1F (4503509), FSCRT_SS_GF_JL1R (log: 3/3 objects; compare PASS) |
| XLA_MANAGE_SOURCES | tested | 25 | 12 | FSCRT_SS_GF_SO1 (4504074), FSCRT_SS_GF_SO1F (4507105), FSCRT_SS_GF_SO1R (4507135) |
| XLA_MANAGE_SUBLEDGER_JOURNAL_ENTRY_RULE_SET | tested | 30 | 15 | FSCRT_SS_GF_JE1 (4503502), FSCRT_SS_GF_JE1F (status read from log; compare PASS) |

Minutes are approximate (tasks ran in parallel); each task's card (STATUS.md) holds the split.

## Problems and findings
- Session stopped on 01/12 (usage limit, then Stop) with several runs uploaded but unread. On 02/12 every one was read back without re-importing (gf_import --resume-id polls only).
- Ledger balancing options: try 1 had ClearingOption and ManyToManyOption codes swapped; codes read from standardLookups FUN_INTRA_ACCT_CLEAR_OPT / FUN_INTRA_ACCT_M_M_OPT / FUN_INTRA_ACCT_BAL_OPT.
- Class usages: children sent without their parent class usage report Succeeded with 0 rows processed; the read-back caught it.
- Suspense and ledger balancing rows are scoped to test-only journal sources/categories (JS1/JC1, JS1F/JC1F, JS1R/JC1R).
- Testers' recurring suggestions (not errors): `--match` is a substring match; export logs print the environment name.

## Evidence
evidence/batch-08/<TASK_CODE>/ (01_missing .. 05_fresh_test .txt; unsafe and failed tasks have fewer files).
