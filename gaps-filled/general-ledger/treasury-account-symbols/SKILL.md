# Manage Treasury Account Symbols (ORA_FV_MANAGE_TREASURY_ACCOUNT_SYMBOLS) - FSM CSV

## What it is and when to use
U.S. Federal Financials keeps Treasury Account Symbols (TAS): the Treasury fund code of an account, built from a Federal
Account Symbol (agency identifier + main account code) plus authority duration, availability, fund type, financing and
reporting attributes and a start date. Each TAS can also hold a list of Business Event Type Codes (BETC). Use this skill
to create a NEW treasury account symbol through this task's FSM CSV import. It never updates an existing symbol.

Status: NOT LOADED in the live test. VERIFIED: the import needs an existing Federal Account Symbol for the row; without
one the row is skipped with a warning while the import still reports `Succeeded` (see Import). A Federal Account Symbol
has keys `AgencyIdentifier` (max 3 characters) and `MainAccountCode` (max 4 characters), so it cannot carry a long test
prefix. A full successful load is GUESS until it is run on an environment that already has a Federal Account Symbol you
may use (or one your naming rule lets you create).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Treasury Account Symbols" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PREFIX>` | start every new name must have under your naming rule | `FSCRT_XX_` |
| `<TAS>` | new treasury account symbol, **at most 35 characters** (VERIFIED, REST describe) | `<PREFIX>TA1` |
| `<FAS_TITLE>` | `FederalAccountSymbolTitle` of an EXISTING federal account symbol (Prerequisite 2) | |
| `<START>` | start date, `YYYY/MM/DD` | `2026/12/01` |
| `<AUTH_DUR>` | lookup `ORA_FV_AUTHORITY_DURATION_CODE`: A Annual, C Canceled, F Clearing/Suspense, M Multiyear, R Receipt, X No-year (VERIFIED) | `X` |
| `<AVAIL>` | lookup `ORA_FV_AVAILABILITY_TYPE_CODE`: C Canceled, F Clearing/Suspense, X No-year (VERIFIED) | `X` |
| `<FUND_TYPE>` | lookup `ORA_FV_FUND_TYPE` (13 codes, e.g. `ORA_EG` General Fund 0000 - 3899) (VERIFIED) | `ORA_EG` |
| `<FIN_ACCT>` | lookup `ORA_FV_FINANCING_ACCOUNT_CODE`: D Direct, G Guaranteed, N Nonfinancing, P Program Account (VERIFIED) | `N` |
| `<RPT_TYPE>` | lookup `ORA_FV_REPORTING_TYPE`: B GTAS and Data Act, D Data Act, G GTAS Reportable (VERIFIED) | `G` |
| `<PYA>` | lookup `ORA_FV_PRIOR_YEAR_ADJUSTMENT`: B, P, X Not an adjustment to prior-year reporting (VERIFIED) | `X` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
Prefix REST calls with `timeout 60`. First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder
(`<RUN>/before`, `<RUN>/after`). The export file name holds the environment name: never share it. REST answers hold
server addresses and user names: write them with `--output <file>` and show only the fields you need (never `links`,
`CreatedBy`, `LastUpdatedBy`, `LastUpdateLogin`). Use `/standardLookups` for lookups (not `/fndStaticLookups`).

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The lookup codes exist (read-only), one call per lookup type of the Placeholders table, e.g.:
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups/ORA_FV_AUTHORITY_DURATION_CODE/child/lookupCodes --query "fields=LookupCode,Meaning,EnabledFlag" --query onlyData=true --token-cache auto --no-open-browser --output <RUN>/lk_auth.json`
   VERIFIED counts: authority duration 6, availability type 3, fund type 13, financing account 4, reporting type 3,
   prior year adjustment 3. `ORA_FV_PERIOD_OF_AVAILABILITY` had 0 codes (so begin/end year are left empty for a no-year TAS).
2. **A Federal Account Symbol exists** (REQUIRED, VERIFIED by the import message):
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/fedAccountSymbols --query "fields=FederalAccountSymbolTitle,AgencyIdentifier,MainAccountCode" --query onlyData=true --token-cache auto --no-open-browser --output <RUN>/fas.json`
   Take `<FAS_TITLE>` from a row you are allowed to reference. If `"count" : 0`, stop: this task cannot be loaded until a
   federal account symbol exists. Creating one (task "Manage Federal Account Symbols") needs `AgencyIdentifier` (max 3)
   and `MainAccountCode` (max 4) (VERIFIED, `fedAccountSymbols/describe`): a long test prefix does not fit those keys.
