---
skill_id: "gosaas.gap-fills.receivables.collections-task-standard-lookups"
name: "Manage Collections Task Standard Lookups: add a new lookup type with one disabled code by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new user lookup type owned by the Advanced Collections application, with ONE disabled code, through the task's FSM CSV import; the module id is read live by REST. Read back by REST standardLookups (the task's export never lists new types). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 10, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Advanced Collections)"
task_code: "IEX_MANAGE_COLLECTIONS_TASK_STANDARD_LOOKUPS"
task_name: "Manage Collections Task Standard Lookups"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts (read_import_log.py, rest_call.py)"
side_effects:
  - "One CSV import that adds a new lookup type and one code. A test loads the code disabled (EnabledFlag N); the type is new and nobody uses it. There is no delete by CSV: plan as if the records stay."
---

# Manage Collections Task Standard Lookups (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
The task maintains lookups (lists of codes) of Advanced Collections. The package (VERIFIED) has 4 CSVs: `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv` (+ `_TRANSLATION`) and `FUN_APP_GENERIC_LOOKUP.csv` (+ `_TRANSLATION`). VERIFIED: the export (scope: module key `IEX`) had 0 rows in all four files before AND after our loads, so **the export is not the read-back**: REST `standardLookups` is (the same is true for the tested Receivables Lookups gap skill).

A new lookup type needs a `ModuleId` (empty: `JBO-27014: Attribute ModuleId in LookupTypeEO is required`; `ModuleKey IEX` + `ModuleType APPLICATION` does NOT fill it, VERIFIED). No Collections lookup type is visible by REST, so the module id is read from the Collections flexfield `IEX_BANKRUPTCIES_FLEX` (REST `descriptiveFlexfields`, application 695): it is the only Collections flexfield with an application-level module id, the same kind of id that Receivables lookups carry (VERIFIED by comparing AR). GUESS: that this id is the exact module the Collections lookup pages filter on; the load and the REST read-back with it are VERIFIED.

Use it to add a new lookup type with codes. Do not use it to change a seeded type (sending a seeded type changes it).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
TYPE   = new lookup type = PREFIX + short name, upper case, at most 30 characters, not existing yet
CODE   = the new code, e.g. C1
DATE   = start date as YYYY-MM-DD (Git Bash: date +%Y-%m-%d)
MOD    = the module id read in Prerequisite 1 (never typed from this page)
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts and `rest_call.py`: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML or FSCR's `.out` files whole: they hold the environment name and a user name. Never copy FSCR's output file names (they start with the environment name).
- If an export makes no ZIP (dropped connection, `WinError 10060`), run it again into a NEW folder and use that folder in every later command.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Prerequisites (read only)
1. Read MOD live and save it in a file:
   ```bash
   export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
   cd "<RUN>"; python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='IEX_BANKRUPTCIES_FLEX'" --query onlyData=true --query fields=DescriptiveFlexfieldCode,ApplicationId,ModuleId --no-open-browser --output mod.json > mod.log 2>&1; echo "rc=$?"
   python -I -c "import json; i=json.load(open('mod.json',encoding='utf-8'))['items']; print(len(i), i[0]['ApplicationId']); open('mod.txt','w').write(i[0]['ModuleId'])"
   ```
   Expect `1 695` (VERIFIED). MOD is now in `<RUN>/mod.txt`. (The other Collections flexfields carry component-level ids such as the one of `IEX_PROMISE_DETAILS`: a type loaded with that id was accepted too, VERIFIED, but it is not an application-level id; do not use it.)
