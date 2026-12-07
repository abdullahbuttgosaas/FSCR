# Receivables batch 11 result (AB, sitting 6, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR11_*`. Route: FSCR task-level FSM CSV export and import; read back by export and REST.

## Time log
| Item | Time |
|---|---|
| Start (exports of batches 11 and 12 done) | 04:32 |
| Document sequence: build, load, REST | 04:33 - 04:38 |
| Funds capture profiles try 1; internal payees tries 1-2; lockbox try 1 | 04:36 - 04:44 |
| Funds capture profiles try 2 (dropped connection, log recovered) | 04:44 - 04:50 |
| Sign-in waits (browser page; not counted per task) | 04:45 - 05:04 |
| After-exports and proofs | 04:55 - 05:00 |
| Skills written (sequences, payees) | 04:58 - 05:03 |
| Fresh tests F and R (sequences, payees) | 05:05 - 05:16 |
| Funds capture profiles try 3, proof | 05:08 - 05:12 |
| Lockbox try 2, skill, fresh test F | 05:16 - 05:36 |
| Finish (cards, tracker, evidence) | 05:38 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| ORA_AR_MANAGE_RECEIVABLES_DOCUMENT_SEQUENCES | tested | 18 | 10 | sequences GAPFILL_AB_AR11_DS1, _DS2F, _DS3R (no assignment) | 100004744564262, 100004743595323 (F), 100004744565229 (R) |
| IBY_MANAGE_INTERNAL_PAYEES | tested | 18 | 12 | payees GAPFILL_AB_AR11_IP2, _IP3F, _IP4R (inactive); IP1 refused | 100004743592621 (refused), 100004743595150, 100004744564372 (F), 100004744565247 (R) |
| IBY_MANAGE_FUNDS_CAPTURE_PROCESS_PROFILES | failed (3 tries) | 24 | 14 | none created | 100004744564280, 100004743595201, 100004744565194 |
| AR_MANAGE_LOCKBOX | tested | 20 | 12 | lockboxes GAPFILL_AB_AR11_LB2, _LB3F (inactive); LB1 refused | 100004743595186 (refused), 100004743592959, 100004744564461 (F) |
| **Total** | 3 tested, 1 failed | **80** | **48** | | |

## Problems and findings
- **Document sequences:** the Receivables export was empty; application 222, table `RA_CUSTOMER_TRX_ALL` and the Receivables profile option module id were accepted. REST `documentSequences` refuses `TableName` in `fields`. The F tester asked for a one-liner to list rows (added; R passed).
- **Internal payees:** `Ecappid` is required (222 accepted). The import log can show the row count under another object (wrong sentence found by F, fixed, R passed).
- **Funds capture process profiles (failed):** a user profile needs a payment system account (`Key1` + `Suffix`) and transmission configurations for "all required transaction types"; outbound + inbound configurations were not enough. Next step: export one screen-made user profile.
- **Lockbox:** Oracle requires bank origination number, billing location flag, set and receipt source; an existing automatic receipt source was referenced (not changed).
- **Sign-in:** the browser sign-in timed out twice (nobody at the page) and needed the person at 05:04. One import's connection dropped; its log was recovered by ProcessId. In this recovery two of my own tool outputs showed the environment name (never saved to a file); the log reader in WORK now hides those lines.
