# Manage Intercompany Transaction Types (FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES) - FSM CSV

## What it is and when to use
An intercompany transaction type classifies intercompany transactions (approval needed, invoicing, conversion rate
type). Use this skill to create a NEW transaction type through the FSM setup task CSV import. It never updates an
existing type. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project `project/<id>` with an active, bound Run Book that holds the task "Manage Intercompany Transaction Types" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root (exports hold user names; export file names hold the environment name) | |
| `<CODE>` | new type code and name, upper case, letters/digits/underscore, **at most 15 characters** (VERIFIED: 15 loaded; 16 was refused with JBO-27040 "exceeds the maximum length" for TrxTypeCode) | `MYCO_IC_SERVICE` |
| `<DESC>` | description, plain text | `Intercompany service charges` |
| `<ENABLED>` | `Y` usable in transactions, `N` not. Use `N` while testing | `N` |
| `<APPROVE>` | `Y` the receiver must approve manually, `N` no | `N` |
| `<INVOICE>` | `Y` create receivables/payables invoices, `N` no | `N` |
| `<RATE_TYPE>` | a conversion rate type name that exists; read it live (Prerequisite 1) | `Corporate` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts:
`gaps-filled/common-features/scripts/`. First create the run folder: `mkdir -p <RUN>`. Export ZIPs are named `<environment name>_setup_task_csv_export_<task>_<number>.zip` (written `<RUN>/before/*.zip` below); never share that name.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in with their own login). About one hour; on 401/403 sign in again.

## Prerequisites
1. The conversion rate type exists. Read it live:
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/currencyConversionTypesLOV --query "q=UserConversionType='<RATE_TYPE>'" --token-cache auto --no-open-browser`
   must return one item. VERIFIED (`Corporate` is seeded).
2. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Name check (right after this export): `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints the file summaries but no `row:` line.
Files: `FUN_INTERCO_TRANSACTION_TYPE.csv` and `FUN_INTERCO_TRANSACTION_TYPE_TRANSLATION.csv` (parent column
`FUN_INTERCO_TRANSACTION_TYPE.TrxTypeCode`). When you show rows, leave out CreatedBy/LastUpdatedBy (user names).

## Build rows
`<RUN>/rows.json`:
```json
{"FUN_INTERCO_TRANSACTION_TYPE.csv": [{"TrxTypeCode": "<CODE>", "TrxTypeName": "<CODE>", "Description": "<DESC>", "EnabledFlag": "<ENABLED>", "ManualApproveFlag": "<APPROVE>", "AllowInvoicingFlag": "<INVOICE>", "VatTaxableFlag": "N", "AllowInterestAccrualFlag": "N", "DFFTransferFlag": "N", "MasterIntercoTrxFlag": "N", "UserConversionType": "<RATE_TYPE>"}],
 "FUN_INTERCO_TRANSACTION_TYPE_TRANSLATION.csv": [{"FUN_INTERCO_TRANSACTION_TYPE.TrxTypeCode": "<CODE>", "Language": "US", "SourceLang": "US", "TrxTypeName": "<CODE>", "Description": "<DESC>"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --max-len 15 --out <RUN>/<CODE>.zip`
(`--max-len 15` stops the build when the code is too long.)
Check the ZIP: `inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows exactly one `row:` per CSV and the files say 1 row.

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Intercompany Transaction Types" --run-dir <RUN>/import`
Expected: status contains `Succeeded` (written with an icon), 1 loaded, 0 failed (the log counts the TransactionType object: "1 rows"). Keep `fsm_process_id`
from `<RUN>/import/import_result.json`. Never import the same ZIP twice; after a dropped connection wait 2 minutes and
read back (`--resume-id <data_loader_request_id>` only re-reads a finished load).

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   (both arguments are ZIP files). The last line must be `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS` (1 row in each CSV; counts go from N to N+1).
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows your values (EnabledFlag, UserConversionType ...).
No REST resource for transaction types was found; the export is the proof.

## Rules and limits
- New types only. Never put an existing type's row in the ZIP (an FSM import merges by key and would update it).
- No delete through this route; a test type stays. Keep it disabled.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_IT1` (disabled, no approval, no invoicing, Corporate) -> FSM ProcessId 4489804, Succeeded 1/1;
compare PASS (N -> N+1 rows per CSV, 0 changed). A 16-character code (`FSCRT_SS_GF_IT1F`, ProcessId 4489832)
was refused: JBO-27040, nothing created (compare `added_prefix_rows=0 ... -> CHECK`).
