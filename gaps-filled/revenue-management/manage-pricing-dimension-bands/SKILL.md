---
skill_id: "gosaas.gap-fills.revenue-management.manage-pricing-dimension-bands"
name: "Manage Pricing Dimension Bands for Revenue Management (GoSaaS gap fill)"
description: "Create ONE new pricing dimension band set (header) with one band through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 02, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_BANDS"
task_name: "Manage Pricing Dimension Bands for Revenue Management"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. A band set may stay for good. No delete by CSV."
---

# Manage Pricing Dimension Bands for Revenue Management (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
Pricing dimension band sets group value bands (for example quantity bands low / high) used to look up standalone selling prices. A band set has a header (name, segment type, value set) and bands (value, low value, start date). This skill creates one NEW quantity band set on your own value set with one band.
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
NAME   = the new band set name: PREFIX + short upper-case suffix; at most 30 characters (GUESS; 18 characters were VERIFIED)
VS     = YOUR OWN independent value set that contains the band value (Prerequisite 1)
BAND   = the band's value, one value of VS (VERIFIED: `Low`)
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_BANDS --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
1. Your own independent value set with the value BAND: run the skill `manage-pricing-dimension-value-sets` (same folder) with a NEW name (it creates the value `Low`), or use one you made. Check it:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/revenue-management/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode='<VS>'" --query onlyData=true --no-open-browser --output "<RUN>/vs.json" > "<RUN>/vs.log" 2>&1
python -I -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8')); print(d['count'])" "<RUN>/vs.json"
```
It must print `1`.

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_BANDS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` and 3 CSVs: `ORA_VRM_PRICING_DIM_BAND_HDR.csv` (band sets, 4 rows in our test), `ORA_VRM_PRICING_DIM_BAND_HDR_TRANSLATION.csv` (same count) and `ORA_VRM_PRICING_DIMENSION_BAND.csv` (bands, 46 rows). Oracle's seeded sets (zone, volume, value) are in it. Check NAME is free:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; rows=list(csv.DictReader(open(sys.argv[1]+'/ORA_VRM_PRICING_DIM_BAND_HDR.csv',encoding='utf-8-sig'))); print(len(rows),'band sets; NAME taken:', any(r['Name']==sys.argv[2] for r in rows)); print([(r['Name'],r['SegmentType']) for r in rows])" "<RUN>/export_before/unz" <NAME>
```

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_VRM_PRICING_DIM_BAND_HDR.csv=Name \
  --row "ORA_VRM_PRICING_DIM_BAND_HDR.csv|Name=<NAME>|Description=<NAME> test band set|SegmentType=VRM_QUANTITY_BAND|SegmentValueSet=<VS>" \
  --row "ORA_VRM_PRICING_DIM_BAND_HDR_TRANSLATION.csv|ORA_VRM_PRICING_DIM_BAND_HDR.Name=<NAME>|Description=<NAME> test band set|Language=US|Name=<NAME>|SourceLang=US" \
  --row "ORA_VRM_PRICING_DIMENSION_BAND.csv|ORA_VRM_PRICING_DIM_BAND_HDR.Name=<NAME>|SegmentValue=<BAND>|BandLowValue=0|SegmentValueDesc=<BAND>|StartDate=2011/01/01|Value=<BAND>|ValueSetCode=<VS>"
```
Expect (VERIFIED): `...BAND_HDR.csv: 1 row(s)`, `...BAND_HDR_TRANSLATION.csv: 1 row(s)`, `ORA_VRM_PRICING_DIMENSION_BAND.csv: 1 row(s)`, `ZIP: ...`. Segment type `VRM_QUANTITY_BAND` is VERIFIED (the seeded sets also use `VRM_AMOUNT_BAND`, whose bands carry a `CurrencyCode`, and `VRM_SET_BAND`, which uses a lookup source: both GUESS here). The band header and the band go in the same ZIP.

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_BANDS --task-name "Manage Pricing Dimension Bands for Revenue Management"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Revenue Management Pricing Dimension Band. Status: Completed successfully` (1 row), `Business object: Revenue Management Pricing Dimension Band Header. Status: Completed successfully`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_BANDS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_VRM_PRICING_DIM_BAND_HDR.csv=Name --key ORA_VRM_PRICING_DIMENSION_BAND.csv=ORA_VRM_PRICING_DIM_BAND_HDR.Name+SegmentValue \
  --expect ORA_VRM_PRICING_DIM_BAND_HDR.csv=<NAME>
```
`RESULT: PASS` = nothing removed or changed, and your key is among the added rows (VERIFIED). Rows of other people's test records (same prefix) may also show as added if they were made after your before-export. If the compare says there is no export in a folder, that means "export again", not "the import failed". Expect the header and translation counts +1 and the band count +1 (VERIFIED). No REST resource was tried (GUESS: none).

## Rules and limits
1. New band sets only; never send an existing name, and never add a band to a seeded or someone else's set.
2. Tested: quantity band set, one band, low value 0, start date 2011/01/01. Amount and zone band sets are GUESS.
3. Test records stay (no delete by CSV).
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
| Step | Result |
|---|---|
| Prerequisite | value set `GAPFILL_AB_RV2_VS1` with value `Low` (count 1) |
| Export before | 4 band sets, 46 bands |
| New band set | `GAPFILL_AB_RV2_BD1` (VRM_QUANTITY_BAND) with band `Low` |
| Import | ProcessId 100004744537005: Band 1 row, Band Header, 0 failed |
| Export after + compare | band sets 4 -> 5, translation 4 -> 5, bands 46 -> 47, existing changed 0: `RESULT: PASS` |
