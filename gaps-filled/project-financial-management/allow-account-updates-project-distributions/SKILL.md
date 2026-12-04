---
skill_id: "gosaas.gap-fills.project-financial-management.allow-account-updates-project-distributions"
name: "Allow Account Updates on Project-Related Distributions (GoSaaS gap fill)"
description: "Set ONE USER-level value of the profile option PJC_ALLOW_ACCOUNT_OVERRIDE (task Allow Account Updates on Project-Related Distributions) for one own test user through FSCR's setup-task CSV import, then prove it with REST userProfileOptionValues. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 9, 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJC_ALLOW_UPDATE_OF_ACCTS_PROJECT_DISTRIBUTIONS_PROFILE_OPT"
task_name: "Allow Account Updates on Project-Related Distributions"
offering: "Financials (Project Financial Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "a test user nobody signs in with (PREFIX name), e.g. made with the gap skill common-features/create-implementation-users"
side_effects:
  - "Read-only export and REST reads; one CSV import that sets one USER-level value for one test user. The SITE value and every other user's value stay as they are. No delete by CSV."
---

# Allow Account Updates on Project-Related Distributions (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
**Allow Account Updates on Project-Related Distributions** is the setup task that sets the profile option `PJC_ALLOW_ACCOUNT_OVERRIDE` (Project Financial Management, application id 10036, VERIFIED by REST). The SITE value is N (VERIFIED). The SITE and **USER** levels are enabled and updatable (the PRODUCT level is not).
This skill sets **one USER-level value for one own test user** (a test user nobody signs in with). That changes only that user's setting. It never changes the SITE value (that would change everyone; not covered here).
Two facts decide the route (VERIFIED): the task export is **empty** (3 files, header row only) until a value has been imported for the option, so then the option row (the parent of the value row) is built from REST (after an earlier import the export lists the option row and the builder copies it unchanged); and the export never shows USER values, so the read-back is REST `profileOptions/<OPTION>/child/userProfileOptionValues`.
Value to set: Y or N (lookup PJC_YES_NO).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds project-financial-management\scripts\ (rest_call.py, read_import_log.py, profile_value_package.py)
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
OPTION = PJC_ALLOW_ACCOUNT_OVERRIDE
USER   = a test user that nobody signs in with, your own (PREFIX name), e.g. made with the gap skill common-features/create-implementation-users (no roles needed). Never a real person.
VALUE  = the USER value (Y or N (lookup PJC_YES_NO)). We used Y (the SITE value is N). Pick a value different from the SITE value, so the change is visible; the same value also loads, but then only the user-value count (n to n+1) proves it.
```
`rest_call.py` (copied from FSCR's REST client wrapper; shows Oracle's real error text) prints only `HTTP <status>` and a `Wrote <file> (<n> bytes)` line, never the server address or a token. All commands below use `python -B <GAPS>/project-financial-management/scripts/rest_call.py <FSCR>` for it.

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<OPTION>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/<result folder>"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user).
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times).
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/<name>.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print the whole `.out` file).
- No ProcessId line after an error: **do not import again**; read the value back by REST first (the same reads as in the skill, but write them to NEW file names such as `site_check.json` so `site_before.json` and `option.json` are not overwritten); only an unchanged value proves nothing was loaded. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJC_ALLOW_UPDATE_OF_ACCTS_PROJECT_DISTRIBUTIONS_PROFILE_OPT --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/<result folder>/recovered_process_log.txt"` (a file path, not a folder; create the folder first) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead. FSCR's listener uses port 8765.
- Never print tokens, the server address or user names.

