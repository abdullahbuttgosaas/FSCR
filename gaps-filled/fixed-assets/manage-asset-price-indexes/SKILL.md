---
skill_id: "gosaas.gap-fills.fixed-assets.manage-asset-price-indexes"
name: "Manage Asset Price Indexes (GoSaaS gap fill)"
description: "Create a NEW Fixed Assets price index on an asset calendar through FSCR's setup-task CSV export and import, then prove it with a second export. Includes how to make an own test fiscal year and asset calendar when none exists. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 02, 2026-12-02. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_FA_MANAGE_ASSET_PRICE_INDEXES"
task_name: "Manage Asset Price Indexes"
offering: "Financials (Fixed Assets)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "FA_MANAGE_CALENDAR (an asset calendar; FSCR skill pillars/erp/financials/fixed-assets/manage-asset-calendars)"
  - "FA_MANAGE_FISCAL_YEAR (the calendar's fiscal year; FSCR skill .../manage-fiscal-years)"
side_effects:
  - "Read-only exports; one CSV import that adds one new price index header. Only when no asset calendar exists: two more imports that add an own test fiscal year and an own test asset calendar (no book uses them). No delete by CSV."
---

# Manage Asset Price Indexes (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
A price index holds index values per period (for example inflation figures) that Fixed Assets uses to revalue or to compute gains. The header (`ORA_FA_PRICE_INDEX.csv`: name, calendar, description) can have value rows (`ORA_FA_PRICE_INDEX_VALUE.csv`). This skill adds **one new price index header** with no values. Nothing uses it until someone links it to a category. Never send a price index name that already exists (same name = update).
The header needs an **asset calendar** (`CalendarType` = a calendar name). Without one, Oracle refuses the row (VERIFIED: `FA_API_SHARED_INVALID_NOTNULL` "You must enter a valid value for the Calendar Name field"). Prerequisite 1 finds a calendar; Prerequisite 2 makes an own one when none exists.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME = the new price index name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_PI1. Our 17-character name was accepted (VERIFIED); limit GUESS 30.
CAL  = an asset calendar name (Prerequisite 1), at most 15 characters (FSCR's calendar rules). Ours: GAPFILL_AB_CA1.
FY   = (only for Prerequisite 2) a new fiscal year name: PREFIX + short name, at most 30 characters, e.g. GAPFILL_AB_FY1.
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_FA_MANAGE_ASSET_PRICE_INDEXES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites
1. Find an asset calendar (read-only export of the calendar task):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_CALENDAR --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/cal_before" > "<RUN>/cal_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/cal_before"
python -I -c "import csv,sys; print('calendars', [(r['CalendarType'], r['FiscalYearName'], r['NumberPerFiscalYear']) for r in csv.DictReader(open(sys.argv[1]+'/FA_CALENDAR.csv',encoding='utf-8-sig'))])" "<RUN>/cal_before/unz"
```
If a calendar is listed, prefer one whose name starts with your PREFIX (an own test calendar) and use it as CAL; skip Prerequisite 2. A real company calendar may be used read-only too (the price index only points at it; GUESS: nothing changes on the calendar). If the list is empty (VERIFIED on our environment before our test: `calendars []`), do Prerequisite 2.

2. Only when no calendar exists: make an own fiscal year, then an own calendar (two imports, one after the other).
   a. Read-only export of the fiscal years (same export command as above with `--task-code FA_MANAGE_FISCAL_YEAR` and `--output-dir "<RUN>/fy_before"`, then the same unzip line). FY must not be in `ORA_FA_FISCAL_YEAR_TYPE.csv`.
   b. Build and import the fiscal year (calendar years 2025 and 2026; dates `YYYY/MM/DD`, VERIFIED):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/fy_before/unz" --out "<RUN>/fy_payload/new.zip" --prefix <PREFIX> \
  --key ORA_FA_FISCAL_YEAR_TYPE.csv=FiscalYearName \
  --row "ORA_FA_FISCAL_YEAR_TYPE.csv|FiscalYearName=<FY>|TransFiscalYearName=<FY>|Description=<FY> test fiscal year" \
  --row "ORA_FA_FISCAL_YEAR_TYPE_TRANSLATION.csv|ORA_FA_FISCAL_YEAR_TYPE.FiscalYearName=<FY>|Description=<FY> test fiscal year|FiscalYearName=<FY>|Language=US|SourceLang=US" \
  --row "FA_FISCAL_YEAR.csv|ORA_FA_FISCAL_YEAR_TYPE.FiscalYearName=<FY>|FiscalYearName=<FY>|FiscalYear=2025|StartDate=2025/01/01|EndDate=2025/12/31" \
  --row "FA_FISCAL_YEAR.csv|ORA_FA_FISCAL_YEAR_TYPE.FiscalYearName=<FY>|FiscalYearName=<FY>|FiscalYear=2026|StartDate=2026/01/01|EndDate=2026/12/31"
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code FA_MANAGE_FISCAL_YEAR --task-name "Manage Fiscal Years" \
  --zip-file "<RUN>/fy_payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/fy_import" > "<RUN>/fy_import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/fy_import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/fy_import"
```
   Expect (VERIFIED): `Fixed Asset Fiscal Year` and `Fixed Asset Fiscal Year Name` both `Completed successfully`, `Total Objects Failed: 0`, `IMPORT: PASS`. One US translation row was enough on our environment (GUESS: an environment with more installed languages needs one row per language; see FSCR's manage-fiscal-years skill).
   c. Build and import the calendar: 12 monthly periods per year for 2025 and 2026 (24 rows), period names `Mon-YYYY` (at most 15 characters), period suffix `FISCAL` (FSCR's default). The period rows are generated by a small inline script:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "
import calendar,sys
cal=sys.argv[1]; m='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
for y in (2025,2026):
  for i in range(12):
    print(f'ORA_FA_CALENDAR_PERIOD.csv|FA_CALENDAR.CalendarType={cal}|CalendarType={cal}|PeriodName={m[i]}-{y}|StartDate={y}/{i+1:02d}/01|EndDate={y}/{i+1:02d}/{calendar.monthrange(y,i+1)[1]:02d}|PeriodNum={i+1}')
" <CAL> > "<RUN>/cal_rows.txt"
ARGS=(); while IFS= read -r l; do ARGS+=(--row "$l"); done < "<RUN>/cal_rows.txt"
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/cal_before/unz" --out "<RUN>/cal_payload/new.zip" --prefix <PREFIX> \
  --key FA_CALENDAR.csv=CalendarType \
  --row "FA_CALENDAR.csv|CalendarType=<CAL>|Description=<CAL> test asset calendar|FiscalYearName=<FY>|NumberPerFiscalYear=12|PeriodSuffixType=FISCAL" "${ARGS[@]}"
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code FA_MANAGE_CALENDAR --task-name "Manage Asset Calendars" \
  --zip-file "<RUN>/cal_payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/cal_import" > "<RUN>/cal_import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/cal_import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/cal_import"
```
   Expect (VERIFIED): builder `FA_CALENDAR.csv: 1 row(s)`, `ORA_FA_CALENDAR_PERIOD.csv: 24 row(s)`; import `Fixed Asset Calendar` and `Fixed Asset Calendar Period` both `Completed successfully`, `IMPORT: PASS`. Keep both ProcessIds. All of the commands in c. must run in ONE Bash call (the ARGS list does not survive between calls).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FA_MANAGE_ASSET_PRICE_INDEXES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; `ORA_FA_PRICE_INDEX.csv` and `ORA_FA_PRICE_INDEX_VALUE.csv` (+ the metadata XML). Rows = the price indexes that already exist (ours: 0 before the test; earlier test indexes stay and are counted). NAME must not be in `ORA_FA_PRICE_INDEX.csv` (the builder checks).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --key ORA_FA_PRICE_INDEX.csv=PriceIndexName \
  --row "ORA_FA_PRICE_INDEX.csv|PriceIndexName=<NAME>|CalendarType=<CAL>|Description=<NAME> test price index"
```
Expect (VERIFIED): `ORA_FA_PRICE_INDEX.csv: 1 row(s)`, `ORA_FA_PRICE_INDEX_VALUE.csv: 0 row(s)`, a ZIP line. The builder STOPs when NAME does not start with PREFIX or is already in the export.

## Step 3. Import
Approval: the person must approve the environment, the task and the new record name before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_FA_MANAGE_ASSET_PRICE_INDEXES --task-name "Manage Asset Price Indexes" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log). The log also prints `Total Objects Processed: <n>`.

Success (VERIFIED): `Business object: Fixed Asset Price Index. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Fixed Asset Price Index Value. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export, compare)
There is no REST resource for price indexes (VERIFIED: `priceIndexes`, `assetPriceIndexes`, `fixedAssetPriceIndexesLOV` give HTTP 404). The proof is a second export compared with the first.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FA_MANAGE_ASSET_PRICE_INDEXES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/fixed-assets/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_FA_PRICE_INDEX.csv=PriceIndexName --expect ORA_FA_PRICE_INDEX.csv=<NAME>
```
`RESULT: PASS` (VERIFIED) = `ORA_FA_PRICE_INDEX.csv` added 1 (NAME), `ORA_FA_PRICE_INDEX_VALUE.csv` added 0, removed 0, changed 0.

## Rules and limits
1. New price indexes only, with your PREFIX. Never send an existing name.
2. Test indexes, fiscal years and calendars stay (no delete by CSV); no book uses them.
3. Index values (`ORA_FA_PRICE_INDEX_VALUE.csv`) are not covered (GUESS: each value row needs a period of CAL).
4. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Try 1 (no calendar given) | ProcessId 100004743540122: refused, FA_API_SHARED_INVALID_NOTNULL (Calendar Name); nothing created |
| Prerequisite 1 | calendars [] |
| Prerequisite 2 | fiscal year `GAPFILL_AB_F2_FY1` (2025, 2026): ProcessId 100004743540423, PASS; calendar `GAPFILL_AB_CA1` (24 monthly periods): ProcessId 100004744497410, PASS |
| Try 2 | `GAPFILL_AB_F2_PI1` on calendar GAPFILL_AB_CA1: ProcessId 100004744499412, 2 objects succeeded, 0 failed |
| Compare | price indexes 0 -> 1; RESULT: PASS |
