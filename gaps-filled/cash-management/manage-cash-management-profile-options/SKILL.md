---
skill_id: "gosaas.gap-fills.cash-management.manage-cash-management-profile-options"
name: "Manage Cash Management Profile Options (GoSaaS gap fill)"
description: "Set ONE USER-level value of a Cash Management profile option for your own test user (task Manage Cash Management Profile Options) through FSCR's setup-task CSV export and import, then prove it by REST and an unchanged export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 02, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "CE_MANAGE_CASH_MANAGEMENT_PROFILE_OPTIONS"
task_name: "Manage Cash Management Profile Options"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds one USER-level profile value for one test user. The SITE value is not touched. No delete by CSV."
---

# Manage Cash Management Profile Options (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
Cash Management profile options are settings of the Cash Management application (application id read from the export), set at SITE level (everyone) or USER level (one user). Ours: `CE_USE_EXISTING_BANK_BRANCH` ("Use Existing Banks and Branches") and `CE_DISABLE_BANK_VAL` ("Disable Country Specific Bank Validations"), both Y/N with levels SITE and USER updatable (VERIFIED from the export).
This skill sets **one USER-level value for one test user** through the task's CSV. That changes only that user's setting. It never changes the SITE value (that would change everyone; only with the owner's written approval, not covered here).
Read-back: REST `profileOptions/<OPTION>/child/userProfileOptionValues` and `.../siteProfileOptionValues` (VERIFIED). The task export lists only SITE values, so it cannot show the USER value (VERIFIED: the USER value never appears in the export).

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
OPTION = the profile option, one listed in Step 1 with USER level enabled (ours: CE_USE_EXISTING_BANK_BRANCH).
USER   = a test user that nobody signs in with, your own (PREFIX name), e.g. made with the gap skill create-implementation-users (no roles needed).
VALUE  = the USER value (Y or N for these options); we used N (the SITE value was Y).
```
## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<USER>`, `<OPTION>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; repeat Prerequisite 2's USER read (REST; the export never shows USER values); if `<USER>` has no value, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code CE_MANAGE_CASH_MANAGEMENT_PROFILE_OPTIONS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. USER exists. Read its SCIM id (USERID); the CSV needs it as `LevelValue` (VERIFIED: the user NAME is refused). Save it to a file and never print it:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/hcmRestApi/scim/Users" --scim-only \
  --query 'filter=userName eq "<USER>"' --query attributes=id,userName,active --no-open-browser --timeout 90 --output "<RUN>/scim_user.json"
python -I -c "import json,sys; r=json.load(open(sys.argv[1])).get('Resources',[]); print(len(r), 'user(s) found', [(x['userName'], x.get('active'), 'id length', len(x['id'])) for x in r])" "<RUN>/scim_user.json"
```
   Expect `1 user(s) found` with an id of 32 characters (VERIFIED). 0 users: make the test user first; never use a real person.
2. USER has no value yet for OPTION, and note the SITE value:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>/child/userProfileOptionValues" \
  --query onlyData=true --query limit=500 --query fields=UserName,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/user_before.json"
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>/child/siteProfileOptionValues" \
  --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_before.json"
python -I -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); print('hasMore', a.get('hasMore')); print('USER value exists' if any(i['UserName']==sys.argv[3] for i in a['items']) else 'USER has no value: OK'); print('SITE', [i['ProfileOptionValue'] for i in b['items']])" "<RUN>/user_before.json" "<RUN>/site_before.json" <USER>
```
   `USER value exists`: stop (GUESS: a new row would update it; not tested). Write down the SITE value (VERIFIED: `SITE ['Y']`). The USER list holds other users' names: the filter prints only your check, never the list.
`rest_call.py` prints only `HTTP <status>` and a `Wrote <file> (<n> bytes)` line (never the server address or a token); read the JSON only through the filter shown.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_MANAGEMENT_PROFILE_OPTIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "
import csv,sys
d=sys.argv[1]
for r in csv.DictReader(open(d+'/ORA_FND_APP_PROFILE_OPTION_LEVEL.csv',encoding='utf-8-sig')): print(r['FND_APP_PROFILE_OPTION.ProfileOptionName'], r['LevelName'], 'enabled', r['EnabledFlag'], 'updatable', r['UpdateableFlag'])
for r in csv.DictReader(open(d+'/FND_APP_PROFILE_VALUE.csv',encoding='utf-8-sig')): print('value', r['FND_APP_PROFILE_OPTION.ProfileOptionName'], r['LevelName'], r['ProfileOptionValue'])
" "<RUN>/export_before/unz"
```
Expect (VERIFIED): `ZIP written`; files `FND_APP_PROFILE_OPTION.csv`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv`, `FND_APP_PROFILE_VALUE.csv` + metadata; OPTION listed with `USER enabled Y updatable Y`; only SITE values listed.

## Step 2. Build the package (offline)
The option row goes in unchanged (parent row); one new USER value row. USERID is passed from the file, never typed or printed:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/cash-management/scripts/profile_user_value_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --option <OPTION> \
  --level-value "$(python -I -c "import json,sys; print(json.load(open(sys.argv[1]))['Resources'][0]['id'])" "<RUN>/scim_user.json")" \
  --value <VALUE> | sed -E 's/USER [0-9A-Fa-f]{32}/USER <USERID>/'
```
Expect (VERIFIED): `FND_APP_PROFILE_OPTION.csv: 1 row (parent, unchanged)`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv: 0 row(s)`, `FND_APP_PROFILE_VALUE.csv: 1 row(s) USER <USERID> = <VALUE>`, `ZIP: <path>`. The builder STOPs if OPTION is missing or USER level is not enabled and updatable. It cannot see existing USER values (the export lists SITE values only), so the REST check in Prerequisite 2 is the only guard against an update.

## Step 3. Import
Approval: the person must approve the environment, the task, OPTION, USER and VALUE before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_MANAGEMENT_PROFILE_OPTIONS --task-name "Manage Cash Management Profile Options" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/cash-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Success (VERIFIED), word for word: `Business object: Application Profile Value. Status: Completed successfully`, `A total of 2 rows were processed. 0 rows of them failed` (option row + value row), `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.
With the user NAME as LevelValue Oracle refuses (VERIFIED): `JBO-27023`, `JBO-27024`, and in the full log `FND-4686 You cannot create a profile value for profile <OPTION> because user <USER> is invalid`; nothing is created.

