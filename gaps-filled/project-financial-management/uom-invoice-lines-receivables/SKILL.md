---
skill_id: "gosaas.gap-fills.project-financial-management.uom-invoice-lines-receivables"
name: "Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables (GoSaaS gap fill)"
description: "Test-and-restore the SITE value of the profile option PJB_AR_INVOICE_UOM (task Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables) through FSCR's setup-task CSV import: change it, prove it by REST, put the old value back at once and prove that too. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 9, 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJB_UOM_USE_PJT_INVOICE_LINES_RECEIVABLES_PROFILE_OPT"
task_name: "Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables"
offering: "Financials (Project Financial Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "One CSV import changes the shared SITE value for a few seconds, a second CSV import puts the old value back; REST reads before, during and after. No other record is touched."
---

# Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
**Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables** is the setup task that sets the profile option `PJB_AR_INVOICE_UOM` (Project Financial Management, application id 10035, VERIFIED by REST). The option is set at the **SITE** level (one value for everyone); the PRODUCT and USER levels are not enabled and not updatable (VERIFIED by REST).
The task export is **empty** (3 files, header row only) until a value has been imported for the option; after any earlier import it lists the option row, its SITE value row and 3 level rows (VERIFIED). Either way the current value is read by REST. Because the SITE value is shared by every user, this skill is a **test-and-restore**: it changes the value, proves the change by REST, puts the old value back at once and proves that too. In our test the value was different for about a minute (one import cycle).
Value to set: a unit of measure code that exists. Check it first by REST: `GET /fscmRestApi/resources/11.13.18.05/unitsOfMeasure?q=UOMCode=<CODE>&fields=UOMCode&onlyData=true` must return one row (VERIFIED for BX); the option's own list is INV_UNITS_OF_MEASURE_VL.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management\scripts\ (rest_call.py, read_import_log.py, profile_value_package.py)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
           Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
OPTION   = PJB_AR_INVOICE_UOM
ORIGINAL = the SITE value the option has now (read in Step 2; ours was EA). It is written back in Step 5.
NEWVALUE = a different valid value (ours: BX). It must differ from ORIGINAL.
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
- No ProcessId line after an error: **do not import again**; read the value back by REST first (the same reads as in the skill, but write them to NEW file names such as `site_check.json` so `site_before.json` and `option.json` are not overwritten); only an unchanged value proves nothing was loaded. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code PJB_UOM_USE_PJT_INVOICE_LINES_RECEIVABLES_PROFILE_OPT --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/<result folder>/recovered_process_log.txt"` (a file path, not a folder; create the folder first) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead. FSCR's listener uses port 8765.
- Never print tokens, the server address or user names.

## Approval
A person must approve the environment, the task, OPTION, ORIGINAL and NEWVALUE before Step 4: the SITE value is shared and is changed for a short time. The restore (Step 5) is part of the same approval; never leave the value changed.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJB_UOM_USE_PJT_INVOICE_LINES_RECEIVABLES_PROFILE_OPT --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect (VERIFIED): `ZIP written`; `FND_APP_PROFILE_OPTION.csv`, `FND_APP_PROFILE_VALUE.csv`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv` (+ the metadata XML). Never-loaded option: **0 rows** each. Option that any earlier import (a colleague's test, this skill run before) touched: **1 option row, 1 value row (the SITE value) and 3 level rows**. Both are normal and both work: Step 3 copies the option row from the export when it is there, else builds it from REST.

## Step 2. Read the option, its levels and the current SITE value (REST, read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
R="/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/option.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/profileOptionLevels" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/levels.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R" --query onlyData=true --query expand=all --no-open-browser --timeout 90 --output "<RUN>/option_full_before.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/siteProfileOptionValues" --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_before.json"
python -I -c "import json,sys; o=json.load(open(sys.argv[1])); l=json.load(open(sys.argv[2])); s=json.load(open(sys.argv[3])); print(o['ProfileOptionName'],'app',o['ApplicationId']); print([(i['LevelName'],'enabled',i['EnabledFlag'],'updatable',i['UpdateableFlag']) for i in l['items']]); print('SITE values',[(i['LevelValue'],i['ProfileOptionValue']) for i in s['items']])" "<RUN>/option.json" "<RUN>/levels.json" "<RUN>/site_before.json"
```
Expect (VERIFIED): `PJB_AR_INVOICE_UOM app 10035`, levels `PRODUCT enabled N updatable N`, `SITE enabled Y updatable Y`, `USER enabled N updatable N`, and exactly one SITE value: `[('SITE', 'EA')]`. Write that value down: it is ORIGINAL. Not exactly one SITE value (none, or more): stop (GUESS: a missing value would need a delete to restore, which the CSV cannot do).

## Step 3. Build both packages (offline), BEFORE any change
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
for V in "change:<NEWVALUE>" "restore:<ORIGINAL>"; do
python -I "<GAPS>/project-financial-management/scripts/profile_value_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/${V%%:*}.zip" \
  --option <OPTION> --option-json "<RUN>/option.json" --levels-json "<RUN>/levels.json" --level SITE --level-value SITE --value "${V#*:}"
