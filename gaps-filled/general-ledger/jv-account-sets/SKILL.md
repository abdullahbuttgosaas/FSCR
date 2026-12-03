# Manage Joint Venture Account Sets (ORA_FIN_JV_MANAGE_ACCOUNT_SETS) - FSM CSV

## What it is and when to use
A joint venture account set is a named Joint Venture Management object that groups ledger accounts (through filter sets,
filters and filter values) for use in joint venture processing. It is defined either for one joint venture or for a
ledger. Use this skill to create a NEW account set (header, US translation, one filter set and its translation) through
this task's FSM CSV import. It never updates an existing account set.

Status of this skill: the import route, file names, columns, status codes and a name-length check are VERIFIED. The load
itself was NOT proven: once the rows passed Oracle's length checks, Oracle refused them with `JV_FEATURE_DISABLED`
("The Joint Venture Management functional area must be enabled to use this functionality") on an environment where
Joint Venture Management is not opted in. Row values below are therefore GUESS until a run on an environment with the
functional area enabled reports `Succeeded`.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Joint Venture Account Sets" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<AS_CODE>` | new account set short name, upper case, letters/digits/underscore (15 characters passed the length check, VERIFIED) | `MYCO_AS1` |
| `<AS_NAME>` | account set name; keep it short (32 characters was refused, 15 passed, VERIFIED; exact maximum not seen) | `MYCO_AS1` |
| `<AS_DESC>` | description | `Test account set` |
| `<FS_CODE>` | new filter set short name | `MYCO_FS1` |
| `<FS_NAME>` | filter set name; keep it short (32 characters refused, 15 passed, VERIFIED) | `MYCO_FS1` |
| `<LEDGER>` | existing ledger name (read live, step 3 of Prerequisites) | `<a primary ledger name>` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; `<GF>` = `gaps-filled/common-features/scripts`.

## Run notes
- First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before`, `<RUN>/after`).
- The export ZIP file name holds the environment name: never share it or paste it anywhere.
- REST answers hold server addresses (`links[].href`) and user names: show only the fields you need with `grep`.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Joint Venture Management must be enabled (opted in) on the environment. Without it every row is refused with
   `JV_FEATURE_DISABLED` (VERIFIED). This is an environment-wide opt-in that other people's work depends on: do not change
   it yourself; ask the environment owner. Joint venture system options may also be needed (GUESS; not reached).
2. Status codes, read-only (lookup `ORA_JV_ACCOUNT_SET_STATUS`):
   `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/ORA_JV_ACCOUNT_SET_STATUS/child/lookupCodes" --query "fields=LookupCode,Meaning" --token-cache auto --no-open-browser | grep -E '"count"|"LookupCode"|"Meaning"'`
   VERIFIED: `ORA_JV_ACTIVE` (Active), `ORA_JV_INACTIVE` (Inactive), `ORA_JV_PENDING` (Editing). The CSV has one column
   `AccountSetStatus`; whether it takes the meaning (`Inactive`) or the code (`ORA_JV_INACTIVE`) is GUESS (the meaning
   passed to the feature check, which does not prove it is accepted).
3. Ledger name, read-only:
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/ledgersLOV --query "limit=200" --token-cache auto --no-open-browser | grep -E '"Name"|"LedgerCategoryCode"' | paste - - | grep PRIMARY`
   (VERIFIED: in each item `LedgerCategoryCode` comes before `Name`). Pick one `<LEDGER>`.
4. The code is free (REST resource exists, VERIFIED with GET):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/jointVentureAccountSets --query "limit=500" --token-cache auto --no-open-browser | grep -E '"count"|"AccountSetShortName"'`
   -> `<AS_CODE>` is not listed (field name in REST is GUESS; the GET answered `"count": 0`).
5. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FIN_JV_MANAGE_ACCOUNT_SETS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED), plus the metadata XML (never print it):
- `ORA_JV_ACCOUNT_SET.csv`: AccountSetShortName, AccountSetName, AccountSetDescription, AccountSetStatus, JointVenture,
  Ledger, UseJvLedgerFlag, ValidatePrimSegValuesFlag, IncludePrimSegValuesFlag, DFF columns, DistributableFlag,
  DistributionOnlyFlag, BillableAssetFlag, AssignmentRulesFlag, OverheadMethodsFlag, PartnerContributionsFlag, CarriedInterestFlag
- `ORA_JV_ACCOUNT_SET_TRANSLATION.csv`: ORA_JV_ACCOUNT_SET.AccountSetShortName, AccountSetName, AccountSetDescription, Language, SourceLang
- `ORA_JV_FILTER_SET.csv`: ORA_JV_ACCOUNT_SET.AccountSetShortName, AccountFilterSetShortName, AccountFilterSetName, AcctFilterSetDescription, DFF columns
- `ORA_JV_FILTER_SET_TRANSLATION.csv`: ORA_JV_ACCOUNT_SET.AccountSetShortName, ORA_JV_FILTER_SET.AccountFilterSetShortName, AccountFilterSetName, AcctFilterSetDescription, Language, SourceLang
- `ORA_JV_FILTER.csv`: ORA_JV_ACCOUNT_SET.AccountSetShortName, ORA_JV_FILTER_SET.AccountFilterSetShortName, SegmentCode, Operator, SegmentLowValue, SegmentHighValue, DFF columns
- `ORA_JV_FILTER_VALUE.csv`: parent keys (account set, filter set, filter SegmentCode/Operator/SegmentLowValue/SegmentHighValue), SegmentValue
Often 0 rows each.

