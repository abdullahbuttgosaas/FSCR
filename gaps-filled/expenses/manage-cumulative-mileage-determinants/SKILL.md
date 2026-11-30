---
skill_id: "gosaas.gap-fills.expenses.manage-cumulative-mileage-determinants"
name: "Manage Cumulative Mileage Determinants (GoSaaS gap fill)"
description: "Add ONE cumulative mileage determinant (period, start date, vehicle and fuel flags) for ONE OWN test business unit (task Manage Cumulative Mileage Determinants) through FSCR's setup-task CSV export and import, then prove it with a second export. Rows written in full (the export is empty on a new environment). Own test business units only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 06, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_EXM_MANAGE_CUMULATIVE_MILEAGE_DETERMINANTS"
task_name: "Manage Cumulative Mileage Determinants"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds one cumulative mileage determinant for an own test business unit nobody uses. There is no delete by CSV: plan as if it stays."
---

# Manage Cumulative Mileage Determinants (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has no skill for this task. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A cumulative mileage determinant tells Expenses, per business unit, over which period mileage adds up for rate thresholds (`CumulMileagePeriodCode` from lookup `ORA_EXM_CUMUL_PERIOD`: `CURRENT`, `LAST_YEAR`, `LAST_TWO`, `LAST_THREE`, `LAST_TWELVE`), from which date, and whether vehicle category, vehicle type and fuel type count. Rows of `ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT.csv` (`BuName`, `LeName`, `CumulMileagePeriodCode`, `StartDate`, `EndDate`, `EnabledFuelTypeFlag`, `EnabledVehCategoryFlag`, `EnabledVehTypeFlag`, `PeriodStartDay`, `PeriodStartMonth`). The package also carries the mileage policy files. VERIFIED from the export and REST; meanings GUESS from the names.
On a new environment the file is empty: the row is written in full. Use an **own test business unit** with no determinant yet; a row for a real unit changes how its people's mileage is paid.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it FIRST: mkdir -p "<RUN>"   then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"
       The check must print the OK line. (Run it only after mkdir: on a folder that does not exist it prints OK too and proves nothing.)
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BU = the name of your OWN test business unit (starts with PREFIX), e.g. GAPFILL_AB_X1BU
PERIOD = a code of lookup ORA_EXM_CUMUL_PERIOD, e.g. CURRENT (Step 1 reads the codes live)
START = the start date, YYYY/MM/DD (today), e.g. 2026/11/30
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<BU>`, `<PERIOD>`, `<START>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object AND only the LAST row-total line; for this task that last line is a `0 rows` line, so the reader prints `IMPORT: FAIL` with exit code 1 even on success: see Step 3). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_EXM_MANAGE_CUMULATIVE_MILEAGE_DETERMINANTS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. An own test business unit BU (GoSaaS Common Features skill `test-business-unit`). Check it (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" /hcmRestApi/resources/11.13.18.05/organizations --query "q=Name='<BU>'" --query onlyData=true --no-open-browser --output "<RUN>/bu.json" > "<RUN>/bu.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print([(i.get('Name'),i.get('Status'),i.get('ClassificationCode')) for i in d['items']] or 'NOT FOUND')" "<RUN>/bu.json"
```
   Expect (VERIFIED) `rc=0` and `[('<BU>', 'A', 'FUN_BUSINESS_UNIT')]`. `NOT FOUND` = make it first; do not go on. Run `rest_call.py` **without** `-I` (FSCR sign-in needs packages from the user site on Windows). To look at an error safely: `sed -E 's#https?://[^ "]+#<URL>#g' "<RUN>/bu.out" | tail -3`.
2. BU must have no determinant yet: Step 1 checks it.

## Step 1. Read-only export, BU check and period codes
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_EXM_MANAGE_CUMULATIVE_MILEAGE_DETERMINANTS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "
import csv,glob,os,sys
for f in sorted(glob.glob(sys.argv[1]+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
" "<RUN>/export_before/unz"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/export_before/unz/ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT.csv" BuName=<BU> --must-be-zero
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/ORA_EXM_CUMUL_PERIOD/child/lookupCodes --query limit=50 --query onlyData=true --no-open-browser --output "<RUN>/period.json" > "<RUN>/period.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; print([(i['LookupCode'],i.get('EnabledFlag')) for i in json.load(open(sys.argv[1]))['items']])" "<RUN>/period.json"
```
Expect (VERIFIED): `ZIP written`; the metadata XML and 4 CSV files: `ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT`, `ORA_EXM_MILEAGE_LINE`, `ORA_EXM_MILEAGE_POLICY`, `ORA_EXM_MILEAGE_POLICY_DETERMINANT` (on a new environment 0 / 0 / 1 / 0 rows in that order; earlier tests leave rows, so expect higher counts, e.g. 1 / 0 / 1 / 1 or more: any count is fine); `0 row(s) for BuName=<BU>`; `rc=0` and the period codes with `Y`. PERIOD must be one of them.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT.csv=BuName \
  --row "ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT.csv|BuName=<BU>|CumulMileagePeriodCode=<PERIOD>|StartDate=<START>|EnabledFuelTypeFlag=N|EnabledVehCategoryFlag=N|EnabledVehTypeFlag=N|PeriodStartDay=1|PeriodStartMonth=1"
```
- Expect: `ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT.csv: 1 row(s)`, the other three files `0 row(s)`, then `ZIP: <path>`. `STOP` = BU already has a determinant or does not start with PREFIX: do not import.
- `LeName` stays empty. VERIFIED: in our own test we also sent an own legal entity name (one tied to BU); the row was created but the export shows `LeName` empty, so the determinant is kept per business unit. Leave the audit columns empty (VERIFIED accepted). The row also shows up in `ORA_EXM_MILEAGE_POLICY_DETERMINANT.csv` after the import (VERIFIED: the two files show the same data); send it in the CUMULATIVE file only.

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_EXM_MANAGE_CUMULATIVE_MILEAGE_DETERMINANTS --task-name "Manage Cumulative Mileage Determinants" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. What we saw (VERIFIED): `Business object: Cumulative Mileage Determinant. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, then `A total of 0 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0` — and then **`IMPORT: FAIL`** (the reader also ends with exit code 1). That FAIL and exit code are expected here: `read_import_log.py` judges only the LAST row total, the `0 rows` line; do not stop on them. With 1 succeeded and 0 failed objects, go on: Step 4 is the proof. A real failure shows `Completed with errors`, `Total Objects Failed: 1` or a `Message Code` line.

## Step 4. Read back (second export and compare)
Run this step also when the import failed. No REST resource for mileage determinants was found (the mileage policy REST resources are read only: GUESS from Oracle's Expenses REST list), so the export is the read-back.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_EXM_MANAGE_CUMULATIVE_MILEAGE_DETERMINANTS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT.csv=BuName --key ORA_EXM_MILEAGE_POLICY_DETERMINANT.csv=BuName \
  --key ORA_EXM_MILEAGE_POLICY.csv=PolicyName --key ORA_EXM_MILEAGE_LINE.csv=ORA_EXM_MILEAGE_POLICY.PolicyName+StartDate \
  --expect ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT.csv=<BU>
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN>/export_after/unz/ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT.csv" BuName=<BU> CumulMileagePeriodCode=<PERIOD> StartDate=<START>
```
`RESULT: PASS` (VERIFIED) = the determinant file added 1 (`<BU>`), the policy determinant file also added 1 (`<BU>`, same data), the two policy files added 0, removed 0 and changed 0 everywhere; then `1 row(s) for BuName=<BU> + CumulMileagePeriodCode=<PERIOD> + StartDate=<START>`.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Cumulative Mileage Determinants**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. Own test business units only, one determinant per unit (a row for an existing unit would update it).
2. The mileage policy files are in the same package: never send a policy row from this skill.
3. Test rows stay (no delete by CSV); record them.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse this unit.
| Step | Result |
|---|---|
| Business unit | own test unit `GAPFILL_AB_B15_BU3`; export empty before |
| Import | ProcessId 100004743497403: `CURRENT`, from 2026/11/30, flags N, period start 1/1 (an own legal entity name was also sent; stored empty) |
| Read back | determinant file 0 -> 1 and policy determinant file 0 -> 1 (`GAPFILL_AB_B15_BU3`), policies unchanged |
