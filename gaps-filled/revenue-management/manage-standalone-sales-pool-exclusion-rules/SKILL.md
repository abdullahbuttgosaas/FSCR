---
skill_id: "gosaas.gap-fills.revenue-management.manage-standalone-sales-pool-exclusion-rules"
name: "Manage Standalone Sales Pool Exclusion Rules (GoSaaS gap fill)"
description: "Create ONE new rule group (query group) in the Revenue Management standalone sales pool exclusion rules through FSCR's setup-task CSV export and import, then prove it with a second export. The rule CONDITION (query row) cannot be loaded by CSV. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Revenue Management batch 03, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_VRM_MANAGE_STANDALONE_SALES_POOL_EXCLUSION_RULES"
task_name: "Manage Standalone Sales Pool Exclusion Rules"
offering: "Financials (Revenue Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds NEW records. The seeded rule context row is sent unchanged as the parent. A rule group may stay for good. No delete by CSV."
---

# Manage Standalone Sales Pool Exclusion Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
Standalone sales pool exclusion rules decide which sales are left out of the standalone selling price pool. They live in the seeded rules context `VRM_AUTO_EXCLUSION_RULES`. This skill creates one NEW rule group under that context. LIMIT (VERIFIED): a rule condition (the QUERY file) failed to load in our test with an Oracle error (see Rules), so this skill covers the group only; the condition and the result are not covered.
Never change or re-send an existing record (a row with an existing key would UPDATE it). Route: FSM CSV (task-level export, then task-level import of a package that holds only your new rows). VERIFIED.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds revenue-management/scripts/
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_ (upper case, ends with _)
NAME   = the new group name: PREFIX + short upper-case suffix; at most 30 characters (GUESS; 18 characters were VERIFIED)
```
Replace every `<...>` in the commands with its value before you run the block. Git Bash: paths as `E:/...` (never `/e/...`); start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (shell variables do not survive between calls).
Create RUN first with `mkdir -p "<RUN>"`; if this skill is run as a prerequisite of another, give it its own sub-folder (for example `<RUN>/vs`) so the `export_before`, `payload` and `import_result` folders do not collide. `<MODULE_ID>`, where a command uses it, is the value printed in Step 1. Row counts quoted below were the state on 2026-12-03 and grow with every test run (yours will be higher): judge the result by before + 1 and by the compare output, not by the quoted number. Other people's test rows may show as added in the compare; `RESULT: PASS` still holds when your own key is among them. A brief that names the task, the NAME and the environment to use counts as the approval for the single import in Step 3.

## Shell, logs and counts (read first)
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- Never print an export CSV whole or the metadata XML (they hold user names). FSCR's export and import file names start with the environment name: do not copy them into reports.
- To look at an `.out` file, hide addresses: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder name (read-only, up to 3 times; for example `export_before2`) and use that folder in every later command. VERIFIED (it happens).
- **Import polling error** (`Error: The read operation timed out`, `Remote end closed connection`, or any other polling/connection error after a ProcessId line was printed; no `*process_log.txt` yet; `read_import_log.py` then prints `IMPORT: FAIL (found 0 process logs; need exactly 1)`, which here means "fetch the log", not "the import failed"): the import still runs. NEVER import again. Wait up to 1 minute if you can (fetching at once also works; it is safe to repeat), then fetch the log: `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_VRM_MANAGE_STANDALONE_SALES_POOL_EXCLUSION_RULES --process-id <PROCESSID> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`. VERIFIED. If no ProcessId line was printed, wait 2 minutes, run the read-back, and import again only if your record is not there.
- Do not wrap FSCR scripts in a shell `timeout`.

## Sign-in
Run FSCR scripts with their full path and `python -B` (never `-I` for FSCR scripts or `rest_call.py`: sign-in needs packages from the user site). If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page; do not print the log). A sign-in lasts about an hour. An unattended run stops here and reports. Never print tokens, the server address or user names.

## Prerequisites
None. The seeded context `VRM_AUTO_EXCLUSION_RULES` (application 10455) must be in the export (VERIFIED: 1 row, with 213 context attribute rows and 1 context result row).

## Step 1. Read-only export (before)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_STANDALONE_SALES_POOL_EXCLUSION_RULES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
Expect (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` and 8 CSVs. `ORA_VRM_STANDALONE_SALES_POOL_EXCLUSION_RULE.csv` has the 1 seeded context row; `..._CONTEXT_ATTRIBUTE.csv` 213 rows; `..._CONTEXT_RESULT.csv` 1 row; the query, group result and entity reference files 0 rows; the query group file has one row per earlier test group (0 before any test). Check NAME is free (`NAME taken: False` is required; stop if it prints True):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; rows=list(csv.DictReader(open(sys.argv[1]+'/ORA_REVENUE_MANAGEMENT_SSP_EXCLUSION_QUERY_GROUP.csv',encoding='utf-8-sig'))); print(len(rows),'groups; NAME taken:', any(r['QueryGroupName']==sys.argv[2] for r in rows))" "<RUN>/export_before/unz" <NAME>
```

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_REVENUE_MANAGEMENT_SSP_EXCLUSION_QUERY_GROUP.csv=QueryGroupName \
  --copy-row "ORA_VRM_STANDALONE_SALES_POOL_EXCLUSION_RULE.csv|ContextName=VRM_AUTO_EXCLUSION_RULES" \
  --row "ORA_REVENUE_MANAGEMENT_SSP_EXCLUSION_QUERY_GROUP.csv|ORA_VRM_STANDALONE_SALES_POOL_EXCLUSION_RULE.ApplicationId=10455|ORA_VRM_STANDALONE_SALES_POOL_EXCLUSION_RULE.ContextName=VRM_AUTO_EXCLUSION_RULES|QueryGroupName=<NAME>|QueryGroupUserName=<NAME>|QueryGroupDesc=<NAME> test|MultiRuleResultFlag=N|UseDefaultResultFlag=N|IsDefaultResultReqFlag=N|UseContextMetadata=N"
```
Expect (VERIFIED): `ORA_REVENUE_MANAGEMENT_SSP_EXCLUSION_QUERY_GROUP.csv: 1 row(s)`, `ORA_VRM_STANDALONE_SALES_POOL_EXCLUSION_RULE.csv: 1 row(s)` (the seeded parent copied UNCHANGED with `--copy-row`: never send it with blank columns, that could blank the seeded row), the other files `0 row(s)`, `ZIP: ...`. Do NOT add a `ORA_REVENUE_MANAGEMENT_SSP_EXCLUSION_QUERY.csv` row (see Rules).