## Name check (right after the export)
`python3 <GF>/inspect_export.py <RUN>/before/*.zip --match <AS_CODE>` -> 0 matching rows in every CSV. If the code
exists, pick a new one (never re-send an existing account set: merge by key = update).

## Build rows (JSON, written in full)
`<RUN>/rows.json` (GUESS until a load succeeds; columns VERIFIED). Ledger-based, no joint venture, inactive:
```json
{"ORA_JV_ACCOUNT_SET.csv": [{"AccountSetShortName": "<AS_CODE>", "AccountSetName": "<AS_NAME>", "AccountSetDescription": "<AS_DESC>", "AccountSetStatus": "Inactive", "Ledger": "<LEDGER>", "UseJvLedgerFlag": "N", "ValidatePrimSegValuesFlag": "N", "IncludePrimSegValuesFlag": "N"}],
 "ORA_JV_ACCOUNT_SET_TRANSLATION.csv": [{"ORA_JV_ACCOUNT_SET.AccountSetShortName": "<AS_CODE>", "AccountSetName": "<AS_NAME>", "AccountSetDescription": "<AS_DESC>", "Language": "US", "SourceLang": "US"}],
 "ORA_JV_FILTER_SET.csv": [{"ORA_JV_ACCOUNT_SET.AccountSetShortName": "<AS_CODE>", "AccountFilterSetShortName": "<FS_CODE>", "AccountFilterSetName": "<FS_NAME>", "AcctFilterSetDescription": "Test filter set"}],
 "ORA_JV_FILTER_SET_TRANSLATION.csv": [{"ORA_JV_ACCOUNT_SET.AccountSetShortName": "<AS_CODE>", "ORA_JV_FILTER_SET.AccountFilterSetShortName": "<FS_CODE>", "AccountFilterSetName": "<FS_NAME>", "AcctFilterSetDescription": "Test filter set", "Language": "US", "SourceLang": "US"}]}
```
Whether a filter set needs at least one filter (`ORA_JV_FILTER.csv`: SegmentCode, Operator, low/high values) is GUESS.
`python3 <GF>/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <AS_CODE prefix> --stamp-now --out <RUN>/import/as.zip`
(VERIFIED: builds, 1 row in each of the 4 CSVs.)

## Import
Check the ZIP: `python3 <GF>/inspect_export.py <RUN>/import/as.zip --match <AS_CODE>` shows one `row:` in each of the 4 CSVs.
`python3 <GF>/gf_import.py --zip <RUN>/import/as.zip --project-root <PROJECT_ROOT> --task-name "Manage Joint Venture Account Sets" --run-dir <RUN>/import`
Expected with the functional area enabled (GUESS): status contains `Succeeded` (written with an icon), total 1, loaded 1,
failed 0 (Oracle counts one "Account Set" object). Keep `fsm_process_id`.
Seen (VERIFIED):
- Names of 32 characters: `Failed`, 1 failed, `JBO-27040: Value ... for field AccountSetName exceeds the maximum length allowed`
  (same for `AccountFilterSetName`). The short message in `import_result.json` is cut; read the full text in
  `<RUN>/import/logs/*.log`. Length checks run before the feature check.
- Without Joint Venture Management: `Failed`, 1 failed, `Message Code: JV_FEATURE_DISABLED`; nothing is created.
Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FIN_JV_MANAGE_ACCOUNT_SETS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 <GF>/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <AS_CODE prefix>`
   Expected after a successful load (GUESS): `SUMMARY added_prefix_rows=4 removed_or_changed_existing_rows=0 -> PASS`
   (account set, translation, filter set, filter set translation). After a refused load (VERIFIED):
   `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.
3. REST: `python3 <REST> /fscmRestApi/resources/11.13.18.05/jointVentureAccountSets --query "limit=500" --token-cache auto --no-open-browser | grep -E '"count"|"AccountSetShortName"'` -> lists `<AS_CODE>` (GUESS).

## Rules and limits
- New account sets only; never put an existing account set or its filter rows in the ZIP (merge by key = update). No PATCH, no DELETE.
- Use status Inactive and a ledger-based definition (no joint venture) for test records.
- Never enable Joint Venture Management or create joint venture system options just to test: environment-wide.
- Name length: `AccountSetName` and `AccountFilterSetName` refused at 32 characters, passed at 15 (VERIFIED); the
  short names passed at 15. Oracle's exact maxima were not seen.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 `FSCRT_SS_GF_AS1` / filter set `FSCRT_SS_GF_FS1` (names 32 characters) -> ProcessId 4507156, Failed 0/1, JBO-27040
name too long; export after: added 0, changed 0.
Try 2 `FSCRT_SS_GF_AS2` / `FSCRT_SS_GF_FS2` (names = short names, 15 characters) -> ProcessId 4507167, Failed 0/1,
`JV_FEATURE_DISABLED`; compare `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`; REST count 0.
No further tries: the cause is the environment functional area, not the rows.