3. Federal options are environment-wide; never change them for a test.
4. The symbol is free: the export (below) does not list `<TAS>`, and
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/fedTreasuryAccountSymbols --query "q=TreasuryAccountSymbol LIKE '<PREFIX>%'" --query onlyData=true --token-cache auto --no-open-browser --output <RUN>/tas_before.json` gives `"count" : 0` for `<TAS>`.
5. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_TREASURY_ACCOUNT_SYMBOLS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED):
- `ORA_FV_TREAS_ACCOUNT_SYMBOLS.csv`: `TreasuryAccountSymbol, SubLevelPrefixCode, AllocationTransferAgency,
  AuthorityDurationCode, BegYearOfAvailability, EndYearOfAvailability, AvailabilityTypeCode, SubAccountCode, FundTypeCode,
  FinancingAccountCode, ReportingTypeCode, PriorYearAdjustmentFlag, StartDate, ExpirationDate, CancellationDate, EndDate,
  CopyTreasAccSymbolFlag, Attribute1..15, AttributeNumber1..5, AttributeDate1..5, AttributeCategory, FedAccountSymbolTitle`
- `ORA_FV_TREAS_BETC.csv`: `ORA_FV_TREAS_ACCOUNT_SYMBOLS.TreasuryAccountSymbol, BusinessEventTypeCode, DefaultFlag, Attribute...`
On a site without federal data both have 0 rows (VERIFIED). There is no enabled flag; `EndDate` ends a symbol.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <TAS>` -> no `row:` line.
`<TAS>` must be 35 characters or less.

## Build rows (JSON)
`<RUN>/rows.json` (written from the export columns; the export had no row to copy). The parent link is
`FedAccountSymbolTitle` (VERIFIED: an empty value is refused as "Fed Account Symbol Title 'null'"):
```json
{"ORA_FV_TREAS_ACCOUNT_SYMBOLS.csv": [{"TreasuryAccountSymbol": "<TAS>", "FedAccountSymbolTitle": "<FAS_TITLE>", "AuthorityDurationCode": "<AUTH_DUR>", "AvailabilityTypeCode": "<AVAIL>", "FundTypeCode": "<FUND_TYPE>", "FinancingAccountCode": "<FIN_ACCT>", "ReportingTypeCode": "<RPT_TYPE>", "PriorYearAdjustmentFlag": "<PYA>", "StartDate": "<START>"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --max-len 35 --out <RUN>/<TAS>.zip`
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<TAS>.zip --match <TAS>` shows one `row:`.
GUESS: with a valid `<FAS_TITLE>` these columns are enough for a no-year TAS; an annual/multiyear TAS also needs
`BegYearOfAvailability`/`EndYearOfAvailability`. On JBO-27014 "Attribute X ... is required", add X and retry with a new
symbol. BETC rows (`ORA_FV_TREAS_BETC.csv`) are optional and need existing business event type codes (GUESS).

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<TAS>.zip --project-root <PROJECT_ROOT> --task-name "Manage Treasury Account Symbols" --run-dir <RUN>/import`
No typing needed. Keep `fsm_process_id`. Never import the same ZIP twice.
**Do not trust the status alone** (VERIFIED): without a federal account symbol the result was status `Succeeded`
(written with an icon), total 2, loaded 2, failed 0, but `TreasuryAccountSymbolsVO` "Completed with warnings", 1 row with
warning, and the log file in `<RUN>/import/logs/` says: Treasury Account Symbols BO is dependent on Federal Account
Symbols BO; Fed Account Symbol Title 'null' has to be imported prior to import of this Treasury Account Symbols BO.
Nothing was created. Expected with a valid parent (GUESS): `Succeeded` and no "Completed with warnings" line. Always do the
read back.

## Read back
`timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/fedTreasuryAccountSymbols --query "q=TreasuryAccountSymbol='<TAS>'" --query onlyData=true --token-cache auto --no-open-browser --output <RUN>/tas_after.json` -> `"count" : 1` (GUESS after a load).
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_TREASURY_ACCOUNT_SYMBOLS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
Expected after a load (GUESS): `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
After the skipped row (VERIFIED): `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`, REST `"count" : 0`.

## Rules and limits
- `TreasuryAccountSymbol`: at most 35 characters (VERIFIED, REST describe). `SubLevelPrefixCode` 2, `AllocationTransferAgency` 3,
  `SubAccountCode` 3, begin/end year 4 (VERIFIED, describe).
- Parent Federal Account Symbol is required (VERIFIED). Its keys `AgencyIdentifier` max 3 and `MainAccountCode` max 4
  (VERIFIED, describe); `FederalAccountSymbolTitle` max 240. A long test prefix cannot fit the keys: do not invent
  unprefixed codes; ask the owner of the naming rule for an approved test federal account symbol.
- New symbols only; never put an existing symbol's row in the ZIP (merge by key = update). No disable flag; a loaded
  symbol stays in the shared list (set `EndDate` only on your own new symbol, GUESS).
- REST resources (VERIFIED, read with GET): `fedTreasuryAccountSymbols` (child `fedTASBusinessEventTypeCodes`),
  `fedAccountSymbols`.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 `FSCRT_SS_GF_TA1` (no-year: X/X, fund type `ORA_EG`, financing `N`, reporting `G`, prior year `X`, start
`2026/12/01`, no federal account symbol because the environment had none) -> ProcessId 4507159, status `Succeeded` 2/2 but
`TreasuryAccountSymbolsVO` completed with warnings: "Fed Account Symbol Title 'null' has to be imported prior". REST
`fedTreasuryAccountSymbols` count 0; compare `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`. Nothing
created. Loading stopped there: `fedAccountSymbols` count 0, and a new federal account symbol cannot carry the test
prefix (3 + 4 character keys).