done
```
Expect (VERIFIED), once per package (so twice): either `parent row of <OPTION> taken from --option-json (REST read)` (empty export) or `parent row of <OPTION> copied unchanged from the export` (export already holds the option row), then `FND_APP_PROFILE_OPTION.csv: 1 row (parent)`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv: 0 row(s)`, `FND_APP_PROFILE_VALUE.csv: 1 row(s) SITE SITE = <value>`, `ZIP: <path>`. The builder STOPs if the SITE level is not enabled and updatable. The option row goes in unchanged (from the export, or with the values REST shows when the export is empty); it is only the parent of the value row. Replace the placeholders inside the quotes of the `for V in` line: the change package takes NEWVALUE and the restore package takes ORIGINAL (ours: `"change:BX" "restore:EA"`).

## Step 4. Import the CHANGE
From the moment this import starts the shared value is changed: run Step 5 as soon as this Step 4 call has returned: never send Step 4 and Step 5 as parallel tool calls (Step 5 must start only after the change import has finished and its REST read is printed); chaining Step 5 after Step 4 in one Bash call is fine.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJB_UOM_USE_PJT_INVOICE_LINES_RECEIVABLES_PROFILE_OPT --task-name "Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables" \
  --zip-file "<RUN>/payload/change.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_change" > "<RUN>/import_change.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import_change.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_change"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>/child/siteProfileOptionValues" --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_changed.json"
python -I -c "import json,sys; print('SITE now',[(i['LevelValue'],i['ProfileOptionValue']) for i in json.load(open(sys.argv[1]))['items']])" "<RUN>/site_changed.json"
```
Keep the ProcessId. Success (VERIFIED), word for word: `Business object: Application Profile Value. Status: Completed successfully`, `A total of 2 rows were processed. 0 rows of them failed` (the option row + the value row), `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`, and `SITE now [('SITE', '<NEWVALUE>')]`. The import log counts only the top object, so the REST value is the proof. Go on to Step 5 as soon as the read above is printed, even if the import log shows FAIL but the value changed; skip Step 5 only when the read shows the value is still ORIGINAL (then diagnose).

## Step 5. Import the RESTORE at once, then prove it
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJB_UOM_USE_PJT_INVOICE_LINES_RECEIVABLES_PROFILE_OPT --task-name "Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables" \
  --zip-file "<RUN>/payload/restore.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_restore" > "<RUN>/import_restore.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import_restore.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_restore"
R="/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/siteProfileOptionValues" --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_after.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R" --query onlyData=true --query expand=all --no-open-browser --timeout 90 --output "<RUN>/option_full_after.json"
python -I - "<RUN>" <<'PYEOF'
import json,sys
r=sys.argv[1]
v=lambda f:[i['ProfileOptionValue'] for i in json.load(open(f'{r}/{f}'))['items']]
print('before',v('site_before.json'),'changed',v('site_changed.json'),'after',v('site_after.json'))
def clean(f):
    def walk(x):
        if isinstance(x,dict): return {k:walk(y) for k,y in x.items() if k not in('LastUpdateDate','LastUpdatedBy','CreatedBy','CreationDate','LastUpdateLogin','links')}
        if isinstance(x,list): return [walk(y) for y in x]
        return x
    return walk(json.load(open(f'{r}/{f}')))
print('option row, levels and values identical to before (audit columns ignored):', clean('option_full_before.json')==clean('option_full_after.json'))
print('SITE value back to the original:', v('site_after.json')==v('site_before.json'))
PYEOF
```
PASS (VERIFIED) = restore `IMPORT: PASS`, `SITE value back to the original: True` and `identical to before ... True`. Repeat the restore import from `restore.zip` until the value is back; **never leave the value changed**.

## Step 6. Export after (optional proof)
Run Step 1's export again into `<RUN>/export_after`. Expect (VERIFIED): `ZIP written`; the export now lists the option row, its 3 level rows and the SITE value row equal to ORIGINAL (only the SITE value shows, never USER values).

## Rules and limits
1. SITE test-and-restore only: change, prove, restore, prove, in one sitting. If the restore cannot run (sign-in expired), sign in again first and run it at once.
2. The CSV has no delete: do not use this skill for an option that has no SITE value yet (a first value could not be removed again, GUESS).
3. The builder leaves the audit columns empty when it builds the option row from REST; a row copied from the export keeps its audit values (accepted by Oracle, VERIFIED).
4. Tested on one environment, release 26D, option PJB_AR_INVOICE_UOM. Whether the new value changes the behaviour of Project Financial Management screens or processes was not tested (the value was live for about a minute).

## Worked example (VERIFIED, 2026-12-05). Do not reuse these values.
| Step | Result |
|---|---|
| Step 1 export | 3 files; 0 rows each on a never-loaded option (1 / 1 / 3 rows after an earlier import) |
| Step 2 | option `PJB_AR_INVOICE_UOM` app 10035; SITE enabled and updatable; one SITE value `EA` |
| Step 4 CHANGE to `BX` | ProcessId 100004744549495: 2 rows processed, 0 failed; REST SITE = BX |
| Step 5 RESTORE to `EA` | ProcessId 100004744547224: 2 rows processed, 0 failed; REST SITE = EA; option row, levels and values identical |
