---
skill_id: "gosaas.gap-fills.fixed-assets.manage-cash-generating-units"
name: "Manage Cash Generating Units (GoSaaS gap fill)"
description: "Add one NEW, DISABLED cash generating unit (task Manage Cash Generating Units) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 04, 2026-12-02. Written and tested live on one test environment. NOT official FSCR."
task_code: "FA_MANAGE_CASH_GENERATING_UNITS"
task_name: "Manage Cash Generating Units"
offering: "Financials (Fixed Assets)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new disabled cash generating unit. No delete by CSV."
---

# Manage Cash Generating Units (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
A cash generating unit (CGU) groups assets of one asset book for impairment. Each CGU belongs to one book (`BookTypeCode`). This skill adds **one new CGU with `DisabledFlag Y`** (a disabled CGU cannot be picked on assets), so nothing else changes.
The task export holds one file, `FA_CASH_GENERATING_UNIT.csv`, with 4 columns: `BookTypeCode`, `CashGeneratingUnit`, `Description`, `DisabledFlag` (VERIFIED). Read-back: a second export and a compare.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BOOK = the asset book code the CGU belongs to (see Prerequisite 1)
CGU  = the new CGU code: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_CG1
DESC = a short description, e.g. "GAPFILL AB CG1 test"
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- The CSV of this task has no user-name columns (only the 4 columns above, VERIFIED), but still print only the rows you filter for, and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code FA_MANAGE_CASH_GENERATING_UNITS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites
1. BOOK. Use a real asset book code that you may use. **Warning (VERIFIED):** the import does **not** check the book: on an environment with no asset book at all, a CGU with an invented book code (`GAPFILL_AB_NOBOOK`) was accepted and saved. So check BOOK yourself: the book list on the Manage Asset Books page, or the read-only FSCR export of task `FA_MANAGE_ASSET_BOOK` (Step 1 command with that task code into another folder): `FA_BOOK.csv`, `FA_CORPORATE_BOOK.csv` and `FA_ALTERNATE_BOOK.csv` all 0 rows = no book (VERIFIED). On an environment with no asset book (ours), use a PREFIX code that is clearly not a book, e.g. `GAPFILL_AB_NOBOOK`, so the test record can never be mixed up with a real book (VERIFIED accepted).
2. CGU is not in the Step 1 export (the builder refuses it if it is).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_CASH_GENERATING_UNITS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; `FA_CASH_GENERATING_UNIT.csv <n> rows` (+ the metadata XML). n = CGUs that already exist (ours: 0 before our test; earlier test CGUs stay and are counted).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --key FA_CASH_GENERATING_UNIT.csv=CashGeneratingUnit \
  --row "FA_CASH_GENERATING_UNIT.csv|CashGeneratingUnit=<CGU>|BookTypeCode=<BOOK>|Description=<DESC>|DisabledFlag=Y"
```
Expect (VERIFIED): `FA_CASH_GENERATING_UNIT.csv: 1 row(s)` and `ZIP: <path>`. The builder refuses a CGU already in the export (that would be an update) and a CGU without PREFIX.

## Step 3. Import
Approval: the person must approve the environment, the task and the new record name before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code FA_MANAGE_CASH_GENERATING_UNITS --task-name "Manage Cash Generating Units" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log). The log also prints `Total Objects Processed: <n>`.

Success (VERIFIED), word for word: `Business object: Fixed Asset Cash Generating Unit. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export and compare)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_CASH_GENERATING_UNITS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/fixed-assets/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key FA_CASH_GENERATING_UNIT.csv=CashGeneratingUnit --expect FA_CASH_GENERATING_UNIT.csv=<CGU>
python -I -c "import csv,sys; [print(r['CashGeneratingUnit'], r['BookTypeCode'], 'DisabledFlag', r['DisabledFlag']) for r in csv.DictReader(open(sys.argv[1]+'/FA_CASH_GENERATING_UNIT.csv',encoding='utf-8-sig')) if r['CashGeneratingUnit']==sys.argv[2]]" "<RUN>/export_after/unz" <CGU>
```
`RESULT: PASS` (VERIFIED) = `FA_CASH_GENERATING_UNIT.csv: before n, after n+1; added 1, removed 0, changed 0`, `added: <CGU>`; then the line `<CGU> <BOOK> DisabledFlag Y`.

## Rules and limits
1. New PREFIX CGUs only, always `DisabledFlag Y`; never send a CGU that is in the export.
2. Test CGUs stay (no CSV delete).
3. The import does not validate BOOK (VERIFIED): a wrong book code makes a CGU no one can use. Check BOOK before a real (non-test) load.
4. Tested on one environment, release 26D, with no asset book defined.

## Worked example (VERIFIED, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | `FA_CASH_GENERATING_UNIT.csv` 0 rows |
| Package | `GAPFILL_AB_F4_CG1`, BOOK `GAPFILL_AB_NOBOOK` (no book exists), DisabledFlag Y |
| Import | ProcessId 100004744498671: 1 row processed, 0 failed |
| Export after | before 0, after 1, added `GAPFILL_AB_F4_CG1`, removed 0, changed 0; `GAPFILL_AB_F4_CG1 GAPFILL_AB_NOBOOK DisabledFlag Y` |
