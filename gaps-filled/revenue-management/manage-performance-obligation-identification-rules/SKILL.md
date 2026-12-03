---
skill_id: "gosaas.gap-fills.revenue-management.manage-performance-obligation-identification-rules"
name: "Manage Performance Obligation Identification Rules (GoSaaS gap fill)"
description: "Create ONE new, disabled performance obligation identification rule header in Revenue Management through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 04, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULES"
task_name: "Manage Performance Obligation Identification Rules"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. A new disabled rule may stay for good; it identifies no performance obligations while disabled. No delete by CSV."
---

# Manage Performance Obligation Identification Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
A performance obligation identification rule tells Revenue Management how to group contract lines into performance obligations. This skill creates one NEW rule header (name, priority, description) that is DISABLED, so it affects no contract. The rule's grouping attributes (the DETAIL file) are NOT covered (GUESS: they need source column names; not tested).
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
NAME   = the new rule name: PREFIX + short upper-case suffix; at most 30 characters (GUESS; 18 characters were VERIFIED)
PRIO   = a rule priority (whole number) that no rule in the export uses (Step 1 prints the numbers in use; VERIFIED: 61)
RULEID = any whole number that no row uses (a placeholder; Oracle replaces it; VERIFIED: 9100000000000062)
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULES --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
None. A new rule header stands alone (VERIFIED).

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.csv` and `..._TRANSLATION.csv` (one row per rule made by earlier tests) and `..._DETAIL.csv` (0 rows). Check NAME is free (`NAME taken: False` is required) and list the priorities in use:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; rows=list(csv.DictReader(open(sys.argv[1]+'/ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.csv',encoding='utf-8-sig'))); print(len(rows),'rows; NAME taken:', any(r['Name']==sys.argv[2] for r in rows))" "<RUN>/export_before/unz" <NAME>
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; rows=list(csv.DictReader(open(sys.argv[1]+'/ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.csv',encoding='utf-8-sig'))); print('priorities in use:', sorted(int(r['Priority']) for r in rows if r['Priority']))" "<RUN>/export_before/unz"
```

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.csv=Name \
  --row "ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.csv|Name=<NAME>|Priority=<PRIO>|PerfObligationGroupRuleId=<RULEID>|Description=<NAME> test|EnabledFlag=N" \
  --row "ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE_TRANSLATION.csv|ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.Name=<NAME>|ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.Priority=<PRIO>|Description=<NAME> test|Language=US|Name=<NAME>|SourceLang=US"
```
Expect (VERIFIED): the rule file `1 row(s)`, the translation file `1 row(s)`, the detail file `0 row(s)`, `ZIP: ...`. Oracle's loader refuses a row whose `PerfObligationGroupRuleId` is EMPTY (VERIFIED, try 1: `For input string: ""` on both objects, nothing created). Send any whole number that no row uses (VERIFIED with `9100000000000061`-style numbers); Oracle ignores it and stores its own new id (VERIFIED: the export after shows a normal 15-digit id). Never copy the id of an existing row: that could point the row at an existing record (GUESS).

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULES --task-name "Manage Performance Obligation Identification Rules"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Revenue Management Performance Obligation Identification Rule. Status: Completed successfully` and the detail object completed, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`. If it says `Completed with errors` and `For input string`, the id column was empty (see Step 2).

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.csv=Name --expect ORA_VRM_PERFORMANCE_OBLIGATION_IDENTIFICATION_RULE.csv=<NAME>
```
`RESULT: PASS` = nothing removed or changed, and your key is among the added rows (VERIFIED). Rows of other people's test records (same prefix) may also show as added if they were made after your before-export. If the compare says there is no export in a folder, that means "export again", not "the import failed". No REST resource was tried (GUESS: none); the export compare is the proof.

## Rules and limits
1. New rules only; never send an existing name (or an existing name + priority).
2. The id column must not be empty (see Step 2). VERIFIED.
3. Tested disabled (`EnabledFlag N`) with no detail rows. Enabled rules and detail rows are GUESS.
4. Test records stay (no delete by CSV). Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
| Step | Result |
|---|---|
| Export before | 4 rules, 4 translation rows, 0 detail rows |
| Try 1: id empty | ProcessId 100004744537381: both objects failed, `For input string: ""` (nothing created) |
| Try 2: rule `GAPFILL_AB_RV4_PR1`, priority 61, id placeholder | ProcessId 100004744532651: 2 objects succeeded, 0 failed |
| Export after + compare | rules 4 -> 5, translation 4 -> 5, existing changed 0: `RESULT: PASS` |
