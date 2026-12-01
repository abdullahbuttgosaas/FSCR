# Manage Historical Rates (GL_MANAGE_HISTORICAL_RATES) - FSM CSV

## What it is and when to use
Historical rates are fixed rates for translating balance sheet equity accounts per ledger, account and period. The FSM
setup task CSV package of "Manage Historical Rates" does NOT carry historical rates. It carries the conversion rate
TYPES (`GL_DAILY_CONVERSION_TYPE.csv`) and their cross-rate rules (`ORA_GL_CONVERSION_RATE_RULE.csv`). VERIFIED (export
of the task has only these two files). Use this skill to create a NEW conversion rate type with one rule row through the
FSM CSV import. It never updates an existing type. VERIFIED (loaded and read back live).

Historical rates themselves attach to an existing ledger: they are not in this package and this skill does not load them.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Historical Rates" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<TYPE>` | new rate type name, max 30 characters (column `UserConversionType`) | `MYCO_RT1` |
| `<SOURCE_TYPE>` | an existing, working test rate type to copy (has `EnableCrossRateFlag` = `Y` and a rule row) | |
| `<CUR>` | currency of the rule row | `EUR` |
| `<REST>` | `core/fusion-api/rest-api-client/scripts/fusion_rest_client.py` | |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/`, `<RUN>/after/`). The ZIP's
name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. `<TYPE>` is free: `python3 <REST> /fscmRestApi/resources/11.13.18.05/currencyConversionTypesLOV --query "q=UserConversionType='<TYPE>'" --token-cache auto --no-open-browser`
   returns `"count": 0`. VERIFIED. Output holds links with the server address: show only `UserConversionType`, `Description`, `count`.
2. `<SOURCE_TYPE>` and its rule row are in the before export (round trip). VERIFIED.
3. If the copied type has a `PivotCurrencyCode`, that currency must be enabled (it is, when copied from a working type). VERIFIED for `USD`.
4. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_HISTORICAL_RATES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED): `GL_DAILY_CONVERSION_TYPE.csv` (one row per rate type, seeded ones include Corporate, Spot, User, Fixed)
and `ORA_GL_CONVERSION_RATE_RULE.csv` (key: `GL_DAILY_CONVERSION_TYPE.UserConversionType`, `FromCurrency`, `ToCurrency`;
plus `EnabledFlag`). Show rows only with `inspect_export.py` (hides CreatedBy/LastUpdatedBy).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <TYPE>` prints no `row:` line.

## Build rows (JSON)
Copy the type row and ONE of its rule rows, empty the who-columns, change only the names:
```python
import zipfile, glob, csv, io, json
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
rd = lambda n: list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))
who = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
t = [r for r in rd("GL_DAILY_CONVERSION_TYPE.csv") if r["UserConversionType"] == "<SOURCE_TYPE>"][0]
ru = [r for r in rd("ORA_GL_CONVERSION_RATE_RULE.csv")
      if r["GL_DAILY_CONVERSION_TYPE.UserConversionType"] == "<SOURCE_TYPE>" and r["FromCurrency"] == "<CUR>"][0]
for d in (t, ru):
    for k in who: d[k] = ""
t.update(UserConversionType="<TYPE>", Description="<TYPE> test rate type")
ru["GL_DAILY_CONVERSION_TYPE.UserConversionType"] = "<TYPE>"
json.dump({"GL_DAILY_CONVERSION_TYPE.csv": [t], "ORA_GL_CONVERSION_RATE_RULE.csv": [ru]}, open("<RUN>/rows.json", "w"), indent=1)
```
Values in the working row (VERIFIED): `SecurityFlag` = `N`, `PivotCurrencyCode` = `USD`, `EnforceInverseRateFlag` = `Y`,
`UserOverrideCrossRateFlag` = `N`, `EnableCrossRateFlag` = `Y`; rule `FromCurrency` = `ToCurrency` = `<CUR>`, `EnabledFlag` = `N`.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <TYPE> --stamp-now --max-len 30 --out <RUN>/rt.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/rt.zip --match <TYPE>` shows one `row:` per file.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/rt.zip --project-root <PROJECT_ROOT> --task-name "Manage Historical Rates" --run-dir <RUN>/import`
Expected (VERIFIED): status contains `Succeeded` (written with an icon), about 1.5 minutes. The counters can read
`total 2, loaded 1, failed 1` although both rows load (the log shows `Total Objects Failed: 0`): trust the read-back, not
these counters. Keep `fsm_process_id`. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_HISTORICAL_RATES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <TYPE>`
   The last line must be `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS`. VERIFIED.
3. `python3 <REST> /fscmRestApi/resources/11.13.18.05/currencyConversionTypesLOV --query "q=UserConversionType='<TYPE>'" --token-cache auto --no-open-browser`
   returns `"count": 1` with your `UserConversionType` and `Description`. VERIFIED.

## Rules and limits
- New types only; a row with an existing `UserConversionType` updates that type (merge by key). Never put an existing row in the ZIP.
- `UserConversionType` max 30 characters (GUESS from the table column; 15 verified).
- A new rate type that no ledger, journal or process uses changes nothing for others.
- Do not load historical rates through any route on a shared environment: they attach to an existing ledger.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied a working test cross-rate type (pivot USD) with its EUR rule row; new type `FSCRT_SS_GF_RT1` ->
FSM ProcessId 4503501, Succeeded; compare PASS (`added_prefix_rows=2`, 0 changed); REST count 1.