2. Check TYPE is new (count must be 0):
   ```bash
   export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
   cd "<RUN>"; python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='<TYPE>'" --query onlyData=true --no-open-browser --output before.json > before.log 2>&1
   python -I -c "import json; print('count', json.load(open('before.json',encoding='utf-8'))['count'])"
   ```

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IEX_MANAGE_COLLECTIONS_TASK_STANDARD_LOOKUPS --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
ls "<RUN>"/exp1/*.zip 2>/dev/null | wc -l
```
It must print `1` (else run again into a new folder). Print only the count: the ZIP's name starts with the environment name. VERIFIED: 4 CSVs, 0 rows each. The build step needs this ZIP (headers and metadata).

## Step 2. Build (offline)
Write `<RUN>/rows.json` (MOD from `mod.txt`; the code is disabled):
```json
{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv": [{"LookupType": "<TYPE>", "ViewApplicationId": "0", "CustomizationLevel": "U", "Meaning": "<TYPE> test type", "Description": "<PREFIX> test lookup type", "ModuleId": "<MOD>", "ChangeSinceLastRefresh": "N", "RestAccessSecured": "N"}],
 "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv": [{"ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.LookupType": "<TYPE>", "ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.ViewApplicationId": "0", "LookupType": "<TYPE>", "ViewApplicationId": "0", "Meaning": "<TYPE> test type", "Description": "<PREFIX> test lookup type", "Language": "US", "SourceLang": "US", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP.csv": [{"LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "0", "SetCode": "COMMON", "Meaning": "<TYPE> test code", "Description": "<PREFIX> test code", "EnabledFlag": "N", "StartDateActive": "<DATE>", "ChangeSinceLastRefresh": "N"}],
 "FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv": [{"FUN_APP_GENERIC_LOOKUP.LookupType": "<TYPE>", "FUN_APP_GENERIC_LOOKUP.LookupCode": "<CODE>", "FUN_APP_GENERIC_LOOKUP.ViewApplicationId": "0", "FUN_APP_GENERIC_LOOKUP.SetCode": "COMMON", "LookupType": "<TYPE>", "LookupCode": "<CODE>", "ViewApplicationId": "0", "Meaning": "<TYPE> test code", "Description": "<PREFIX> test code", "Language": "US", "SourceLang": "US", "ChangeSinceLastRefresh": "N"}]}
```
To fill MOD and DATE without typing them, write the file with your placeholders replaced except `<MOD>` and `<DATE>`, then run:
`cd "<RUN>"; python -I -c "import datetime; t=open('rows.json',encoding='utf-8').read().replace('<MOD>',open('mod.txt').read()).replace('<DATE>',datetime.date.today().isoformat()); open('rows.json','w',encoding='utf-8').write(t)"`
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success (VERIFIED): `wrote new.zip` with 1 row in each of the 4 CSVs.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task and TYPE before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code IEX_MANAGE_COLLECTIONS_TASK_STANDARD_LOOKUPS --task-name "Manage Collections Task Standard Lookups" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Financials Generic Lookup. Status: Completed successfully`, `1 rows were processed. 0 rows of them failed`, `IMPORT: PASS` (an `In progress` line before it is normal).
- `JBO-27014: Attribute ModuleId in LookupTypeEO is required` = MOD missing from the row. Nothing is created (VERIFIED by REST).
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped; the import still runs. **Never import again.** Wait 2 minutes and do Step 4.

## Step 4. Read back (REST)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='<TYPE>'" --query onlyData=true --query fields=LookupType,ModuleId,Meaning --no-open-browser --output after.json > after.log 2>&1
python -I -c "import json; i=json.load(open('after.json',encoding='utf-8'))['items']; m=open('mod.txt').read(); print(len(i), [x['LookupType'] for x in i], 'module ok' if i and i[0]['ModuleId']==m else 'MODULE DIFFERS')"
python -B "<H>/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>/child/lookupCodes" --query onlyData=true --query fields=LookupCode,EnabledFlag --no-open-browser --output codes.json > codes.log 2>&1
python -I -c "import json; print(json.load(open('codes.json',encoding='utf-8'))['items'])"
```
Pass (VERIFIED) = `1 ['<TYPE>'] module ok` and `[{'LookupCode': '<CODE>', 'EnabledFlag': 'N'}]`.
Optional: a second export of the task shows 0 rows again and `removed or changed 0` in `python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip` (VERIFIED: the export never lists the new type; `no rows were added` / `RESULT: CHECK FAILED` is expected and is NOT the pass test).

## Rules and limits
1. A test loads the code with `EnabledFlag N` and a NEW type only. Never send a seeded type.
2. There is no delete by CSV.
3. GUESS: that the Collections lookup pages list a type with this module id; the REST read-back is VERIFIED.
4. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Try | Row | Result |
|---|---|---|
| 1 | `GAPFILL_AB_AR10_TL1`, ModuleKey IEX, no ModuleId | refused `JBO-27014 ModuleId required` (ProcessId 100004743592390); REST: nothing created |
| 2 | `GAPFILL_AB_AR10_TL2`, ModuleId of `IEX_PROMISE_DETAILS` (component id) | accepted (ProcessId 100004744562927), REST count 1; not used further (component id) |
| 3 | `GAPFILL_AB_AR10_TL3`, ModuleId of `IEX_BANKRUPTCIES_FLEX`, code C1 disabled | PASS: ProcessId 100004744564188; REST type count 1, module ok, code C1 EnabledFlag N |
