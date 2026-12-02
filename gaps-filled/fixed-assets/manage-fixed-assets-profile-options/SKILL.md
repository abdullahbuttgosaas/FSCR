---
skill_id: "gosaas.gap-fills.fixed-assets.manage-fixed-assets-profile-options"
name: "Manage Fixed Assets Profile Options (GoSaaS gap fill)"
description: "Set ONE USER-level value of a Fixed Assets profile option for one own test user through FSCR's setup-task CSV import, then prove it with REST userProfileOptionValues. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 02, 2026-12-02. Written and tested live on one test environment. NOT official FSCR."
task_code: "FA_MANAGE_FIXED_ASSETS_PROFILE_OPTIONS"
task_name: "Manage Fixed Assets Profile Options"
offering: "Financials (Fixed Assets)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "a test user nobody signs in with (PREFIX name), e.g. made with the gap skill common-features/create-implementation-users"
side_effects:
  - "Read-only export and REST reads; one CSV import that sets one USER-level value for one test user. The SITE value and every other user's value stay as they are. The option row is sent unchanged (parent row). No delete by CSV."
---

# Manage Fixed Assets Profile Options (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
Fixed Assets profile options are settings of the Fixed Assets application (application id 140, VERIFIED by REST). There were 9 (VERIFIED): FA_BATCH_SIZE, FA_CACHE_USAGE, FA_DEFAULT_BOOK, FA_DEPRN_SINGLE, FA_NO_JOB_ONLINE_TRX, FA_NUM_PARALLEL_REQUESTS, FA_TIME_DIAGNOSTIC, ORA_FA_DAYS_TO_RETAIN_REPORT_DATA, ORA_FA_ENABLE_GASB34. Only two have the USER level enabled AND updatable: `FA_DEFAULT_BOOK` (value = an asset book name) and `ORA_FA_ENABLE_GASB34` (Y/N, "Enable GASB 34 Asset Additions for Assets").
This skill sets **one USER-level value for one own test user**. That changes only that user's setting. It never changes the SITE value (that would change everyone; not covered here).
Two facts decide the route (VERIFIED):
- The task export lists an option only after someone has imported a value for it (VERIFIED: before our first import all 3 files had 0 rows; after it the export held the option row and its 3 level rows). When the option is not in the export, the builder takes its parent row from REST `profileOptions/<OPTION>` (same values, sent unchanged); when it is, the builder copies the export row unchanged.
- The export never shows USER values; the read-back is REST `profileOptions/<OPTION>/child/userProfileOptionValues`.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
OPTION = ORA_FA_ENABLE_GASB34 (VERIFIED). FA_DEFAULT_BOOK also allows USER values but needs an asset book you may use (GUESS, not tested).
USER   = a test user that nobody signs in with, your own (PREFIX name), e.g. GAPFILL_AB_B11_U1 made with common-features/create-implementation-users (no roles needed).
VALUE  = Y or N (the option's list is lookup YES_NO, VERIFIED from the option's SqlValidation). We used Y.
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code FA_MANAGE_FIXED_ASSETS_PROFILE_OPTIONS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites
1. Read the option, its levels, and check USER level is enabled and updatable:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/fixed-assets/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>" \
  --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/option.json"
python -B "<GAPS>/fixed-assets/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>/child/profileOptionLevels" \
  --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/levels.json"
python -I -c "import json,sys; o=json.load(open(sys.argv[1])); l=json.load(open(sys.argv[2])); print(o['ProfileOptionName'], 'app', o['ApplicationId']); print([(i['LevelName'], 'enabled', i['EnabledFlag'], 'updatable', i['UpdateableFlag']) for i in l['items']])" "<RUN>/option.json" "<RUN>/levels.json"
```
Expect (VERIFIED): `ORA_FA_ENABLE_GASB34 app 140` and a list of 3 levels (PRODUCT, SITE, USER) that holds `('USER', 'enabled', 'Y', 'updatable', 'Y')`. If USER is not `Y`/`Y`, stop: this option cannot take a USER value.
To list all Fixed Assets options: `profileOptions` with `--query "q=ApplicationShortName='FA'"` (VERIFIED, 9 rows; `'OFA'` gives 0 rows, and `q=ProfileOptionCode LIKE ...` gives HTTP 400).
2. USER exists. Read its SCIM id (USERID); the CSV needs it as `LevelValue` (a user NAME is refused, FND-4686, seen in the Cash Management skill). Save it to a file and never print it:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/fixed-assets/scripts/rest_call.py" "<FSCR>" "/hcmRestApi/scim/Users" --scim-only \
  --query 'filter=userName eq "<USER>"' --query attributes=id,userName,active --no-open-browser --timeout 90 --output "<RUN>/scim_user.json"
python -I -c "import json,sys; r=json.load(open(sys.argv[1])).get('Resources',[]); print(len(r), 'user(s) found', [(x['userName'], x.get('active'), 'id length', len(x['id'])) for x in r])" "<RUN>/scim_user.json"
```
Expect `1 user(s) found` with an id of 32 characters (VERIFIED). 0 users: make the test user first; never use a real person.
3. USER has no value yet for OPTION, and note the SITE value:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/fixed-assets/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>/child/userProfileOptionValues" \
  --query onlyData=true --query limit=500 --query fields=UserName,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/user_before.json"
