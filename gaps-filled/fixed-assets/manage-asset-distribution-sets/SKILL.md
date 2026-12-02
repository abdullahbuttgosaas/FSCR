---
skill_id: "gosaas.gap-fills.fixed-assets.manage-asset-distribution-sets"
name: "Manage Asset Distribution Sets (GoSaaS gap fill)"
description: "Add one NEW asset distribution set (task Manage Asset Distribution Sets) through FSCR's setup-task CSV export and import, then prove it with a second export. Written, NOT tested live: needs an asset book; none exists, and a book needs System Controls (uses up a permanent slot). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 04, 2026-12-02. Written on one test environment; the live test was not run (unsafe to test). NOT official FSCR."
task_code: "FA_MANAGE_DISTRIBUTION_SET"
task_name: "Manage Asset Distribution Sets"
offering: "Financials (Fixed Assets)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
status: "written (unsafe to test)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new record. No delete by CSV."
---

# Manage Asset Distribution Sets (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> **Status: written, NOT tested live (unsafe to test).** It needs an existing asset book (Oracle checks it). No asset book exists on our environment, and an asset book needs Fixed Assets System Controls, a ledger and calendars first. System Controls is one row for the enterprise and cannot be deleted, so making it **uses up a permanent slot**.
> Labels: **VERIFIED** = seen live (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
A distribution set is a ready-made split of a new asset across locations, expense accounts and employees in one asset book. The task export holds `FA_DISTRIBUTION_SET.csv` (Name, BookTypeCode, BeginDpis, EndDpis, Description) and `ORA_FA_DISTRIBUTION_SET_DEFAULT.csv` (lines: Location, DeprnCcidSegments, UnitPercentage, PersonNumber, dates) (VERIFIED). This skill adds **one new set with one 100% line**.

## Why it was not tested (VERIFIED proof)
- REST `fixedAssetBooksLOV`: count 0 (VERIFIED). Manage System Controls export: 0 rows (VERIFIED).
- Our proof try with a book code that does not exist was refused (VERIFIED, ProcessId 100004743540970): `FA_SHARED_BOOK_NOT_EXIST` "The book doesn't exist". Nothing was created.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BOOK  = an existing asset book code (Oracle checks it, VERIFIED)
DS    = the new set name: PREFIX + short name, e.g. GAPFILL_AB_DS1
LOC   = an existing asset location combination (GUESS: segments joined with the structure delimiter)
ACCT  = an expense account combination of the book's ledger (GUESS: segments joined with the delimiter)
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code FA_MANAGE_DISTRIBUTION_SET --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites (all must exist before Step 1; this skill does not make them)
1. BOOK exists (REST fixedAssetBooksLOV lists it; ours: 0 books, VERIFIED).
2. LOC and ACCT exist (GUESS).
3. DS is not in the Step 1 export.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_DISTRIBUTION_SET --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; `FA_DISTRIBUTION_SET.csv`, `ORA_FA_DISTRIBUTION_SET_DEFAULT.csv` (+ the metadata XML). Row counts = sets that already exist (ours: 0).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --key FA_DISTRIBUTION_SET.csv=Name \
  --row "FA_DISTRIBUTION_SET.csv|Name=<DS>|BookTypeCode=<BOOK>|Description=<DS> test" \
  --row "ORA_FA_DISTRIBUTION_SET_DEFAULT.csv|FA_DISTRIBUTION_SET.Name=<DS>|Location=<LOC>|DeprnCcidSegments=<ACCT>|UnitPercentage=100"
```
The line columns are a GUESS from the export header; our proof try sent the header row only. The builder refuses a key that is already in the export (that would be an update) and a key without PREFIX (VERIFIED in other tasks).

## Step 3. Import
Approval: the person must approve the environment, the task and the new record name before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code FA_MANAGE_DISTRIBUTION_SET --task-name "Manage Asset Distribution Sets" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log). The log also prints `Total Objects Processed: <n>`.

Success (GUESS, from other Fixed Assets tasks): every `Business object: ... Status: Completed successfully`, `Total Objects Failed: 0`, `IMPORT: PASS`.
Known refusal (VERIFIED): `FA_SHARED_BOOK_NOT_EXIST` "The book doesn't exist". Nothing is created on a refusal.

## Step 4. Read back (second export and compare)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_DISTRIBUTION_SET --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/fixed-assets/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key FA_DISTRIBUTION_SET.csv=Name --expect FA_DISTRIBUTION_SET.csv=<DS>
```
`RESULT: PASS` (GUESS) = the new record added 1 in each file you gave a row for, removed 0 and changed 0 everywhere.

## Rules and limits
1. New PREFIX records only; never send a key that is already in the export.
2. Test records stay (no CSV delete).
3. One test set per book; lines must add up to 100% (GUESS).
4. Not tested live: treat every column rule marked GUESS as unproven until a test environment has the prerequisites.

## Worked example (VERIFIED proof tries, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Proof try | `GAPFILL_AB_F4_DS1` on book `GAPFILL_AB_NOBOOK` (does not exist): ProcessId 100004743540970, `FA_SHARED_BOOK_NOT_EXIST`, nothing created |
