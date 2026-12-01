# Manage Intercompany Receivables Assignment (FUN_MANAGE_INTERCOMPANY_RECEIVABLES_ASSIGNMENT) - FSM CSV

## What it is and when to use
For intercompany transactions that create invoices, Receivables needs a customer and a memo line per business unit and
intercompany transaction type. This mapping says which ones. Use this skill to add a NEW mapping (business unit +
transaction type) through the FSM setup task CSV import. It never updates an existing mapping. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Intercompany Receivables Assignment" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<BU>` | business unit name (must exist; read it live) | |
| `<TRX_TYPE>` | intercompany transaction type code. It must be ENABLED (a disabled type is refused). For a test, create your own enabled type first (Prerequisite 2) | |
| `<CUSTOMER>` / `<MEMO_LINE>` | Receivables customer and memo line; Oracle's defaults are in the intercompany system options (Prerequisite 3) | |
| `<CUST_SET>` / `<MEMO_SET>` | reference data set codes of customer and memo line (from the system options) | `COMMON` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder; its name holds the environment name, which the
export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The business unit: `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/finBusinessUnitsLOV --query "q=BusinessUnitName='<BU>'" --token-cache auto --no-open-browser`
   -> `"count": 1`. VERIFIED.
2. An ENABLED intercompany transaction type. With a disabled type the import refuses the row: FUN_TRX_TYPE_NOT_FOUND "The
   transaction type doesn't exist" (VERIFIED). For a test, create a new enabled type with the
   intercompany-transaction-types skill (EnabledFlag `Y`, code at most 15 characters) instead of enabling someone's type.
3. Customer and memo line: export task FUN_MANAGE_INTERCOMPANY_SYSTEM_OPTIONS (read-only) and read `RaCustName`,
   `ArMemoName`, `RaCustSetCode`, `ArMemoSetCode` in `FUN_INTERCO_SYSTEM_OPTION.csv` (show only those columns: the file
   has user-name columns). VERIFIED that these defaults load.
4. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_RECEIVABLES_ASSIGNMENT --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `FUN_TRX_TYPE_AR_MAPPING.csv` (BuName, TrxTypeCode, RaCustName, MemoLineName, RaCustSetCode, ArMemoSetCode,
NegRecTxnType, StandardCreditMemoFlag).
Mapping check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <TRX_TYPE>` prints no
`row:` line for your business unit (a second row with the same BU and type would update the first).

## Build rows
```json
{"FUN_TRX_TYPE_AR_MAPPING.csv": [{"BuName": "<BU>", "TrxTypeCode": "<TRX_TYPE>", "RaCustName": "<CUSTOMER>", "MemoLineName": "<MEMO_LINE>", "RaCustSetCode": "<CUST_SET>", "ArMemoSetCode": "<MEMO_SET>", "StandardCreditMemoFlag": "N"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <TRX_TYPE> --stamp-now --out <RUN>/mapping.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/mapping.zip --match <TRX_TYPE>` shows one `row:`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/mapping.zip --project-root <PROJECT_ROOT> --task-name "Manage Intercompany Receivables Assignment" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), 1 loaded, 0 failed. Keep `fsm_process_id`.
On a refusal read `log_messages` in `<RUN>/import/import_result.json` (a refused row creates nothing). Never import the
same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_RECEIVABLES_ASSIGNMENT --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <TRX_TYPE>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
No REST resource was found; the export is the proof.

## Rules and limits
- New mappings only, and only for your own transaction type on a shared environment (a mapping for someone else's type
  changes how their intercompany invoices are created).
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 with the disabled own type `FSCRT_SS_GF_ITR` -> ProcessId 4502979, refused FUN_TRX_TYPE_NOT_FOUND, nothing created.
Prerequisite: new enabled type `FSCRT_SS_GF_IT2` (ProcessId 4502992). Try 2 mapping for `FSCRT_SS_GF_IT2` in an existing
business unit with the system-option defaults -> ProcessId 4502997, Succeeded 1/1; compare PASS (`added_prefix_rows=1`, 0 changed).