## Step 3. Import
Approval: the person must approve the environment, the task and the exact new record names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_VRM_MANAGE_STANDALONE_SALES_POOL_EXCLUSION_RULES --task-name "Manage Standalone Sales Pool Exclusion Rules"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (the number on the `Started ...` line): it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): all 8 objects `Completed successfully`, `Total Objects Succeeded: 8`, `Total Objects Failed: 0`, `IMPORT: PASS`. (Only the context attribute object prints a row count, `A total of 1 rows were processed`; the other objects print only a status line.)

## Step 4. Read back
Run this step also when the import failed: it proves whether anything changed. Export again into `export_after` (same command as Step 1, folder `export_after`), then compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_VRM_MANAGE_STANDALONE_SALES_POOL_EXCLUSION_RULES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/revenue-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_REVENUE_MANAGEMENT_SSP_EXCLUSION_QUERY_GROUP.csv=QueryGroupName --expect ORA_REVENUE_MANAGEMENT_SSP_EXCLUSION_QUERY_GROUP.csv=<NAME>
```
`RESULT: PASS` = nothing removed or changed, and your key is among the added rows (VERIFIED). Rows of other people's test records (same prefix) may also show as added if they were made after your before-export. If the compare says there is no export in a folder, that means "export again", not "the import failed". The seeded context row must show `changed 0` (VERIFIED). No REST resource was tried (GUESS: none).

## Rules and limits
1. FAILED (VERIFIED, 1 try): a package with a group AND a query (rule condition) row failed on all 8 objects with `JBO-27020: The set method for attribute "DetailedSelectStatement" in QueryEO cannot be resolved`. The query file has no such column, so this looks like an Oracle-side loader fault for the query object; the condition therefore has to be created on the screen (GUESS: Oracle fix needed, not tested further).
2. The group result file (`..._QUERY_GROUP_RESULT.csv`) and the entity reference files were NOT tested.
3. New groups only; never send an existing group name.
4. Test records stay (no delete by CSV). Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03; codes and ProcessIds only; do not reuse these names)
| Step | Result |
|---|---|
| Export before | context 1, attributes 213, result 1, groups 0, queries 0 |
| Try 1: group + query row | ProcessId 100004744534975: all 8 objects failed, JBO-27020 on `DetailedSelectStatement` (nothing created) |
| Try 2: group only (`GAPFILL_AB_RV3_EX2`) | ProcessId 100004744538035: 8 objects succeeded, 0 failed |
| Export after + compare | groups 0 -> 1, context row changed 0: `RESULT: PASS` |
