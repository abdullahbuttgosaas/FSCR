# Batch 10 - General Ledger gap fill (FSCRT_SS_GF_)

Date 03/12/2026, tester SS, test environment. Sitting 5.

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| GL_MANAGE_GENERAL_LEDGER_PROFILE_OPTIONS | tested | 7 | 3 | FSCRT_SS_GF_PO1 (4509747), FSCRT_SS_GF_PO2F (4509798) |
| XLA_MANAGE_SUBLEDGER_ACCOUNTING_PROFILE_OPTIONS | tested | 7 | 3 | FSCRT_SS_GF_XP1 (4509766), FSCRT_SS_GF_XP2F (4509796) |
| XLA_MANAGE_SUBLEDGER_APPLICATION | tested | 22 | 16 | SA1 (4509757 refused), FSCRT_SS_GF_SA2 (4509773), SA3F (4509867 refused, journal source already used), FSCRT_SS_GF_JS2F (4509890) + FSCRT_SS_GF_SA4F (4509908) |
| XLA_MANAGE_SUBLEDGER_APPLICATION_TRANSACTION_OBJECTS | written (unsafe to test) | 8 | 0 | none (needs a real database view name) |
| XLA_MANAGE_ACCOUNTING_ATTRIBUTES | failed | 18 | 6 | none (4509816, 4509836 XLA_AAA_INVALID_APP_ECC; event class try 4509827 XLA_AB_INVALID_TRX_VIEW_NAME) |
| XLA_MANAGE_SUBLEDGER_ACCOUNTING_DESCRIPTIVE_FLEXFIELD | written (unsafe to test) | 9 | 2 | none (4509752 skipped: parent row missing) |
| GL_MANAGE_GENERAL_LEDGER_DESCRIPTIVE_FLEXFIELDS | written (unsafe to test) | 8 | 2 | none (4509772 skipped: parent row missing) |
| FUN_MANAGE_APPLICATION_DESCRIPTIVE_FLEXFIELD | written (unsafe to test) | 8 | 2 | none (4509785 skipped: parent row missing) |
| GL_MANAGE_CLOSE_MONITOR_SETUP | written (unsafe to test) | 5 | 0 | none (no ledger set of our own) |
| ORA_MANAGE_ACCOUNTS_FOR_FX_TRANSFER_AND_FX_REVALUATION_IN_SPREADSHEET | written (unsafe to test) | 5 | 0 | none (no ledger of our own) |
| ORA_ATTRIBUTE_DEFAULTING_RULES | failed | 14 | 4 | none (4509758 Succeeded with 0 rows; 4509775 Failed) |
| ORA_GL_CREATE_CROSS_VALIDATION_RULES_IN_SPREADSHEET | screen-only | 4 | 1 | none (no rule file in the CSV exports, REST 404) |

Minutes are approximate (tasks ran in parallel); each task's card (STATUS.md) holds the split.

## Problems and findings
- Descriptive flexfields (3 tasks): Oracle skips a new context unless the seeded flexfield row is in the ZIP ("Parent row
  is missing ... Row will be skipped"), while the status still shows Succeeded. Re-sending seeded data is not allowed, so
  these are written-unsafe. Never deploy a flexfield from a test.
- Subledger application: JeSourceKey must be an existing journal source used by no other application
  (XLA_AB_JESOURCE_NOT_UNIQUE). The first fresh test failed because the brief reused our own JS1; the skill now says
  this as VERIFIED, and the second fresh test (new journal source JS2F) passed.
- Transaction objects and accounting attributes need a normal event class, which needs a real database view
  (XLA_AB_INVALID_TRX_VIEW_NAME); Manual and Third-Party Merge are refused for attributes (XLA_AAA_INVALID_APP_ECC).
- Close monitor and FX accounts would change another person's ledger set or ledger; safe only after creating our own.
- Profile options: REST profileValues cannot read definitions back (count 0); the export compare is the proof.
- "Succeeded" with 0 rows processed appeared again (attribute defaulting, flexfields): always compare exports.

## Evidence
evidence/batch-10/<TASK_CODE>/ (01_missing .. 05_fresh_test .txt; unsafe and screen-only tasks have 3 files). Scan clean.
