# Batch 04 - General Ledger gap fill (FSCRT_SS_GF_)

Date 01/12/2026, tester SS, test environment. Sitting 2.

## Time log
| Time | Step |
|---|---|
| 16:44-16:50 | Intercompany system options read (no intercompany calendar). Period status for own type loaded, but not readable -> failed |
| 16:50-16:54 | Storage parameter (new test row) and receivables assignment try 1 (disabled type refused); enabled type IT2 created |
| 16:54-16:57 | Receivables assignment try 2 PASS; two skills; fresh tests SP1F / RA1F |
| 16:57-17:00 | Intercompany organization loaded, skill, fresh test IO1F. Customer/supplier association judged unsafe -> written |
| 17:00-17:10 | Fresh-test results, cards, evidence, reports |

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| FUN_MANAGE_INTERCOMPANY_PERIOD_STATUS | failed | 10 | 8 | period Dec-26 for FSCRT_SS_GF_ITR (4502967, accepted, not readable) |
| GL_MANAGE_STORAGE_PARAMETERS | tested | 13 | 6 | FSCRT_SS_GF_SP1 (4502980), SP1F (4503012) |
| FUN_MANAGE_INTERCOMPANY_RECEIVABLES_ASSIGNMENT | tested | 20 | 10 | ITR try refused (4502979); IT2 (4502992) + map (4502997); IT3 (4503018) + map (4503043) |
| FUN_MANAGE_INTERCOMPANY_ORGANIZATIONS | tested | 16 | 8 | FSCRT_SS_GF_IO1 (4503007), IO1F (4503035) |
| FUN_MANAGE_INTERCOMPANY_CUSTOMER_SUPPLIER_ASSOCIATION | written (unsafe to test) | 10 | 4 | none |

Minutes are approximate (tasks ran in parallel).

## Problems and findings
- Intercompany period status: the import accepts a row for a transaction type (1 processed, 0 failed), but the task
  export does not list it and no REST resource exists (404). The environment has no intercompany calendar in the system
  options, the likely reason. Cause and next step in the card.
- Receivables assignment needs an ENABLED transaction type (FUN_TRX_TYPE_NOT_FOUND otherwise). New enabled test types
  FSCRT_SS_GF_IT2 and FSCRT_SS_GF_IT3 were created for it (they appear in intercompany type lists).
- Storage parameters: the safe way works - a new row with a test object name; Oracle's rows are never sent.
- Customer/supplier association is keyed by legal entity; with no test-owned legal entity it is unsafe on a shared environment.
- Testers' recurring suggestions (not errors): `--match` / `--prefix` are substring/starts-with matches (pick codes that
  no other name starts with), one export ZIP per folder, export logs print the environment name.

## What is left
135 open tasks; see MODULE_TRACKER.csv.
