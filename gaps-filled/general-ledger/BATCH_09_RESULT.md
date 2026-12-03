# Batch 09 - General Ledger gap fill (FSCRT_SS_GF_)

Date 02/12/2026, tester SS, test environment. Sitting 4.

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| GL_CREATE_REVALUATION_DEFINITION | tested | 35 | 20 | RE1 (4502926 refused), RE2 (4502932 refused), RE3 (4507180 refused), FSCRT_SS_GF_RE4 (4507194), FSCRT_SS_GF_RE5F (4507218) |
| ORA_FIN_JV_MANAGE_ACCOUNT_SETS | failed | 11 | 5 | none (FSCRT_SS_GF_AS1 refused ProcessId 4507156 name too long; FSCRT_SS_GF_AS2 refused ProcessId 4507167 JV_FEATURE_DISABLED; nothing created) |
| ORA_FUN_MANAGE_FISCAL_DOCUMENT_SEQUENCES | written (unsafe to test) | 10 | 5 | none created (tries 4507113, 4507130 refused on length) |
| ORA_FV_MANAGE_FEDERAL_GROUPS | tested | 18 | 5 | FSCRT_SS_GF_FG1 (4507151), FSCRT_SS_GF_FG1F (4507165) |
| ORA_FV_MANAGE_TREASURY_ACCOUNT_SYMBOLS | written (unsafe to test) | 10 | 3 | none created (try 4507159 skipped by Oracle) |
| ORA_GL_MANAGE_CLEARING_ACCOUNTS_RECONCILIATION | tested | 23 | 10 | FSCRT_SS_GF_CR1 (upload dropped, nothing created), FSCRT_SS_GF_CR2 (4507186), FSCRT_SS_GF_CR1F (4507201) |
| XLA_MANAGE_ACCOUNTING_METHOD | tested | 18 | 6 | FSCRT_SS_GF_AM1 (4507108), FSCRT_SS_GF_AM1F (4507140) |

Minutes are approximate (tasks ran in parallel); each task's card (STATUS.md) holds the split.

## Problems and findings
- Localization document numbering: SeriesCode max 12 characters or fewer, below the prefix (2 tries refused on length, nothing created).
- Treasury account symbols: need a parent Federal Account Symbol whose keys allow 3 + 4 characters, so no prefixed parent can exist; Oracle reported Succeeded but skipped the row.
- JV account sets: JV_FEATURE_DISABLED, as in batch 06.
- Revaluations: codes found only from import errors (A / D / Y); 3 tries refused before RE4 loaded.
- REST trap: /fndStaticLookups is refused here and the REST client then waits on a sign-in listener on port 8765; builders were told to use /standardLookups and timeouts. Stopped; port free.
- Testers' recurring suggestions (not errors): `--match` is a substring match; export logs print the environment name.

## Evidence
evidence/batch-09/<TASK_CODE>/ (01_missing .. 05_fresh_test .txt; unsafe and failed tasks have fewer files).
