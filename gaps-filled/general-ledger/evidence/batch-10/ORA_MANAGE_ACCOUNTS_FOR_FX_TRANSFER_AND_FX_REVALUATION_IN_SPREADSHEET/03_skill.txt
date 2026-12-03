# Manage Accounts for FX Transfer and FX Revaluation in Spreadsheet (ORA_MANAGE_ACCOUNTS_FOR_FX_TRANSFER_AND_FX_REVALUATION_IN_SPREADSHEET) - FSM CSV (not loaded)

## What it is and when to use
Per ledger and currency, these rows name the accounts that FX transfer (income statement FX positions) and FX
revaluation (balance sheet FX positions, gain/loss, adjustment accounts) post to. A row is keyed by Ledger + CurrencyCode
and drives the FX processing of that ledger. Use this skill only on a ledger you own. Status: export VERIFIED (0 rows in
both files); import NOT run (no test ledger existed): Build/Import/Read back are GUESS.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ |
| `<PROJECT_ROOT>` | FSCR project with an active, bound Run Book holding this task |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root |
| `<PREFIX>` | your test prefix |
| `<LEDGER>` | name of a ledger you created, starting with `<PREFIX>` |
| `<CUR>` | a foreign currency code (not the ledger currency), e.g. `EUR` |
| `<ACC_*>` | full account combinations (delimiter as in the ledger's chart of accounts) that already exist and are enabled |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (Windows: `python`). First `mkdir -p <RUN>`. One export ZIP per folder.
The export file name holds the environment name: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login).

## Prerequisites
1. A ledger of your own (read-only):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/ledgersLOV --query limit=500 --query onlyData=true --token-cache auto --no-open-browser > <RUN>/ledgers.json`
   then list names with `LedgerTypeCode` `L` starting with `<PREFIX>`; read its `CurrencyCode` and `ChartOfAccountsId`. VERIFIED
   that the resource answers (use `onlyData=true`; an unknown `fields=` name gives HTTP 400). If none: stop (creating a
   ledger is a large separate setup).
2. Accounts: read existing combinations of that chart of accounts, e.g.
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/accountCombinationsLOV --query "q=_CHART_OF_ACCOUNTS_ID=<COA_ID>" --query limit=5 --token-cache auto --no-open-browser` (GUESS).
3. Import route: `<PROJECT_ROOT>` holding the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_MANAGE_ACCOUNTS_FOR_FX_TRANSFER_AND_FX_REVALUATION_IN_SPREADSHEET --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED):
- `ORA_GENERAL_LEDGER_FX_REVALUATION_SETUP.csv`: `Ledger`, `CurrencyCode`, `BalanceSheetFXPositionAccount`,
  `BalanceSheetFXCounterPositionAccount`, `ControlFlag`, `ForeignExchangeGainAccount`, `ForeignExchangeLossAccount`,
  `OffBalanceSheetTypeFlag`, `BalanceSheetAdjustmentAccount`, `OffBalanceSheetAdjustmentAccount`, DFF `Attribute*`.
- `ORA_GENERAL_LEDGER_FX_TRANSFER_SETUP.csv`: `Ledger`, `CurrencyCode`, `BalanceSheetFXPositionAccount`,
  `IncomeStatementAccount`, `IncomeStatementFXPositionAccount`, `IncomeStatementFXCounterPositionAccount`, DFF `Attribute*`.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <LEDGER>` prints no `row:` line.

## Build rows (GUESS)
```json
{"ORA_GENERAL_LEDGER_FX_TRANSFER_SETUP.csv": [{"Ledger": "<LEDGER>", "CurrencyCode": "<CUR>",
  "BalanceSheetFXPositionAccount": "<ACC_BS_POS>", "IncomeStatementAccount": "<ACC_IS>",
  "IncomeStatementFXPositionAccount": "<ACC_IS_POS>", "IncomeStatementFXCounterPositionAccount": "<ACC_IS_CPOS>"}]}
```
Accounts are given as concatenated segment values (GUESS). `ControlFlag` / `OffBalanceSheetTypeFlag` are Y/N (GUESS).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/fx.zip`

## Import (GUESS)
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/fx.zip --project-root <PROJECT_ROOT> --task-name "Manage Accounts for FX Transfer and FX Revaluation in Spreadsheet" --run-dir <RUN>/import`
Expected: status contains `Succeeded` (written with an icon), 0 failed; keep `fsm_process_id`. Never import a ZIP twice.

## Read back (GUESS)
Export to `<RUN>/after`, then
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
Expected: `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.

## Rules and limits
- Only on your own ledger: a row on an existing ledger changes its FX transfer/revaluation postings: UNSAFE.
- No PATCH/DELETE; no existing rows in a ZIP.

## Worked example
Before export: both CSVs 0 rows. ledgersLOV (limit 500): 68 rows (65 ledgers, 3 ledger sets), none with the test
prefix -> not loaded (UNSAFE).
