# Manage Clearing Accounts Reconciliation (ORA_GL_MANAGE_CLEARING_ACCOUNTS_RECONCILIATION) - FSM CSV

## What it is and when to use
A reconciliation type (Oracle table `GL_RECONCILIATION_RULES`) says which clearing accounts of a chart of accounts are
reconciled, how journal lines are matched (account matching rule), from which accounting date, and with which tolerance.
Use this skill to create ONE NEW, disabled reconciliation type through this task's FSM CSV import. It never updates an
existing type. VERIFIED: the import loaded a new type (Succeeded 1/1) and the task export lists it (compare PASS).

A type does nothing while `EnabledFlag` is `N`. Even when enabled, the reconcile processes only use journal lines with an
accounting date on or after `StartDate`, on natural account values whose Reconcile attribute is Yes (Oracle docs).
A far-future `StartDate` (here `2099/12/31`) therefore keeps a test type from ever matching real lines.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Clearing Accounts Reconciliation" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<NAME>` | new reconciliation type name (DB limit 60 characters, unique across all charts; 15 characters loaded fine) | `MYCO_CLR_RECON1` |
| `<DESC>` | description (DB limit 240) | `Test clearing reconciliation, disabled` |
| `<COA_CODE>` | `StructureInstanceCode` of an existing chart of accounts instance (Prerequisite 1) | |
| `<MATCH_CODE>` | account matching rule code (Prerequisite 2) | `ACCOUNT_COMBINATION` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`before/`, `after/`); the ZIP file name holds
the environment name: never share it. REST answers hold `links[].href` (server address) and user names: show only the
fields you need, and run REST calls with `timeout 60` (a refused call can fall back to a sign-in listener).

## Sign-in
If a cached token still works (`--token-cache auto`; the REST reads below do not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Chart of accounts (read-only):
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/chartOfAccountsLOV --query "q=StructureInstanceCode='<COA_CODE>'" --token-cache auto --no-open-browser | grep -E '"count"|"Name"|"StructureInstanceCode"|"EnabledFlag"'`
   -> `"count": 1`, `EnabledFlag` true. VERIFIED. Prefer a chart used only by test ledgers; list its ledgers with
   `ledgersLOV --query "q=ChartOfAccountsId=<StructureInstanceNumber>"` (ledgersLOV `ChartOfAccountsId` = the chart's
   `StructureInstanceNumber`, VERIFIED).
2. Account matching rule code. The lookup type is `ORA_GL_RECON_MATCHING_RULE` ("Reconciliation Account Matching Rule"),
   found with `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/genericLookups --query "q=ApplicationShortName='GL'" --query "fields=LookupType,Meaning" --query "limit=500" --token-cache auto --no-open-browser`
   (VERIFIED). Its codes could NOT be read by REST on the test environment: `genericLookups/<id>/child/lookupCodes`
   returns `"count": 0`, `standardLookups`/`commonLookups`/`setEnabledLookups` answer 404 for this type, the `*LookupsLOV`
   resources return 0. Oracle docs name three rules: By Primary Balancing Segment, Natural Account; By Primary Balancing
   Segment, Natural Account, Cost Center; By Account Combination. VERIFIED: `ACCOUNT_COMBINATION` was accepted by the import
   and is stored. GUESS: that it is a real lookup code (the import may not check the lookup); the codes of the other two
   rules are unknown. Check on the "Manage Clearing Accounts Reconciliation" page before you enable a type.
3. The name is free: the export (below) has no row with `<NAME>` (names are unique over all charts).
4. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_GL_MANAGE_CLEARING_ACCOUNTS_RECONCILIATION --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
File (VERIFIED): `ORA_GL_RECONCILIATION_RULE.csv` only (one business object). It may hold 0 rows; then there is no row to
copy and you write the row in full (below). Columns: ReconRuleName, Description, ToleranceAmount, TolerancePercentage,
StartDate, EnabledFlag, AutoReconRunDate, AccountMatchingRuleCode, FlexFilter (XML, the account filter), Attribute*,
who-columns, Name1, StructureInstanceCode.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <NAME>` must show no `row:`.

## Build rows (JSON, written in full)
`<RUN>/rows.json`:
```json
{"ORA_GL_RECONCILIATION_RULE.csv": [{"ReconRuleName": "<NAME>", "Description": "<DESC>", "ToleranceAmount": "", "TolerancePercentage": "", "StartDate": "2099/12/31", "EnabledFlag": "N", "AutoReconRunDate": "", "AccountMatchingRuleCode": "<MATCH_CODE>", "FlexFilter": "", "Name1": "", "StructureInstanceCode": "<COA_CODE>"}]}
```
- Dates are `YYYY/MM/DD` (VERIFIED). `StartDate` is required in the table (not null).
- `Name1` left empty = a type at chart of accounts level (no ledger); this loaded (VERIFIED). GUESS: `Name1` is the ledger
  name (the table has a nullable `LEDGER_ID`); not tried.
- `FlexFilter` left empty loaded (VERIFIED). The account filter is an XML value (`XMLTYPE`); its format was not found
  (no row with a filter in any export or doc), so a narrow filter is NOT tested. An empty filter means all reconcilable
  accounts of the chart: keep the type disabled with the far-future `StartDate`.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <NAME> --stamp-now --out <RUN>/<NAME>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<NAME>.zip --match <NAME>` shows one `row:`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<NAME>.zip --project-root <PROJECT_ROOT> --task-name "Manage Clearing Accounts Reconciliation" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0,
log "Detail Object: GlReconciliationRules ... 1 rows were processed. 0 rows of them failed". Keep `fsm_process_id`.
Never import the same ZIP twice. If the run ends with `UPLOAD: no load id found` (connection dropped), wait 2 minutes,
export again and list the latest data sets read-only
(`timeout 60 python3 <REST> /hcmRestApi/resources/latest/dataLoaderDataSets --query "orderBy=CreationDate:desc" --query "limit=20" --query "onlyData=true" --query "fields=DataSetName,DataSetStatus,CreationDate,DataSetRequestId" --token-cache auto --no-open-browser`).
If your ZIP name is not there and the export has no row, nothing was loaded: build a new ZIP with a new `<NAME>`.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_GL_MANAGE_CLEARING_ACCOUNTS_RECONCILIATION --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <NAME>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <NAME>` shows your row with
   `EnabledFlag` `N`, your `StartDate`, `AccountMatchingRuleCode` and `StructureInstanceCode`.
No REST resource for reconciliation types was found; the export is the proof.

## Rules and limits
- New types only. Never put an existing type's row in the ZIP (merge by key = update).
- Keep test types disabled (`EnabledFlag` `N`) with a far-future `StartDate`; do not set `AutoReconRunDate`.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Test chart of accounts, `<MATCH_CODE>` `ACCOUNT_COMBINATION`, StartDate 2099/12/31, EnabledFlag N:
try 1 `FSCRT_SS_GF_CR1` -> connection dropped while starting the load, no data set and no row (nothing created);
try 2 `FSCRT_SS_GF_CR2` -> ProcessId 4507186, Succeeded 1/1; compare PASS (`added_prefix_rows=1`, 0 changed).
