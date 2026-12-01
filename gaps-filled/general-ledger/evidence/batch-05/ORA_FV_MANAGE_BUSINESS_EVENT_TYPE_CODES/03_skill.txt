# Manage Business Event Type Codes (ORA_FV_MANAGE_BUSINESS_EVENT_TYPE_CODES) - FSM CSV

## What it is and when to use
Business Event Type Codes (BETC) are U.S. Federal Financials codes that tell Treasury what kind of payment or collection
a transaction is. Use this skill to create a NEW, disabled BETC through this task's FSM CSV import. It never updates an
existing code. Status: NOT LOADED in the test. VERIFIED: the code column holds at most 8 characters, so a code that starts
with a long test prefix (e.g. `FSCRT_SS_GF_`, 12 characters) cannot be loaded; the import refuses it (JBO-27040).
The row shape below is the export's header filled in; that a valid 8-character code loads is GUESS.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds "Manage Business Event Type Codes" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<BETC>` | new code, at most 8 characters (VERIFIED limit), upper case | `TSTBE1` |
| `<BETC_NAME>` | name, at most 100 characters (REST describe) | `Test business event type` |
| `<TYPE_CODE>` / `<PAYCOLL_CODE>` / `<FUND_DERIV_CODE>` | lookup codes for type, payment-or-collection, funding derivation (optional; GUESS whether required) | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before`, `<RUN>/after`). The export ZIP
name holds the environment name: never share it. REST answers hold server addresses and user names: show only the fields
you need (`grep -E '"count"|"BusinessEventTypeCode"'`).

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The REST resource exists and shows the column limits (read-only):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/fedBusinessEventTypeCodes/describe --token-cache auto --no-open-browser`
   VERIFIED: `BusinessEventTypeCode` string precision 8 (mandatory), `BusinessEventTypeName` precision 100 (mandatory),
   `AdjustmentBETCCode` precision 8; type, payment-or-collection, enabled and funding derivation are lookup-backed.
2. The code is free: `python3 <REST> /fscmRestApi/resources/11.13.18.05/fedBusinessEventTypeCodes --query "q=BusinessEventTypeCode='<BETC>'" --query "fields=BusinessEventTypeCode" --token-cache auto --no-open-browser` -> `"count": 0`.
3. Your naming rule must fit 8 characters. If every new code must start with a prefix longer than 8 characters, stop here:
   the task cannot be loaded under that rule (VERIFIED).
4. Import route: an FSCR project with an active Run Book that holds the task (`runID` in `core/data-loader/config/env.properties`;
   `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).
5. GUESS: U.S. Federal Financials (federal options for the ledger) may need to be set up; not reached in the test. Do not set
   federal options up for a test: they are environment-wide.

## Export (read-only; gives the CSV header)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_BUSINESS_EVENT_TYPE_CODES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
File (VERIFIED): `ORA_FV_BETC.csv` (0 rows in the test environment). Columns: BusinessEventTypeCode, ActiveFlag,
AdjBusinessEventTypeCode, Attribute1-15, AttributeCategory, AttributeDate1-5, AttributeNumber1-5, BusinessEventTypeName,
PaymentOrCollectionCode, SeedDataSource, TypeBusinessEventTypeCode, FundingDerivationTypeCode.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <BETC>` -> no `row:` line.
Also Prerequisite 2 (`"count": 0`).

## Build rows (JSON)
`<RUN>/rows.json` (GUESS beyond the code length; `ActiveFlag` N = disabled):
```json
{"ORA_FV_BETC.csv": [{"BusinessEventTypeCode": "<BETC>", "BusinessEventTypeName": "<BETC_NAME>", "ActiveFlag": "N", "TypeBusinessEventTypeCode": "<TYPE_CODE>", "PaymentOrCollectionCode": "<PAYCOLL_CODE>", "FundingDerivationTypeCode": "<FUND_DERIV_CODE>"}]}
```
Leave the three lookup codes empty if unknown; if Oracle then names a required column (JBO-27014), fill that one only.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <BETC> --stamp-now --max-len 8 --out <RUN>/<BETC>.zip`

## Import
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<BETC>.zip --match <BETC>` shows one `row:`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<BETC>.zip --project-root <PROJECT_ROOT> --task-name "Manage Business Event Type Codes" --run-dir <RUN>/import`
Expected (GUESS): status contains `Succeeded` (written with an icon), 1 loaded, 0 failed; keep `fsm_process_id`.
VERIFIED refusal for a code over 8 characters: status `Failed`, 1 failed, log
`JBO-27040: Value <code> for field BusinessEventTypeCode exceeds the maximum` (object "Federal Business Event Type Codes",
detail object `BusinessEventTypeCodeService`). A refused row creates nothing (REST count 0, VERIFIED).
Never import the same ZIP twice; read `log_messages` in `<RUN>/import/import_result.json`.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_BUSINESS_EVENT_TYPE_CODES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <BETC>`
   -> expected SUMMARY with 1 added row in `ORA_FV_BETC.csv`, `removed_or_changed_existing_rows=0`, ending `-> PASS` (GUESS: not reached).
3. `python3 <REST> /fscmRestApi/resources/11.13.18.05/fedBusinessEventTypeCodes --query "q=BusinessEventTypeCode='<BETC>'" --query "fields=BusinessEventTypeCode,BusinessEventTypeName,Enabled" --token-cache auto --no-open-browser` -> `"count": 1`.

## Rules and limits
- `BusinessEventTypeCode` max 8 characters (VERIFIED by REST describe and by the import error). `AdjBusinessEventTypeCode` also 8.
- New codes only; never put an existing code's row in the ZIP (merge by key = update). No PATCH, no DELETE.
- A naming rule that needs a prefix longer than 8 characters makes this task impossible to load: report it as a limit, do not
  shorten to an unprefixed or real-looking code.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 `FSCRT_SS_GF_BE1` (15 characters, disabled) -> ProcessId 4503362, Failed 0/1: JBO-27040 value exceeds the maximum
for BusinessEventTypeCode. REST after: count 0 for `FSCRT%`. Loading stopped there (prefix rule cannot fit 8 characters).