python -B "<GAPS>/fixed-assets/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>/child/siteProfileOptionValues" \
  --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_before.json"
python -I -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); print('hasMore', a.get('hasMore'), 'user values n =', a['count']); print('USER value exists: STOP' if any(i['UserName']==sys.argv[3] for i in a['items']) else 'USER has no value: OK'); print('SITE', [i['ProfileOptionValue'] for i in b['items']])" "<RUN>/user_before.json" "<RUN>/site_before.json" <USER>
```
Expect (VERIFIED): `hasMore False user values n = <n>`, `USER has no value: OK` (any n is fine: other test users may already have values; Step 4 expects n+1) (a value would make the import an update: pick another test user), `SITE []` (no SITE value on our environment). These reads print only test-user names you filter for, never other users.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_FIXED_ASSETS_PROFILE_OPTIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; `FND_APP_PROFILE_OPTION.csv`, `FND_APP_PROFILE_VALUE.csv`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv` (+ the metadata XML). Either all 0 rows (no value was ever imported for a Fixed Assets option), or, once OPTION got a value by import, 1 option row and its 3 level rows (USER values never show). Both are fine.

## Step 2. Build the package (offline)
The SCIM id is read into a shell variable inside the same call and never printed:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
USERID=$(python -I -c "import json,sys; print(json.load(open(sys.argv[1]))['Resources'][0]['id'])" "<RUN>/scim_user.json")
python -I "<GAPS>/fixed-assets/scripts/profile_user_value_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --option <OPTION> --level-value "$USERID" --value <VALUE> --option-json "<RUN>/option.json" --levels-json "<RUN>/levels.json" 2>&1 | sed "s/$USERID/<USERID>/"
```
Expect (VERIFIED): only when OPTION is not in the export, first `parent row of <OPTION> taken from --option-json (REST read)`; then always `FND_APP_PROFILE_OPTION.csv: 1 row (parent, unchanged)`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv: 0 row(s)`, `FND_APP_PROFILE_VALUE.csv: 1 row(s) USER <USERID> = <VALUE>`, `ZIP: <path>`. The builder STOPs if USER level is not enabled and updatable.

## Step 3. Import
Approval: the person must approve the environment, the task, OPTION, USER and VALUE before this step (no new record name: this task sets one value).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code FA_MANAGE_FIXED_ASSETS_PROFILE_OPTIONS --task-name "Manage Fixed Assets Profile Options" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log). The log also prints `Total Objects Processed: <n>`.

Success (VERIFIED), word for word: `Business object: Application Profile Value. Status: Completed successfully`, `A total of 2 rows were processed. 0 rows of them failed` (the unchanged option row + the value row), `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (REST)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/fixed-assets/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>/child/userProfileOptionValues" \
  --query onlyData=true --query limit=500 --query fields=UserName,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/user_after.json"
python -B "<GAPS>/fixed-assets/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>/child/siteProfileOptionValues" \
  --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_after.json"
python -I -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); c=json.load(open(sys.argv[4])); print('USER', [(i['UserName'], i['ProfileOptionValue']) for i in a['items'] if i['UserName']==sys.argv[3]]); print('user values before', c['count'], 'after', a['count']); print('SITE', [i['ProfileOptionValue'] for i in b['items']])" "<RUN>/user_after.json" "<RUN>/site_after.json" <USER> "<RUN>/user_before.json"
```
PASS (VERIFIED) = `USER [('<USER>', '<VALUE>')]`, user values before n after n+1, SITE the same as before (`[]` on our environment).

## Rules and limits
1. USER level only, own test user only. Never set a SITE value and never a real person's value.
2. If USER already has a value, stop (a second import would update it).
3. Test values stay (no delete by CSV); the test user does not sign in, so nobody sees a change.
4. Tested on one environment, release 26D, option ORA_FA_ENABLE_GASB34.

## Worked example (VERIFIED, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | ORA_FA_ENABLE_GASB34 app 140, USER enabled + updatable; test user `GAPFILL_AB_B11_U1` (32-character SCIM id); no USER values, SITE [] |
| Export before | 3 files, 0 rows |
| Build | parent row from REST; value USER = Y |
| Import | ProcessId 100004744497317: 2 rows processed, 0 failed |
| REST after | user values 0 -> 1, `GAPFILL_AB_B11_U1` = Y; SITE [] unchanged |
| Fresh test (v1.0.0) | user `GAPFILL_AB_B11_U2F`: export now 1 option row + 3 level rows, parent copied from the export; ProcessId 100004744500303; user values 1 -> 2; PASS |