## Prerequisites
1. Read the option and its levels, and check USER is enabled and updatable:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
R="/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/option.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/profileOptionLevels" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/levels.json"
python -I -c "import json,sys; o=json.load(open(sys.argv[1])); l=json.load(open(sys.argv[2])); print(o['ProfileOptionName'],'app',o['ApplicationId']); print([(i['LevelName'],'enabled',i['EnabledFlag'],'updatable',i['UpdateableFlag']) for i in l['items']])" "<RUN>/option.json" "<RUN>/levels.json"
```
Expect (VERIFIED): `PJC_ALLOW_ACCOUNT_OVERRIDE app 10036` and `('USER', 'enabled', 'Y', 'updatable', 'Y')` among the levels. If USER is not `Y`/`Y`, stop: this option cannot take a USER value (the builder checks too).
2. USER exists. Read its SCIM id (USERID); the CSV needs it as `LevelValue` (a user NAME is refused, FND-4686, seen in the Cash Management skill). Save it to a file and never print it:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "/hcmRestApi/scim/Users" --scim-only \
  --query 'filter=userName eq "<USER>"' --query attributes=id,userName,active --no-open-browser --timeout 90 --output "<RUN>/scim_user.json"
python -I -c "import json,sys; r=json.load(open(sys.argv[1])).get('Resources',[]); print(len(r), 'user(s) found', [(x['userName'], x.get('active'), 'id length', len(x['id'])) for x in r])" "<RUN>/scim_user.json"
```
Put the real user name in place of `<USER>` inside the quotes. Expect `1 user(s) found` with an id of 32 characters (VERIFIED). 0 users: make the test user first.
3. USER has no value yet for OPTION, and note the SITE value:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
R="/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/userProfileOptionValues" --query onlyData=true --query limit=500 --query fields=UserName,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/user_before.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/siteProfileOptionValues" --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_before.json"
python -I -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); print('hasMore', a.get('hasMore'), 'user values n =', a['count']); print('USER value exists: STOP' if any(i['UserName']==sys.argv[3] for i in a['items']) else 'USER has no value: OK'); print('SITE', [i['ProfileOptionValue'] for i in b['items']])" "<RUN>/user_before.json" "<RUN>/site_before.json" <USER>
```
Expect (VERIFIED): `hasMore False user values n = <n>`, `USER has no value: OK` (a value would make the import an update: pick another test user), `SITE ['N']`. Other users' names are never printed.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJC_ALLOW_UPDATE_OF_ACCTS_PROJECT_DISTRIBUTIONS_PROFILE_OPT --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect (VERIFIED): `ZIP written`; the 3 CSV files (+ the metadata XML). Never-loaded option: **0 rows** each. Option that any earlier import touched: **1 option row, 1 value row (the SITE value) and 3 level rows** (USER values never show). Both are normal and both work: Step 2 copies the option row from the export when it is there, else builds it from REST.

## Step 2. Build the package (offline)
The SCIM id is read into a shell variable inside the same call and never printed:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
USERID=$(python -I -c "import json,sys; print(json.load(open(sys.argv[1]))['Resources'][0]['id'])" "<RUN>/scim_user.json")
python -I "<GAPS>/project-financial-management/scripts/profile_value_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --option <OPTION> --option-json "<RUN>/option.json" --levels-json "<RUN>/levels.json" --level USER --level-value "$USERID" --value <VALUE> 2>&1 | sed "s/$USERID/<USERID>/"
```
Expect (VERIFIED): either `parent row of <OPTION> taken from --option-json (REST read)` (empty export) or `parent row of <OPTION> copied unchanged from the export` (export already holds the option row), then `FND_APP_PROFILE_OPTION.csv: 1 row (parent)`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv: 0 row(s)`, `FND_APP_PROFILE_VALUE.csv: 1 row(s) USER <USERID> = <VALUE>`, `ZIP: <path>`.

## Step 3. Import
Approval: a person must approve the environment, the task, OPTION, USER and VALUE before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJC_ALLOW_UPDATE_OF_ACCTS_PROJECT_DISTRIBUTIONS_PROFILE_OPT --task-name "Allow Account Updates on Project-Related Distributions" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED), word for word: `Business object: Application Profile Value. Status: Completed successfully`, `A total of 2 rows were processed. 0 rows of them failed` (option row + value row), `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (REST)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
R="/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/userProfileOptionValues" --query onlyData=true --query limit=500 --query fields=UserName,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/user_after.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/siteProfileOptionValues" --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_after.json"
python -I -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); c=json.load(open(sys.argv[4])); print('USER', [(i['UserName'], i['ProfileOptionValue']) for i in a['items'] if i['UserName']==sys.argv[3]]); print('user values before', c['count'], 'after', a['count']); print('SITE', [i['ProfileOptionValue'] for i in b['items']])" "<RUN>/user_after.json" "<RUN>/site_after.json" <USER> "<RUN>/user_before.json"
```
PASS (VERIFIED) = `USER [('<USER>', '<VALUE>')]`, user values before n, after n+1, SITE the same as before (`['N']`).

## Rules and limits
1. USER level only, own test user only. Never set a SITE value and never a real person's value.
2. If USER already has a value, stop (a second import would update it).
3. The Step 2 `sed` only masks the id in the printed output. The test value stays (no delete by CSV); the test user does not sign in, so nobody sees a change.
4. Tested on one environment, release 26D, option PJC_ALLOW_ACCOUNT_OVERRIDE.

## Worked example (VERIFIED, 2026-12-05). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | `PJC_ALLOW_ACCOUNT_OVERRIDE` app 10036, USER enabled and updatable; a test user (32-character SCIM id); user values n = 0; SITE ['N'] |
| Export before | 3 files, 0 rows on a never-loaded option (1 / 1 / 3 rows after an earlier import) |
| Build | parent row from REST (or copied from the export); value USER = Y |
| Import | ProcessId 100004744549325: 2 rows processed, 0 failed |
| REST after | user values n -> n+1 (ours 0 -> 1), the test user = Y; SITE ['N'] unchanged |
