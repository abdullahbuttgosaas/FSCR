# Receivables batch 16 result (AB, sitting 7, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR16_*`. Route: FSCR task-level FSM CSV export and import; read back by a second export and compare. All five Brazil tasks had empty exports.

## Time log
| Item | Time |
|---|---|
| Read-only exports (background) | 05:50 - 05:57 |
| Own Brazil test bank by REST (no Brazilian bank existed) | 05:58 |
| Imports: bank instructions try 1, update code, local holiday | 05:58 - 06:01 |
| Read-back exports, bank instructions tries 2 and 3 | 06:01 - 06:08 |
| Skills and fresh tests F (update codes, local holidays) | 06:02 - 06:10 |
| Finish (cards, tracker, evidence) | 06:11 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| ORA_JL_MANAGE_BANK_COLLECTION_DOCUMENT_UPDATE_CODES_FOR_BRAZIL | tested | 15 | 10 | bank GAPFILL_AB_AR16_BRBK1 (party 133381); codes 91 (_OC1), 95 (_OC2F) | 100004744565438, 100004744565482 (F) |
| ORA_JL_MANAGE_LOCAL_HOLIDAYS_FOR_BRAZIL | tested | 13 | 10 | SP/SAO PAULO (_HOL1), RJ/RIO DE JANEIRO (_HOL2F) | 100004744565447, 100004743596517 (F) |
| ORA_JL_MANAGE_BANK_INSTRUCTIONS_FOR_BRAZIL | failed (3 tries) | 20 | 15 | none created | 100004743597039, 100004743597048, 100004744564506 |
| ORA_JL_MANAGE_GLOBAL_RECEIPT_MEHOTDS_FOR_BRAZIL | written (not tested: no Brazilian receipt method) | 7 | 4 | none | none |
| ORA_JL_MANAGE_COLLECTIONS_REMITTANCE_BATCH_TEMPLATES_FOR_BRAZIL | written (not tested: no Brazilian receipt method) | 7 | 4 | none | none |
| **Total** | 2 tested, 1 failed, 2 written | **62** | **43** | | |

## Problems and findings
- **No Brazilian bank:** all 20 banks were US. A test bank was made by REST `cashBanks` POST (`BankName`, `CountryName` Brazil, `BankNumber`): HTTP 201. It has no branch or account.
- **Bank instructions:** try 1 JBO-27020 (`EnableBoolean` left empty); tries 2 and 3 JBO-26041 generic SQL (also with `PartyId`). After-export 0 rows. Next: one instruction on the page, export it, then one last try.
- **Update codes fresh test:** the import status poll timed out (connection); the read-back proved the row. The skill now covers that case.
- **Receipt methods and remittance templates:** need a Brazilian bank account and receipt method; written with the chain to build first.
