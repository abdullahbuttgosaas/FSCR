---
skill_id: "gosaas.gap-fills.revenue-management.manage-performance-satisfaction-plans"
name: "Manage Performance Satisfaction Plans (GoSaaS gap fill)"
description: "Create ONE new fixed performance satisfaction plan (a revenue scheduling rule with its period percentages) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 04, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_PERFORMANCE_SATISFACTION_PLANS"
task_name: "Manage Performance Satisfaction Plans"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. A new rule in a reference data set may stay for good; it is used only if a contract or invoice line refers to it. No delete by CSV."
---

# Manage Performance Satisfaction Plans (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
A performance satisfaction plan spreads revenue over periods (for example 50% in each of two months). In Oracle it is stored as an accounting rule, the same table as Receivables revenue scheduling rules (the GoSaaS skill `receivables/revenue-scheduling-rules` uses the same package). This skill creates one NEW fixed-duration plan with two periods.
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
NAME   = the new plan name: PREFIX + short upper-case suffix; at most 30 characters (GUESS; 18 characters were VERIFIED)
SET    = the reference data set code of the plan, read from the seeded rows of `AR_ACCOUNTING_RULE.csv` (VERIFIED: the seeded rules use one common set)
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_PERFORMANCE_SATISFACTION_PLANS --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
None. A new plan is a stand-alone row in a reference data set (VERIFIED).

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_SATISFACTION_PLANS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `AR_ACCOUNTING_RULE.csv` (the seeded rules and any made by earlier tests) and `AR_ACCOUNTING_RULE_SCHEDULE.csv` (one row per period). Check NAME is free (`NAME taken: False` is required) and read the set code used by the seeded rules:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; rows=list(csv.DictReader(open(sys.argv[1]+'/AR_ACCOUNTING_RULE.csv',encoding='utf-8-sig'))); print(len(rows),'rows; NAME taken:', any(r['Name']==sys.argv[2] for r in rows))" "<RUN>/export_before/unz" <NAME>
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; rows=list(csv.DictReader(open(sys.argv[1]+'/AR_ACCOUNTING_RULE.csv',encoding='utf-8-sig'))); print('SetCode values:', sorted({r['SetCode'] for r in rows}))" "<RUN>/export_before/unz"
```

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key AR_ACCOUNTING_RULE.csv=Name \
  --row "AR_ACCOUNTING_RULE.csv|Name=<NAME>|SetCode=<SET>|Description=<NAME> test|Type=A|Occurrences=2|DeferredRevenueFlag=N|Status=A" \
  --row "AR_ACCOUNTING_RULE_SCHEDULE.csv|AR_ACCOUNTING_RULE.Name=<NAME>|AR_ACCOUNTING_RULE.SetCode=<SET>|PeriodNumber=1|Percent=50|SetCode=<SET>" \
  --row "AR_ACCOUNTING_RULE_SCHEDULE.csv|AR_ACCOUNTING_RULE.Name=<NAME>|AR_ACCOUNTING_RULE.SetCode=<SET>|PeriodNumber=2|Percent=50|SetCode=<SET>"
```
Expect (VERIFIED): `AR_ACCOUNTING_RULE.csv: 1 row(s)`, `AR_ACCOUNTING_RULE_SCHEDULE.csv: 2 row(s)`, `ZIP: ...`. Type `A` = fixed schedule, Status `A` = active, DeferredRevenueFlag `N` (copied from the seeded fixed rules, e.g. the 6-month fixed rule; VERIFIED). One schedule row per period; the percents of a fixed plan must add up to 100 (GUESS: a wrong total was not tried). Leave `ModuleId`, `CalendarId`, `Frequency` and audit columns empty (VERIFIED). Never copy an internal id from the export.

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_SATISFACTION_PLANS --task-name "Manage Performance Satisfaction Plans"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Receivables Revenue Scheduling Rule. Status: Completed successfully` with `A total of 1 rows were processed. 0 rows of them failed`, the schedule and period type objects completed, `Total Objects Succeeded: 3`, `Total Objects Failed: 0`, `IMPORT: PASS`. The log counts only the rule row; the compare shows the schedule rows.

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_SATISFACTION_PLANS --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key AR_ACCOUNTING_RULE.csv=Name --key AR_ACCOUNTING_RULE_SCHEDULE.csv=AR_ACCOUNTING_RULE.Name+PeriodNumber \
  --expect AR_ACCOUNTING_RULE.csv=<NAME>
```
`RESULT: PASS` = nothing removed or changed, and your key is among the added rows (VERIFIED). Rows of other people's test records (same prefix) may also show as added if they were made after your before-export. If the compare says there is no export in a folder, that means "export again", not "the import failed". Expect rule rows +1 and schedule rows +2 with your NAME, none removed or changed (VERIFIED). No REST resource was tried for the plan itself (GUESS: only a list of values exists); the export compare is the proof.

## Rules and limits
1. New plans only; never send an existing name + set (it would update that plan).
2. Tested: Type A (fixed), 2 periods of 50%. Other types (`PP_DR_ALL`, `PP_DR_PP` daily rate) and deferred plans are GUESS.
3. Test records stay (no delete by CSV). Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
| Step | Result |
|---|---|
| Export before | 16 rules, 55 schedule rows |
| New plan | `GAPFILL_AB_RV4_SP1`, Type A, 2 x 50% |
| Import | ProcessId 100004744535757: 3 objects succeeded, 0 failed |
| Export after + compare | rules 16 -> 17, schedule 55 -> 57, existing changed 0: `RESULT: PASS` |
