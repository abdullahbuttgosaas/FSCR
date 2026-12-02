---
skill_id: "gosaas.gap-fills.fixed-assets.manage-depreciation-methods"
name: "Manage Depreciation Methods (GoSaaS gap fill)"
description: "Create a NEW calculated straight-line Fixed Assets depreciation method through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 01, 2026-12-02. Written and tested live on one test environment. NOT official FSCR."
task_code: "FA_MANAGE_DEPRECIATION_METHOD"
task_name: "Manage Depreciation Methods"
offering: "Financials (Fixed Assets)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new depreciation method (set COMMON). A method acts only when someone picks it for an asset or category. No delete by CSV."
---

# Manage Depreciation Methods (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
A depreciation method says how an asset's cost is spread over its life. The task package has 7 files: the method header (`FA_DEPRECIATION_METHOD.csv`) and files for flat-rate, table and formula methods and their rates. This skill adds **one new calculated straight-line method** (rate source `CALCULATED`, basis `COST`, one life), which needs only the header file. Flat, table and formula methods (the other files) are not covered here (GUESS: they need their rate files too).
Seeded Oracle methods do not show in the export (VERIFIED: 0 rows before our test). Never send a method code + life that already exists (that would update it).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
CODE  = the new method code: PREFIX + short name, AT MOST 12 CHARACTERS (GUESS from the Oracle table column size; we used 12 and it was accepted, VERIFIED). With PREFIX GAPFILL_AB_ (11 characters) that leaves 1 character, e.g. GAPFILL_AB_1. Pick a code not in the export.
LIFE  = life in months, e.g. 60 (VERIFIED). Code + life together identify a method.
NAME  = the method name (long text, may hold the full test name), e.g. "GAPFILL_AB_DM1 test method" (VERIFIED, 29 characters).
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code FA_MANAGE_DEPRECIATION_METHOD --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites
None. A calculated straight-line method needs no book, calendar or category (VERIFIED).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_DEPRECIATION_METHOD --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; 7 CSV files `FA_DEPRECIATION_METHOD.csv`, `ORA_FA_DEPRECIATION_RATE_SERVICE.csv`, `ORA_FA_DEP_FLAT_FORMULA_RATE.csv`, `ORA_FA_FLAT_DEPRECIATION_METHOD.csv`, `ORA_FA_TABLE_DEPRECIATION_RATE.csv`, `ORA_FIXED_ASSET_FLAT_DEPRECIATION_METHOD_RATE.csv`, `ORA_FIXED_ASSET_FORMULA_DEPRECIATION_METHOD_RATE.csv` (+ the metadata XML). Rows: only user-made methods (ours: 0 before the test). CODE must not be in `FA_DEPRECIATION_METHOD.csv` (the builder checks).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --key FA_DEPRECIATION_METHOD.csv=MethodCode \
  --row "FA_DEPRECIATION_METHOD.csv|MethodCode=<CODE>|LifeInMonths=<LIFE>|SetCode=COMMON|Name=<NAME>|RateSourceRule=CALCULATED|DeprnBasisRule=COST|StlMethodFlag=YES|DepreciateLastyearFlag=YES|ExcludeSalvageValueFlag=NO|UseLifeInPeriodsFlag=N|DisabledFlag=N|GuaranteeRateMethodFlag=NO"
```
Expect (VERIFIED): `FA_DEPRECIATION_METHOD.csv: 1 row(s)`, the 6 other files `0 row(s)`, a ZIP line.
Flag values (VERIFIED): `StlMethodFlag`, `DepreciateLastyearFlag`, `ExcludeSalvageValueFlag`, `GuaranteeRateMethodFlag` take the words `YES`/`NO`; `UseLifeInPeriodsFlag` and `DisabledFlag` take ONE letter `Y`/`N` (`NO` there gives `JBO-27040: Value NO for field UseLifeInPeriodsFlag exceeds the maximum length allowed` and the row is refused).

## Step 3. Import
Approval: the person must approve the environment, the task and the new record name before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code FA_MANAGE_DEPRECIATION_METHOD --task-name "Manage Depreciation Methods"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log).

Success (VERIFIED): `Business object: Fixed Asset Depreciation Method. Status: In progress` with `A total of 1 rows were processed. 0 rows of them failed`, then all 7 business objects `Completed successfully`, `Total Objects Succeeded: 7`, `Total Objects Failed: 0`.
**Known false alarm (VERIFIED):** `read_import_log.py` then prints `IMPORT: FAIL` because the last total line is `A total of 0 rows were processed` (the 6 empty files). When every object says `Completed successfully` and `Total Objects Failed: 0`, the import worked: Step 4 is the proof.

## Step 4. Read back (second export, compare)
There is no REST resource for depreciation methods (GUESS; none found). The proof is a second export compared with the first.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_DEPRECIATION_METHOD --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/fixed-assets/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key FA_DEPRECIATION_METHOD.csv=MethodCode --expect FA_DEPRECIATION_METHOD.csv=<CODE>
```
`RESULT: PASS` (VERIFIED) = `FA_DEPRECIATION_METHOD.csv` added 1 (CODE), all other files added 0, removed 0, changed 0. The exported row shows your values (CALCULATED, COST, YES/N flags as sent).

## Rules and limits
1. New methods only, with your PREFIX. Never send an existing code + life.
2. Code at most 12 characters (GUESS), so the PREFIX leaves very few characters: count them before you build.
3. Test methods stay (no delete by CSV); nobody uses them unless they are picked for an asset or category.
4. Tested on one environment, release 26D, calculated straight-line only.

## Worked example (VERIFIED, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 0 user-made methods |
| Try 1 | ProcessId 100004744499070: refused, JBO-27040 (`NO` in the one-letter flags); nothing created |
| Try 2 | code `GAPFILL_AB_1`, life 60, name "GAPFILL_AB_F1_DM1 test method": ProcessId 100004744500045, 7 objects succeeded, 0 failed |
| Compare | methods 0 -> 1; RESULT: PASS |
