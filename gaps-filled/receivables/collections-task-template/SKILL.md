---
skill_id: "gosaas.gap-fills.receivables.collections-task-template"
name: "Manage Collections Task Template: add one new inactive task template by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new INACTIVE task template (header) through the task's FSM CSV import and reads it back by export and REST activityTemplates. Task rows (ORA_ACTIVITY) sent in the same file are dropped by Oracle without a message (VERIFIED), so this skill makes the template header only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 10, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Advanced Collections)"
task_code: "ORA_IEX_MANAGE_COLLECTIONS_TASK_TEMPLATE"
task_name: "Manage Collections Task Template"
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
  - "One CSV import that adds one task template header. A test loads it inactive (ActiveFlag N), so no page offers it. There is no delete by CSV: plan as if the record stays."
---

# Manage Collections Task Template (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
A task template is a named set of tasks (calls, follow-ups) that can be created together on a record. The package (VERIFIED) has 2 CSVs: `ZMM_TASK_TEMPLATE.csv` (the template header, key `TemplateName`) and `ORA_ACTIVITY.csv` (its tasks, linked by `ZMM_TASK_TEMPLATE.TemplateName`). VERIFIED: the export was empty before the first load; after it, the export lists the new header. The same object is readable by REST `/crmRestApi/resources/11.13.18.05/activityTemplates` (child `Activity`).

**Limit (VERIFIED):** task rows in `ORA_ACTIVITY.csv` were dropped without any message in two loads (lead time 0 and 1; the log counts only the header), and a REST POST of a task to the template was refused (`You must enter a positive number`). So this skill creates the **header only**. Add tasks on the Manage Collections Task Template page (GUESS) until a working task row is known.

Header values (VERIFIED accepted and stored):
| Column | Value |
|---|---|
| `TemplateName` | new name |
| `SourceObjectCode` and `SourceObjectCd` | `SALES_PARTY` (Customer; lookup `ZMM_ACTIVITY_SOURCE_CD`; the template is listed by THIS task's export) |
| `SetId` | `0` (common set) |
| `ConflictId` | `0` (required: empty gives `JBO-27014: Attribute ConflictId in ActivityTemplateSetEO is required`) |
| `ActiveFlag` | `N` for a test |
| `TemplateFlag` | `Y` |
| `TemplateDescription` | free text |
`SubTypeCode` stays empty (lookup `ZMM_TASK_TEMPLATE_SUBTYPE_CD` has only `ASSESSMENT`).

Use it to add a template. Do not use it to change an existing one (a row with an existing name would update it).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
NAME   = new template name = PREFIX + short name, not in the export
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts and `rest_call.py`: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML, FSCR's `.out` files or FSCR's output file names: they hold the environment name and a user name.
- If an export makes no ZIP (dropped connection, `WinError 10060`), run it again into a NEW folder and use that folder name in every later command.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_TASK_TEMPLATE --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob,io,csv; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP count', len(z)); R=list(csv.DictReader(io.TextIOWrapper(zipfile.ZipFile(z[0]).open('ZMM_TASK_TEMPLATE.csv'),encoding='utf-8-sig'))) if z else []; print(len(R),'templates'); print('NAME used:', any(r['TemplateName']==sys.argv[2] for r in R))" "<RUN>/exp1" <NAME>
```
Expect `ZIP count 1` and `NAME used: False`. VERIFIED: 0 templates on the first run; later runs list earlier test templates (0 or more is normal: the one check is `NAME used: False`).

## Step 2. Build (offline)
Write `<RUN>/rows.json`:
```json
{"ZMM_TASK_TEMPLATE.csv": [{"TemplateName": "<NAME>", "SourceObjectCode": "SALES_PARTY", "SourceObjectCd": "SALES_PARTY", "TemplateDescription": "<PREFIX> test task template", "SetId": "0", "ActiveFlag": "N", "TemplateFlag": "Y", "ConflictId": "0"}]}
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success (VERIFIED): `wrote new.zip {'ZMM_TASK_TEMPLATE.csv': 1}`. Do not add `ORA_ACTIVITY.csv` rows: they are dropped (see Limit).

## Step 3. Import ONCE
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_TASK_TEMPLATE --task-name "Manage Collections Task Template" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Task Template. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.
- `JBO-27014 ... ConflictId ... is required` = `ConflictId` missing; nothing is created (VERIFIED by export).
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped; the import still runs. **Never import again.** Wait 2 minutes, then do Step 4.

## Step 4. Read back
Export again (Step 1's first line with `exp1` replaced by `exp2` everywhere, also in the `.out` name; check the ZIP like Step 1), then:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX>
python -B "<H>/rest_call.py" "<FSCR>" /crmRestApi/resources/11.13.18.05/activityTemplates --query "q=TemplateName='<NAME>'" --query onlyData=true --no-open-browser --output at.json > at.log 2>&1
python -I -c "import json; d=json.load(open('at.json',encoding='utf-8')); print(d['count'], [(i['TemplateName'],i['SourceObjectCode'],i['ActiveFlag']) for i in d['items']])"
```
Pass (VERIFIED) = `ZMM_TASK_TEMPLATE.csv: ... added 1, removed or changed 0`, `RESULT: only prefix rows added, nothing removed or changed`, and REST `1 [('<NAME>', 'SALES_PARTY', False)]`.

## Rules and limits
1. A test loads `ActiveFlag N` only.
2. New names only. There is no delete by CSV.
3. Header only: task rows are dropped (VERIFIED twice); REST POST of a task to the template refused with `You must enter a positive number` (VERIFIED with lead time 0). Other source objects are GUESS. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Try | Result |
|---|---|
| 1 `GAPFILL_AB_AR10_TT1` without ConflictId | refused JBO-27014 ConflictId (ProcessId 100004743594874); export: nothing created |
| 2 `GAPFILL_AB_AR10_TT2` with ConflictId 0 (+ one task row, lead time 0) | header PASS (ProcessId 100004743592460): export 0 -> 1 template, REST count 1; task row dropped |
| 3 REST POST task to TT2 | refused HTTP 400 `You must enter a positive number`; nothing created |
| 4 `GAPFILL_AB_AR10_TT3` (task row, lead time 1) | header PASS (ProcessId 100004744564218), export 1 -> 2; task row dropped again |
