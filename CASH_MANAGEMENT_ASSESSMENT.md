# Cash Management: gap assessment (read only)

Date: 2026-11-30. Read only on Oracle: 19 task exports (FSM CSV, export only), REST GET and `describe` calls. Nothing was loaded, imported, created, changed or deleted. Nothing in `gaps-filled\` was changed. Raw exports and REST reads are in a work folder outside the repo (they hold user names).

No Cash Management module test evidence exists yet (no `evidence\cash-management\` folder, no coverage file), so routes come only from this probe.

## Summary

| Class | Tasks |
|---|---|
| EASY | 6 |
| MEDIUM | 9 |
| WRITTEN ONLY | 2 |
| NEEDS OUTSIDE INPUT | 1 |
| SCREEN-ONLY | 1 |
| **Total** | **19** |

- **Can be written and tested properly (EASY + MEDIUM): 15 of 19.**
- **Sittings:** about **2** sittings of 10 tasks (60 to 90 min each): sitting 1 = the 10 below; sitting 2 = the other 5 MEDIUM + the 2 written-only (+ Financing Programs if the owner gives the privilege). Plan a short 3rd sitting for retries: Bank Accounts and Payment Instruments may need a ledger and bank account access (see risks).
- All 17 "route only" tasks gave a CSV package (ZIP with files). Both "neither" tasks have `CSVExportImportSupportedFlag = N`.

### First batch of 10 (easiest first, grouped by package)

| # | Task | Package (group) |
|---|---|---|
| 1 | Manage Banks (`CE_MANAGE_BANKS`) | bank (`CE_BANK_INFO`; REST `cashBanks` POST also) |
| 2 | Manage Bank Branches (`CE_MANAGE_BANK_BRANCHES`) | bank (`BANK_BRANCH`; REST `cashBankBranches` POST also), on own bank from #1 |
| 3 | Manage Bank Statement Transaction Codes (`CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES`) | `CE_BANK_TRANSACTION_CODE` |
| 4 | Manage Bank Statement Reconciliation Matching Rules | reconciliation (`CE_RECONCILIATION_RULE`) |
| 5 | Manage Bank Statement Reconciliation Tolerance Rules | reconciliation (`CE_RECONCILIATION_TOLERANCE`) |
| 6 | Manage Bank Statement Reconciliation Rule Sets | reconciliation (rule set + item), using own rules from #4 and #5 |
| 7 | Manage Cash Management Lookups | lookups (`FUN_APP_GENERIC_LOOKUP`, module FinCeSharedSetup) |
| 8 | Manage Cash Management Profile Options | profile option `CE_USE_EXISTING_BANK_BRANCH`, USER level on own test user |
| 9 | Manage Parse Rule Sets | `ORA_CE_BANK_STMT_PARSE_RULE_SET` + `CE_BANK_STMT_PARSE_RULE`, own set using own code from #3 |
| 10 | Manage Cash Management Descriptive Flexfields | flexfield package (13 files), disabled context |

Suggested sitting 2: Bank Accounts, Bank Statement Transaction Creation Rules, Payment Instruments, Cash Transaction Type Mapping, Cash Positioning Transaction Grouping, the 2 written-only cash positioning / forecasting option tasks, and Financing Programs if the privilege comes.

### Surprises

1. **Manage Financing Programs is "neither" (flag N), but REST `financingPrograms` exists:** `describe` answers 200 with `create` (mandatory: `FinancingProgramCode`, `FinancingProgramName`, `FinancingOptionTypeCode`, `SigningLegalEntity`; child `financingProgramLegalEntityAssociation`). A plain GET answers **403**: the test user lacks the privilege. Not screen-only.
2. **The test user cannot see any bank account:** `cashBankAccounts` GET = 0 rows and the Bank Accounts export has 0 rows in all 8 files, but `cashBankAccountsLOV` shows accounts exist. Bank account security hides them. A new own account may also be hidden at read-back; then the task becomes NEEDS OUTSIDE INPUT (bank account access for the test user).
3. **Cash positioning is not set up on this pod:** options, time dimension, grouping and forecasting extraction exports are all 0 rows. The options are one global row with no CSV delete, so filling them is a one-way pod setting (written only).
4. **Transaction creation rules** also exist as a REST child `cashBankAccounts/.../bankAccountTransactionCreationRules` (POST, DELETE), but that child only assigns a rule to a bank account; the task's own object is the CSV `CE_CASHFLOW_MAPPING_RULE`.
5. The 26D REST endpoint page is too long to read in full (cut off near "Receivables"); groups after R (Reconciliation, Transaction) were checked by direct GETs only.

## Method

- **CSV:** FSCR `export_setup_task_csv.py --data` for each of the 19 task codes (read only), then file, column and row counts of each ZIP, and the scope in `ASM_SETUP_CSV_METADATA.xml`.
- **REST docs:** Oracle Financials REST 26D "All REST Endpoints". Cash resources with POST: `cashBanks`, `cashBankBranches`, `cashBankAccounts` (+ children `bankAccountUses`, `bankAccountGrants`, `bankAccountPaymentDocuments`, `bankAccountTransactionCreationRules`, DFFs), `bankAccountUserRules`, `cashBankAccountTransfers`, `cashPools` (+ members), `externalBankAccounts`, `cashExternalTransactions`, `instrumentAssignments` (Payments). GET only: the cash LOVs. No resource listed for transaction codes, reconciliation rules, parse rules, transaction type mapping, cash positioning, forecasting, financing, payment instruments or Cash Management profile options (sections A to P read; the tail after "Receivables" was cut off).
- **REST live:** 13 documented names GET → all HTTP 200. `describe` on `cashBanks`, `cashBankBranches`, `cashBankAccounts`, `cashExternalTransactions`, `financingPrograms` → 200, all with `create`. 31 guessed names GET → 30 HTTP 404, 1 HTTP 403 (`financingPrograms`). Names in the proof column and below.

## Tasks

| # | Task | Level | Class | Route found | Prerequisite or reason | Proof for screen-only |
|---|---|---|---|---|---|---|
| 1 | Manage Banks (CE_MANAGE_BANKS) | route only | EASY | CSV `CE_BANK_INFO` (17 rows, 17 cols); REST `cashBanks` POST (mandatory `BankName`, country) | none; new own bank (PREFIX name) | |
| 2 | Manage Bank Branches (CE_MANAGE_BANK_BRANCHES) | route only | MEDIUM | CSV `BANK_BRANCH` + `CE_BRANCH_INFORMATION` (16 rows, 24 cols); REST `cashBankBranches` POST | own bank from task 1 first | |
| 3 | Manage Bank Accounts (CE_MANAGE_BANK_ACCOUNTS) | route only | MEDIUM | CSV 8 files (`CE_BANK_ACCOUNT_INFORMATION` 139 cols, GL account, uses, grants, checkbooks, creation rules, payment doc categories; all 0 rows visible); REST `cashBankAccounts` POST (mandatory name, number, currency, legal entity) | own bank + branch (tasks 1-2), own test legal entity (`GAPFILL_AB_B14_LE1`); cash GL account needs a ledger tied to that legal entity; risk: test user sees no bank accounts, read-back may need bank account access | |
| 4 | Manage Bank Statement Reconciliation Matching Rules | route only | EASY | CSV `CE_RECONCILIATION_RULE` (25 rows, 23 cols) | none; new own rule copied from an existing row, not in any rule set | |
| 5 | Manage Bank Statement Reconciliation Tolerance Rules | route only | EASY | CSV `CE_RECONCILIATION_TOLERANCE` (8 rows, 17 cols) | none; new own rule | |
| 6 | Manage Bank Statement Reconciliation Rule Sets | route only | MEDIUM | CSV `CE_RECONCILIATION_RULE_SET` (9) + `ORA_CE_RECONCILIATION_RULE_SET_ITEM` (9) | own matching + tolerance rules (tasks 4-5); own set not on any bank account | |
| 7 | Manage Bank Statement Transaction Codes | route only | EASY | CSV `CE_BANK_TRANSACTION_CODE` (14 rows, 12 cols, customer codes like "114") | none; new unused code | |
| 8 | Manage Bank Statement Transaction Creation Rules | route only | MEDIUM | CSV `CE_CASHFLOW_MAPPING_RULE` (8 rows, 20 cols: BU, legal entity, ledger, GL cash and offset segments, transaction code) | own rule needs a BU, legal entity and ledger with valid account segments, and a code (task 7); never assign it to a bank account | |
| 9 | Manage Cash Management Descriptive Flexfields | route only | MEDIUM | CSV flexfield package (13 files, 0 rows, module FinCeSharedSetup) | disabled context, parent row from REST (Common Features pattern); export is empty, so the flexfield code and parent row must be read live | |
| 10 | Manage Cash Management Lookups | route only | EASY | CSV lookups (4 files, 0 rows, module FinCeSharedSetup) | none; new own lookup type + code, `ModuleId` read live | |
| 11 | Manage Cash Management Profile Options | route only | EASY | CSV profile option `CE_USE_EXISTING_BANK_BRANCH` (levels PRODUCT, SITE, USER; 1 SITE value) | USER level value on own test user `GAPFILL_AB_B11_U1` (REST `userProfileOptionValues` also); never change the SITE value | |
| 12 | Manage Cash Positioning and Forecasting Transaction Grouping | route only | MEDIUM | CSV `ORA_CE_CP_TRANSACTION_GROUPING` + `ORA_CE_CP_DIMENSION_SOURCE` (0 rows) | rows written in full from an empty export; key is an interface column (fixed set of slots); cash positioning is not in use, so a new own grouping is a new record nobody uses; check whether it needs the options row (task 18) first | |
| 13 | Manage Cash Transaction Type Mapping | route only | MEDIUM | CSV `CE_CASH_TRANSACTION_TYPE` (25 rows, mostly seeded, keyed by payment / receipt method) | a new row needs an own payment or receipt method first; never re-map an existing method (changes reconciliation for everyone) | |
| 14 | Manage Parse Rule Sets | route only | MEDIUM | CSV `ORA_CE_BANK_STMT_PARSE_RULE_SET` + `CE_BANK_STMT_PARSE_RULE` (0 rows) | rows written in full; source / target field codes read live; own code from task 7 | |
| 15 | Manage Payment Instruments | route only | MEDIUM | CSV `ORA_CE_PAYMENT_INSTRUMENT_INFORMATION` (52 cols) + `_USE` (34 cols), 0 rows | own bank (task 1), own legal entity, BU, ledger, GL segments (asset, clearing, reconciliation difference); many fields | |
| 16 | Review Predictive Cash Forecasting Data Extraction Options | route only | WRITTEN ONLY | CSV `ORA_CE_PCF_DATA_EXTRACTION_CONFIGURATION` (0 rows, one row tied to `CpOptionId`) | one global row for the pod, needs the options row (task 18) first; no CSV delete, and there is no old value to restore (empty now): a live load switches on a pod-wide setting that cannot be put back | |
| 17 | Manage Financing Programs (ORA_CE_MANAGE_FINANCING_PROGRAMS) | neither | NEEDS OUTSIDE INPUT | CSV flag N, no ZIP; REST `financingPrograms`: describe 200 with `create`, GET **403** | the test user needs the financing programs privilege (environment owner). Then: new own program on own legal entity (MEDIUM). Not screen-only | |
| 18 | Specify Cash Positioning and Forecasting Options | route only | WRITTEN ONLY | CSV `ORA_CE_CP_OPTION` (10 cols) + `ORA_CE_CP_OPTION_TIME_DIM` (0 rows) | one global options row for the pod (reporting currency, balance code, calendar); empty now, no CSV delete, so nothing to restore: a live load sets cash positioning up for everyone | |
| 19 | Create Cash Positioning Report (ORA_CE_CREATE_CASH_POSITIONING_REPORT) | neither | SCREEN-ONLY | none | | export refused: `CSVExportImportSupportedFlag = N`, no ZIP. REST GET 404: `cashPositions`, `cashPositioningReports`, `cashForecasts`, `cashPositioningOptions`, `cashPositioningTransactionGroupings`. Oracle 26D REST list has no cash positioning resource (C section goes "Cash Pools" then "Chart of Accounts Filters"). The report is built and run in the Cash Positioning work area |

Other guessed REST names tried (all HTTP 404): `cashBankStatements`, `cashBankStatementLines`, `cashBankStatementTransactionCodes`, `cashTransactionCodes`, `bankStatementTransactionCodes`, `cashReconciliationMatchingRules`, `cashReconciliationRuleSets`, `cashReconciliationToleranceRules`, `cashBankStatementReconciliationRules`, `cashMatchingRules`, `cashToleranceRules`, `cashRuleSets`, `cashParseRuleSets`, `cashParseRules`, `parseRuleSets`, `cashTransactionTypeMappings`, `cashTransactionTypeMapping`, `cashForecastingOptions`, `cashTransactionGroupings`, `cashFinancingPrograms`, `cashPaymentInstruments`, `paymentInstruments`, `paymentCards`, `cashManagementLookups`, `cashManagementProfileOptions`, `cashBankStatementTransactionCreationRules`. These do not change any class: those tasks have a CSV route.

## Time log

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Read context, list tasks | 23:15 | 23:22 | 7 |
| Sign-in (waiting) | 23:22 | 23:24 | 2 |
| 19 exports (waiting) + REST docs and probes | 23:24 | 23:36 | 12 |
| Classify and write | 23:36 | 23:42 | 6 |
| **Total** | 23:15 | 23:42 | 27 |
