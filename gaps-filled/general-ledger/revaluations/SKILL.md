# Manage Revaluations (GL_CREATE_REVALUATION_DEFINITION) - FSM CSV

## What it is and when to use
A revaluation definition tells General Ledger which foreign-currency balances to revalue (which currencies, which
accounts), which conversion rate to use (daily rate type, period rate or one-time rate) and where to post the unrealized
gain or loss. Use this skill to create a NEW definition through the FSM setup task CSV import. It never updates an
existing definition and it never runs a revaluation (no "Revalue Balances" process is submitted). VERIFIED (loaded and
read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Revaluations" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<NAME>` | new definition name, max 35 characters (table limit `NAME VARCHAR2(35)`) | `MYCO_REVAL_01` |
| `<COA>` | chart of accounts structure instance code | |
| `<RATE_TYPE>` | an existing conversion rate type (UserConversionType) | `Corporate` |
| `<GAIN>` / `<LOSS>` | existing account combination, segment values joined by the chart delimiter | `01-000-7990-01` |
| `<SEGn_LOW>` / `<SEGn_HIGH>` | low and high value of segment n for the account range | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
REST client: `core/fusion-api/rest-api-client/scripts/fusion_rest_client.py` (written `<REST>` below).
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`); its
name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).
Wrap read-only REST calls in `timeout 60`: a 401/403 makes the client start a new sign-in and wait.

## Prerequisites
1. Chart of accounts: `<COA>`, its segment order and delimiter. Read them from a read-only export of the task
   `ORA_GL_CREATE_CROSS_VALIDATION_RULES_IN_SPREADSHEET` (files `KEY_FLEXFIELD_STRUCTURE.csv` column `Delimiter`,
   `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv` columns `SegmentCode`, `ColumnName` = SEGMENTn, `SequenceNumber`).
   The chart id is in `ledgersLOV`:
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/ledgersLOV --query "fields=Name,ChartOfAccountsId,CurrencyCode" --query onlyData=true --query limit=500 --token-cache auto --no-open-browser` VERIFIED.
2. Gain and loss accounts: existing, enabled combinations of that chart:
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/accountCombinationsLOV --query "q=_CHART_OF_ACCOUNTS_ID=<COA_ID>" --query limit=25 --query onlyData=true --token-cache auto --no-open-browser`
   (one column per segment, `EnabledFlag`, `AccountType`). Adding `AccountType='E'` to `q` returned HTTP 500; filter locally. VERIFIED.
3. Conversion rate type: `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/currencyConversionTypesLOV --query limit=50 --query onlyData=true --token-cache auto --no-open-browser`
   and use its `UserConversionType` (for example `Corporate`). VERIFIED.
4. Import route: an FSCR project with an active Run Book that holds the task.

No REST resource for revaluation definitions exists (`revaluations`, `currencyRevaluations`, `generalLedgerRevaluations`
return HTTP 404), and the GL revaluation lookups are not in `standardLookups`/`commonLookups`. The valid codes below were
found by import errors. VERIFIED.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_CREATE_REVALUATION_DEFINITION --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED): `GL_CURR_REVALUATION_DEF.csv` (one row per definition) and `ORA_GL_REVALUATION_RANGE.csv` (account
ranges, child of the definition by `GL_CURR_REVALUATION_DEF.Name` + `GL_CURR_REVALUATION_DEF.StructureInstanceCode`).
The export may hold 0 rows; then there is nothing to copy and you build the rows below.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <NAME>` prints no `row:` line,
so `<NAME>` is free (a row with the same name and chart would update the existing definition).

## Build rows (JSON)
`<RUN>/rows.json` (only your new rows):
```json
{"GL_CURR_REVALUATION_DEF.csv": [{
  "Name": "<NAME>", "Description": "<NAME> test revaluation",
  "StructureInstanceCode": "<COA>", "KeyFlexfieldCode": "GL#", "ApplicationShortName": "GL",
  "FromCurrencyOptionCode": "A", "ConversionRateOptionCode": "D", "UserConversionType": "<RATE_TYPE>",
  "DaysToRollForward": "0", "IncomeStmtAccountsRule": "YTD", "FromPrimaryCurrencyFlag": "N",
  "RangeModeFlag": "Y", "AutomaticPostFlag": "N", "SecurityFlag": "N",
  "UnrealizedGainSegments": "<GAIN>", "UnrealizedLossSegments": "<LOSS>"}],
 "ORA_GL_REVALUATION_RANGE.csv": [{
  "GL_CURR_REVALUATION_DEF.Name": "<NAME>", "GL_CURR_REVALUATION_DEF.StructureInstanceCode": "<COA>",
  "Segment1Low": "<SEG1_LOW>", "Segment1High": "<SEG1_HIGH>", "Segment2Low": "<SEG2_LOW>", "Segment2High": "<SEG2_HIGH>",
  "Segment3Low": "<SEG3_LOW>", "Segment3High": "<SEG3_HIGH>", "Segment4Low": "<SEG4_LOW>", "Segment4High": "<SEG4_HIGH>",
  "LowSegments": "<SEG1_LOW>-<SEG2_LOW>-<SEG3_LOW>-<SEG4_LOW>", "HighSegments": "<SEG1_HIGH>-<SEG2_HIGH>-<SEG3_HIGH>-<SEG4_HIGH>",
  "ExpandBalancingFlag": "N", "ExpandNaturalAccountFlag": "N"}]}
```
Add one `SegmentNLow`/`SegmentNHigh` pair per segment of your chart. Keep the range narrow (one account).
Field values (VERIFIED unless marked):
- `FromCurrencyOptionCode` = `A` (all currencies) is accepted; `ALL` is refused with GL_REVAL_FRM_CURR_OPT_COD
  "You must specify a valid value for the from currency option." The single-currency code (with `FromCurrencyCode`) is GUESS `S`.
- `ConversionRateOptionCode` = `D` (daily rates, uses `UserConversionType`) is accepted. Period and one-time codes are GUESS (`P`, `O`/`U`); one-time uses `RevaluationRate`.
- `DaysToRollForward` = `0` is required when the rate type is not User; left blank it is refused with
  GL_REVAL_DAYS_TO_RL_FWD.
- `FromCurrencyOptionCode`, `ConversionRateOptionCode`, `RangeModeFlag` are required (left blank: JBO-27014 for each).
- `RangeModeFlag` = `Y` with segment low/high ranges is accepted. `IncomeStmtAccountsRule` = `YTD` (or `PTD`, max 3 characters).
- `UnrealizedGainSegments` / `UnrealizedLossSegments`: the table needs both accounts (NOT NULL CCIDs). They were sent
  as delimiter-joined values and the load succeeded, but the export writes these two columns back empty, so the read-back
  cannot show them (GUESS that they are stored; check on the Manage Revaluations page).

Build the ZIP:
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <NAME> --stamp-now --out <RUN>/reval.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/reval.zip --match <NAME>` shows two
`row:` lines (definition and range).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/reval.zip --project-root <PROJECT_ROOT> --task-name "Manage Revaluations" --run-dir <RUN>/import`
Expected: status contains `Succeeded` (written with an icon), total 2, loaded 2, failed 0 (business objects "General
Ledger Revaluation Definition" and "General Ledger Revaluation Ranges"). Keep `fsm_process_id`. Never import the same ZIP
twice. A refused row creates nothing (confirm with a new export before the next try, and use a new name).

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_CREATE_REVALUATION_DEFINITION --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <NAME>`
   The last line must be `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS`.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <NAME>` shows the definition
   (`FromCurrencyOptionCode` A, `ConversionRateOptionCode` D, `RangeModeFlag` Y) and the range. The export writes
   `LowSegments`/`HighSegments` as one value per line (up to 30 lines), not with the delimiter. VERIFIED.
No REST resource exists for revaluation definitions; the export is the proof.

## Rules and limits
- New definitions only; never reuse an existing name (same Name + chart = update).
- Never submit the Revalue Balances process for a test definition: it creates journals in a ledger other people use.
- Keep `AutomaticPostFlag` = `N` and a narrow account range.
- No delete through this route.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Chart with four segments (delimiter `-`), rate type `Corporate`, range one cash account, gain and loss one expense account.
- `FSCRT_SS_GF_RE1`: FSM ProcessId 4502926, failed GL_REVAL_DAYS_TO_RL_FWD (DaysToRollForward blank).
- `FSCRT_SS_GF_RE2`: 4502932, failed JBO-27014 FromCurrencyOptionCode, ConversionRateOptionCode, RangeModeFlag required.
- `FSCRT_SS_GF_RE3`: 4507180, failed GL_REVAL_FRM_CURR_OPT_COD (FromCurrencyOptionCode `ALL`).
- `FSCRT_SS_GF_RE4`: 4507194, Succeeded 2/2 (`A`, `D`, `Y`, `YTD`, days 0); compare PASS (`added_prefix_rows=2`, 0 changed).