## Step 4. Read back (REST, and export shows no change)
Repeat Prerequisite 2's two REST reads into `user_after.json` and `site_after.json` (the user read with `--query limit=500` as in Prerequisite 2), then:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); print('hasMore', a.get('hasMore')); print('USER', [(i['UserName'], i['ProfileOptionValue']) for i in a['items'] if i['UserName']==sys.argv[3]]); print('SITE', [i['ProfileOptionValue'] for i in b['items']])" "<RUN>/user_after.json" "<RUN>/site_after.json" <USER>
```
PASS (VERIFIED) = `hasMore False` (if True, raise `limit` and read again), `USER [('<USER>', '<VALUE>')]` and SITE equal to the value written down in Prerequisite 2. Then a second export and compare must show no change (the SITE value and option rows untouched):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CE_MANAGE_CASH_MANAGEMENT_PROFILE_OPTIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/cash-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key FND_APP_PROFILE_OPTION.csv=ProfileOptionName --key ORA_FND_APP_PROFILE_OPTION_LEVEL.csv=FND_APP_PROFILE_OPTION.ProfileOptionName+LevelName --key FND_APP_PROFILE_VALUE.csv=FND_APP_PROFILE_OPTION.ProfileOptionName+LevelName
```
Expect (VERIFIED) every file `added 0, removed 0, changed 0` and `RESULT: PASS` (no `--expect`: the USER value is not in the export).

## Rules and limits
1. USER level on your own test user only. Never change the SITE value in a test; never set a value for a real person.
2. The USER value stays (this skill has no delete; REST `userProfileOptionValues` allows delete per its describe, GUESS, not used).
3. Tested on one environment, release 26D, option CE_USE_EXISTING_BANK_BRANCH.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these values.
| Step | Result |
|---|---|
| Prerequisites | test user `GAPFILL_AB_B11_U1`, no USER value; SITE value Y |
| Try 1 | LevelValue = user name; ProcessId 100004743505566: refused FND-4686 (user invalid); nothing created (REST USER values still 0) |
| Try 2 | LevelValue = SCIM id, VALUE N; ProcessId 100004744460075: 2 rows processed, 0 failed |
| REST after | USER value N for the test user; SITE still Y; export compare: no change, RESULT: PASS |
