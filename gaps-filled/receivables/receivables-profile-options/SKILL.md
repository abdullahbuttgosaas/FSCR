---
skill_id: "gosaas.gap-fills.receivables.receivables-profile-options"
name: "Manage Receivables Profile Options: add a new Receivables profile option (no value) by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new profile option definition of the Receivables application (222) with its 3 levels and NO value through the task's FSM CSV import. Read back by REST profileOptions and an export compare. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 12, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_RECEIVABLES_PROFILE_OPTIONS"
task_name: "Manage Receivables Profile Options"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (profile_option_rows.py, build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts (rest_call.py, read_import_log.py)"
side_effects:
  - "One CSV import that adds one profile option definition (3 level rows). No value is set at any level, and no program reads a new option, so nothing behaves differently. There is no delete by CSV: plan as if the record stays."
---

# Manage Receivables Profile Options (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
This task lists the profile options of the Receivables application (id 222): settings that can be set at SITE (everyone), PRODUCT or USER level. The package (VERIFIED) has 3 CSVs:
| File | What |
|---|---|
| `FND_APP_PROFILE_OPTION.csv` (13 columns) | the option: `ProfileOptionName, ApplicationId, ModuleId, Description, SqlValidation, StartDateActive, EndDateActive, UserProfileOptionName` + audit |
| `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv` (10) | one row per level (PRODUCT, SITE, USER): `UpdateableFlag, EnabledFlag` |
| `FND_APP_PROFILE_VALUE.csv` (10) | values per level (not used here) |
The task export lists only options whose `ModuleId` belongs to this task, so the module id decides whether the new option shows up here.

Use it to add a new option definition. Do **not** use it to set or change a value of a seeded option: a SITE value changes the setting for everyone (not covered; needs the owner's written approval). For a USER value on a test user see the gap skill `manage-cash-management-profile-options` (Cash Management module).

## Placeholders
```text
FSCR      = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS      = the gaps-filled folder
S         = <GAPS>/receivables/scripts
H         = <GAPS>/revenue-management/scripts
RUN       = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX    = your test prefix, e.g. GAPFILL_XX_
NAME      = new option code (also its display name) = PREFIX + short name, capitals, digits and _ only
MODULE_ID = see Step 2
TODAY     = today as yyyy/mm/dd
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`, never `$PWD`). Shell variables do not survive between tool calls.
- FSCR scripts: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML, FSCR's `.out` files or FSCR's output file names: they hold the environment name and a user name.
- If an export makes no ZIP (dropped connection, `WinError 10060`), run it again into a NEW folder and use that folder name in every later command.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Prerequisites
None (the option is new and has no value).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "AR_MANAGE_RECEIVABLES_PROFILE_OPTIONS" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP count', len(z)); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/exp1"
```
Expect `ZIP count 1`; any number of options before is fine. Before (VERIFIED, first run): 3 options (seeded), 9 levels, 1 SITE value; later runs also list earlier test options.

## Step 2. Module id (VERIFIED)
MODULE_ID: copy a `ModuleId` from `FND_APP_PROFILE_OPTION.csv` in your export. VERIFIED: the export lists 2 different module ids for application 222 (the seeded options use both); use the one of the seeded option `AR_USE_INV_ACCT_FOR_CM_FLAG` (VERIFIED twice: the new option then shows in this task's export). The other id is GUESS (not tried).

```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import csv,sys; print(sorted({(r['ApplicationId'], r['ModuleId']) for r in csv.DictReader(open(sys.argv[1]+'/FND_APP_PROFILE_OPTION.csv',encoding='utf-8-sig'))}))" "<RUN>/exp1/unz"
```
Expect 1 or 2 pairs `('222', '<32 characters>')`. To print only the id named above:
```bash
python -I -c "import csv,sys; print([r['ModuleId'] for r in csv.DictReader(open(sys.argv[1]+'/FND_APP_PROFILE_OPTION.csv',encoding='utf-8-sig')) if r['ProfileOptionName']=='AR_USE_INV_ACCT_FOR_CM_FLAG'])" "<RUN>/exp1/unz"
```
That id is MODULE_ID.

## Step 3. Build (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/profile_option_rows.py" exp1/unz 222 <MODULE_ID> <NAME> <PREFIX> <TODAY> rows.json
python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success (VERIFIED): `options before N; wrote rows.json (1 option, 3 levels, 0 values)` and `wrote new.zip {'FND_APP_PROFILE_OPTION.csv': 1, 'ORA_FND_APP_PROFILE_OPTION_LEVEL.csv': 3}`. The helper stops if NAME does not start with PREFIX, already exists, or MODULE_ID is not 32 characters. Levels written: PRODUCT off, SITE enabled and updatable, USER off.

## Step 4. Import ONCE
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "AR_MANAGE_RECEIVABLES_PROFILE_OPTIONS" --task-name "Manage Receivables Profile Options" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Application Profile Value. Status: Completed successfully`, `A total of 4 rows were processed. 0 rows of them failed` (1 option + 3 levels), `Total Objects Failed: 0`, `IMPORT: PASS`.
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped; the import still runs. **Never import again.** Wait 2 minutes, then do Step 5.

## Step 5. Read back two ways
Run it only after Step 4 printed `IMPORT: PASS` (or 2 minutes after a dropped connection).
**A. REST:**
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/profileOptions --query "q=ProfileOptionName='<NAME>'" --query "fields=ProfileOptionName,ApplicationId,UserProfileOptionName,StartDateActive" --output rb.json > rb.log 2>&1
python -I -c "import json; d=json.load(open('rb.json')); it=d.get('items') or d.get('body',{}).get('items',[]); print(len(it), [(r['ProfileOptionName'], r['ApplicationId']) for r in it])"
```
Pass (VERIFIED): `1 [('<NAME>', 222)]`.

**B. Export compare:** run the Step 1 commands again with `exp1` replaced by `exp2` (also the `.out` name; if no ZIP, use `exp3` and put it in place of `exp2` below), then
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX> | cut -c1-250
```
Only the `added` and `removed or changed` numbers matter (before/after counts grow with earlier tests; the files may print in another order). Pass (VERIFIED): `FND_APP_PROFILE_OPTION.csv: ... added 1, removed or changed 0`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv: ... added 3, removed or changed 0`, `FND_APP_PROFILE_VALUE.csv: ... added 0, removed or changed 0`, `RESULT: only prefix rows added, nothing removed or changed`.

## Rules and limits
1. New option names only; never send a seeded option (the import would update it). No delete by CSV.
2. No value at any level in a test. A SqlValidation (list of values) is GUESS (not tested).
3. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Before | 3 options (seeded), 9 levels, 1 SITE value |
| Import | `GAPFILL_AB_AR12_PO1` (application 222): ProcessId 100004743596159; 4 rows, 0 failed |
| Read back | REST 1 row; export options 3 -> 4, levels 9 -> 12, values 1 -> 1 (unchanged); RESULT: only prefix rows added: PASS |
