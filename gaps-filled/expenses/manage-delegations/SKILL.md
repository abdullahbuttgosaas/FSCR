---
skill_id: "gosaas.gap-fills.expenses.manage-delegations"
name: "Manage Delegations (GoSaaS gap fill)"
description: "Create ONE expense entry delegation between two OWN test workers (task Manage Delegations) through FSCR's setup-task CSV export and import, then prove it with a second export. Never between real people. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 04, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_EXM_MANAGE_DELEGATIONS"
task_name: "Manage Delegations"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds one delegation: the delegate may enter expenses for the owner. Only for own test workers nobody signs in as. There is no delete by CSV: plan as if it stays (an end date can be set on the page)."
---

# Manage Delegations (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A delegation lets one person (the delegate) enter expense reports for another person (the owner, named by an assignment and its e-mail). Type `ORA_EXM_DEL_INDIVIDUAL`; the flags say whether the delegate may change accounts or projects. (VERIFIED from the export; screen meaning GUESS.)
Use this skill only between **two own test workers** (for example made with the GoSaaS Common Features skill `import-worker-users`; nobody signs in as them). A delegation between real people changes who can enter their expenses: never do that as a test.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
DELEGATE = the person number of your OWN test worker who will be the delegate, e.g. 103
OWNER    = the person number of your OWN test worker whose expenses the delegate enters, e.g. 104 (not DELEGATE)
START    = the start date, YYYY/MM/DD (today), e.g. 2026/11/30
COMMENT  = PREFIX + short name + text (no "|"), e.g. "GAPFILL_AB_X1 test delegation between test workers"
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<DELEGATE>`, `<OWNER>`, `<START>`, `<COMMENT>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your delegation is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_EXM_MANAGE_DELEGATIONS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. Two own test workers, each with a primary assignment and a work e-mail (GoSaaS skill `import-worker-users`, Common Features). Read both (read only); the files hold names and e-mail addresses: **never print them**:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" /hcmRestApi/resources/11.13.18.05/publicWorkers --query "q=PersonNumber='<DELEGATE>'" --query onlyData=true --query expand=assignments --no-open-browser --output "<RUN>/delegate.json" > "<RUN>/w.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" /hcmRestApi/resources/11.13.18.05/publicWorkers --query "q=PersonNumber='<OWNER>'" --query onlyData=true --query expand=assignments --no-open-browser --output "<RUN>/owner.json" >> "<RUN>/w.out" 2>&1; echo "rc=$?"
python -I -c "
import json,sys
for p in sys.argv[2:]:
    i=json.load(open(p))['items']
    w=i[0] if i else {}
    print(p.replace(chr(92),'/').split('/')[-1], len(i), 'worker(s); own test worker:', w.get('LastName','').startswith(sys.argv[1]), '; assignments:', len(w.get('assignments',[])), '; work e-mail:', bool(w.get('WorkEmail')))
" <PREFIX> "<RUN>/delegate.json" "<RUN>/owner.json"
```
   Expect both `rc=0` and, for each file, `1 worker(s); own test worker: True ; assignments: 1 ; work e-mail: True` (VERIFIED; own test worker = the last name starts with PREFIX, as `import-worker-users` makes it). Anything else: stop; make or pick other own test workers first.
2. No delegation for this delegate, owner and START yet: Step 1 checks it (`MATCHING ROWS: 0`).

## Step 1. Read-only export (files, row counts)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_EXM_MANAGE_DELEGATIONS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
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
python -I "<GAPS>/expenses/scripts/delegation_row.py" --delegate-json "<RUN>/delegate.json" --owner-json "<RUN>/owner.json"   --start <START> --comment x --check-export "<RUN>/export_before/unz/ORA_EXM_DELEGATIONS.csv"
```
Expect (VERIFIED): `ZIP written`; 2 files: `ASM_SETUP_CSV_METADATA.xml` and `ORA_EXM_DELEGATIONS.csv` (2 rows on our first run; more after tests); `MATCHING ROWS: 0` (no delegation yet for this delegate, owner and START; `1` = it exists: pick another START or other workers). The CSV file holds people's names and e-mail addresses: never print it.

## Step 2. Build the row and the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/delegation_row.py" --delegate-json "<RUN>/delegate.json" --owner-json "<RUN>/owner.json" \
  --start <START> --comment "<COMMENT>" --out "<RUN>/row.txt"
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --row "$(cat "<RUN>/row.txt")"
```
- `delegation_row.py` prints `ROW WRITTEN:` and only the shape of the values (letters `a`, digits `9`), never the names (VERIFIED). It writes `DelegateName` = the delegate's ListName (`Last, First`), `AssignmentName` = the owner's primary assignment name (for example `E104`), `AssignmentEmail` = the owner's work e-mail, type `ORA_EXM_DEL_INDIVIDUAL`, both flags `N`, START and COMMENT.
- VERIFIED: our first try used the display name (`First Last`) and the e-mail of the owner as AssignmentName text: the import ended `Completed with warnings` and `A total of 0 rows were processed` (nothing created). With ListName + assignment name it worked.
- Expect `ORA_EXM_DELEGATIONS.csv: 1 row(s)`, then `ZIP: <path>` (a local path inside RUN: safe to report). Do not print `row.txt`.

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_EXM_MANAGE_DELEGATIONS --task-name "Manage Delegations"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Expense Entry Delegation. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`. `Completed with warnings` with 0 rows = nothing created: check the two names (Step 2).

## Step 4. Read back (second export and compare)
Run this step also when the import failed. REST `expenseDelegations` lists only the signed-in user's own delegations (VERIFIED: count 0 for the test account), so the export is the read-back.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_EXM_MANAGE_DELEGATIONS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_EXM_DELEGATIONS.csv=DelegateName+AssignmentName+StartDate | grep -v "added:"
python -I "<GAPS>/expenses/scripts/delegation_row.py" --delegate-json "<RUN>/delegate.json" --owner-json "<RUN>/owner.json"   --start <START> --comment x --check-export "<RUN>/export_after/unz/ORA_EXM_DELEGATIONS.csv"
```
`RESULT: PASS` and `MATCHING ROWS: 1` (VERIFIED) = `ORA_EXM_DELEGATIONS.csv` added 1, removed 0, changed 0, and exactly one row has this delegate, owner and START (the `added:` lines are hidden: they hold names). In the export, `AssignmentName` shows the owner's ListName, not the assignment name sent (VERIFIED): normal.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Delegations**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. Only between own test workers. Never between real people.
2. One delegation per delegate, owner and start date. Test rows stay (no delete by CSV).
3. Names and e-mail addresses are personal data: never print them, never put them in reports.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these workers and date.
| Step | Result |
|---|---|
| Workers | own test workers from `import-worker-users` (person numbers 103 delegate, 104 owner) |
| Try 1 (display name, wrong AssignmentName) | ProcessId 100004743492723: `Completed with warnings`, 0 rows, nothing created |
| Try 2 (`delegation_row.py` values) | ProcessId 100004743493489: 1 row processed, 0 failed |
| Export after | 2 -> 3; compare PASS (only the own row added); comment `GAPFILL_AB_E4_DL1 ...` |
