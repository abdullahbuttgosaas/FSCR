"""GoSaaS generator (offline). PFM sitting 9 (2026-12-05): writes the SKILL.md of the profile option tasks from one template.
Reads the own-test logs under the work folder for ProcessIds. Usage: python -I gen_s9_skills.py <GAPS dir> <WORK dir> [version]"""
import re
import sys
from pathlib import Path

GAPS, WORK = Path(sys.argv[1]), Path(sys.argv[2])
VER = sys.argv[3] if len(sys.argv) > 3 else "1.0.0"
MOD = GAPS / "project-financial-management"

# folder, run-log folder, task_code, task_name, option, app, kind, orig, alt, value_help, short, batch
T = [
    ("allow-account-updates-project-distributions", "acct_override", "PJC_ALLOW_UPDATE_OF_ACCTS_PROJECT_DISTRIBUTIONS_PROFILE_OPT",
     "Allow Account Updates on Project-Related Distributions", "PJC_ALLOW_ACCOUNT_OVERRIDE", "10036", "USER", "N", "Y",
     "Y or N (lookup PJC_YES_NO)", "ACCT", 21),
    ("allow-zero-quantity-nonbillable-costs", "zero_qty", "ORA_PJC_ZERO_QTY_NONBILL_SETUP_TASK",
     "Allow Cost Transactions with Zero Quantity as Nonbillable", "PJC_ZERO_QTY_NONBILL", "10036", "SITE", "N", "Y",
     "Y or N (lookup PJC_YES_NO)", "ZQ", 21),
    ("allow-future-dated-people-project-members", "fde_as_pm", "PJF_ALLOW_FUTUREDATED_PEOPLE_PROJECT_MEMBERS_PROFILE_OPT",
     "Allow People with Future Effective Start Dates as Project Members", "PJF_ALLOW_FDE_AS_PM", "10037", "SITE", "Y", "N",
     "Y or N (lookup PJF_YES_NO)", "FD", 21),
    ("require-task-managers-project-members", "tm_proj_member", "PJF_TASK_MANAGERS_MUST_BE_PROJECT_MEMBERS_PROFILE_OPTION",
     "Require Task Managers to be Project Team Members", "PJF_TM_PROJ_MEMBER", "10037", "SITE", "N", "Y",
     "Y or N (lookup PJF_YES_NO)", "TM", 21),
    ("allocation-method-zero-basis-amounts", "alloc_zero", "PJC_PROJECT_ALLOCATION_METHOD_BASIS_AMOUNT_ZERO_PROFILE_OPT",
     "Specify Allocation Method for Zero-Basis Amounts", "PJC_ALLOC_METH_BASIS_ZERO", "10036", "SITE", "ERROR", "SPREAD_EVENLY",
     "a code of lookup PJC_ALLOC_METH_BAS_ZERO: ERROR (Report as exception) or SPREAD_EVENLY (Spread evenly), VERIFIED by REST", "ZB", 21),
    ("default-expenditure-item-date-supplier-costs", "def_ei_date", "PJC_DEF_EXPENDITURE_ITEM_DATE_FOR_SUPPLIER_CST_PROFILE_OPT",
     "Specify Default Expenditure Item Date for Supplier Cost Transactions", "PJC_DEFAULT_EI_DATE", "10036", "SITE", "POTRNSDT", "INVTRNSDT",
     "a code of lookup PJC_EI_DATE_DEFAULT: INVGLDT, INVSYSDT, INVTRNSDT, POTRNSDT (VERIFIED by REST)", "ED", 22),
    ("days-to-display-terminated-people", "term_days", "PJF_NUMBER_DAYS_AFTER_TERMINATION_DISP_EMP_PJTS_PROFILE_OPT",
     "Specify Number of Days to Display People with Terminated Assignments", "PJF_TERMINATED_EMPLOYEE_DAYS", "10037", "SITE", "0", "1",
     "a whole number of days (no value list: the option has no SQL validation, VERIFIED; 0 and 1 accepted)", "TD", 22),
    ("uom-invoice-lines-receivables", "ar_uom", "PJB_UOM_USE_PJT_INVOICE_LINES_RECEIVABLES_PROFILE_OPT",
     "Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables", "PJB_AR_INVOICE_UOM", "10035", "SITE", "EA", "BX",
     "a unit of measure code that exists. Check it first by REST: `GET /fscmRestApi/resources/11.13.18.05/unitsOfMeasure?q=UOMCode=<CODE>&fields=UOMCode&onlyData=true` must return one row (VERIFIED for BX); the option's own list is INV_UNITS_OF_MEASURE_VL", "UM", 22),
    ("derive-billable-status-from-work-type", "derive_bill", "PJC_DERIVE_BILLABLE_STATUS_OF_EXPENDITURE_ITEMS_FROM_WORK_TYPE",
     "Derive Billable Status of Expenditure Items from Work Type", "PJC_DERIVE_BILL_WORK_TYPE", "10036", "SITE", "N", "Y",
     "Y or N (lookup PJC_YES_NO)", "DB", 22),
    ("derive-work-type-expenditure-items", "derive_wt", "PJC_DERIVE_WORK_TYPE_FOR_PROJECT_EXPENDITURE_ITEMS",
     "Derive Work Type for Project Expenditure Items", "PJC_DERIVE_WORK_TYPE", "10036", "SITE", "N", "Y",
     "Y or N (lookup PJC_YES_NO)", "DW", 22),
]


def pids(run):
    out = {}
    for name in ("import_change", "import_restore", "import_result"):
        f = WORK / "own" / run / f"{name}.out"
        if not f.exists() and name == "import_result":
            f = WORK / "own" / run / "import.out"
        if f.exists():
            m = re.search(r"Started setup task CSV import process: (\d+)", f.read_text(encoding="utf-8", errors="replace"))
            if m:
                out[name] = m.group(1)
    return out


HEAD = """---
skill_id: "gosaas.gap-fills.project-financial-management.{folder}"
name: "{name} (GoSaaS gap fill)"
description: "{desc}"
origin: "GoSaaS gap fill, Project Financial Management sitting 9, 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "{task}"
task_name: "{name}"
offering: "Financials (Project Financial Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "{ver}"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
{dep}side_effects:
  - "{side}"
---

# {name} (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
"""

COMMON_SHELL = """## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<OPTION>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/<result folder>"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user).
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times).
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/<name>.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print the whole `.out` file).
- No ProcessId line after an error: **do not import again**; read the value back by REST first (the same reads as in the skill, but write them to NEW file names such as `site_check.json` so `site_before.json` and `option.json` are not overwritten); only an unchanged value proves nothing was loaded. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code {task} --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/<result folder>/recovered_process_log.txt"` (a file path, not a folder; create the folder first) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead. FSCR's listener uses port 8765.
- Never print tokens, the server address or user names.

"""

REST_HELPER = ('`rest_call.py` (copied from FSCR\'s REST client wrapper; shows Oracle\'s real error text) prints only `HTTP <status>` and a '
               '`Wrote <file> (<n> bytes)` line, never the server address or a token. All commands below use `{rest}` for it.')


def site_body(t):
    folder, run, task, name, opt, app, kind, orig, alt, vh, short, batch = t
    p = pids(run)
    return f"""**{name}** is the setup task that sets the profile option `{opt}` (Project Financial Management, application id {app}, VERIFIED by REST). The option is set at the **SITE** level (one value for everyone); the PRODUCT and USER levels are not enabled and not updatable (VERIFIED by REST).
The task export is **empty** (3 files, header row only) until a value has been imported for the option; after any earlier import it lists the option row, its SITE value row and 3 level rows (VERIFIED). Either way the current value is read by REST. Because the SITE value is shared by every user, this skill is a **test-and-restore**: it changes the value, proves the change by REST, puts the old value back at once and proves that too. In our test the value was different for about a minute (one import cycle).
Value to set: {vh}.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core\\, shared\\ and core\\auth\\fusionEnv.properties filled in). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management\\scripts\\ (rest_call.py, read_import_log.py, profile_value_package.py)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
           Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
OPTION   = {opt}
ORIGINAL = the SITE value the option has now (read in Step 2; ours was {orig}). It is written back in Step 5.
NEWVALUE = a different valid value (ours: {alt}). It must differ from ORIGINAL.
```
{REST_HELPER.format(rest="python -B <GAPS>/project-financial-management/scripts/rest_call.py <FSCR>")}

""" + COMMON_SHELL.replace("{task}", task) + f"""## Approval
A person must approve the environment, the task, OPTION, ORIGINAL and NEWVALUE before Step 4: the SITE value is shared and is changed for a short time. The restore (Step 5) is part of the same approval; never leave the value changed.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {task} --data \\
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \\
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
Expect (VERIFIED): `{opt} app {app}`, levels `PRODUCT enabled N updatable N`, `SITE enabled Y updatable Y`, `USER enabled N updatable N`, and exactly one SITE value: `[('SITE', '{orig}')]`. Write that value down: it is ORIGINAL. Not exactly one SITE value (none, or more): stop (GUESS: a missing value would need a delete to restore, which the CSV cannot do).

## Step 3. Build both packages (offline), BEFORE any change
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
for V in "change:<NEWVALUE>" "restore:<ORIGINAL>"; do
python -I "<GAPS>/project-financial-management/scripts/profile_value_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/${{V%%:*}}.zip" \\
  --option <OPTION> --option-json "<RUN>/option.json" --levels-json "<RUN>/levels.json" --level SITE --level-value SITE --value "${{V#*:}}"
done
```
Expect (VERIFIED), once per package (so twice): either `parent row of <OPTION> taken from --option-json (REST read)` (empty export) or `parent row of <OPTION> copied unchanged from the export` (export already holds the option row), then `FND_APP_PROFILE_OPTION.csv: 1 row (parent)`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv: 0 row(s)`, `FND_APP_PROFILE_VALUE.csv: 1 row(s) SITE SITE = <value>`, `ZIP: <path>`. The builder STOPs if the SITE level is not enabled and updatable. The option row goes in unchanged (from the export, or with the values REST shows when the export is empty); it is only the parent of the value row. Replace the placeholders inside the quotes of the `for V in` line: the change package takes NEWVALUE and the restore package takes ORIGINAL (ours: `\"change:{alt}\" \"restore:{orig}\"`).

## Step 4. Import the CHANGE
From the moment this import starts the shared value is changed: run Step 5 as soon as this Step 4 call has returned: never send Step 4 and Step 5 as parallel tool calls (Step 5 must start only after the change import has finished and its REST read is printed); chaining Step 5 after Step 4 in one Bash call is fine.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \\
  --task-code {task} --task-name "{name}" \\
  --zip-file "<RUN>/payload/change.zip" \\
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \\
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
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \\
  --task-code {task} --task-name "{name}" \\
  --zip-file "<RUN>/payload/restore.zip" \\
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/import_restore" > "<RUN>/import_restore.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import_restore.out"
python -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_restore"
R="/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/siteProfileOptionValues" --query onlyData=true --query fields=LevelValue,ProfileOptionValue --no-open-browser --timeout 90 --output "<RUN>/site_after.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R" --query onlyData=true --query expand=all --no-open-browser --timeout 90 --output "<RUN>/option_full_after.json"
python -I - "<RUN>" <<'PYEOF'
import json,sys
r=sys.argv[1]
v=lambda f:[i['ProfileOptionValue'] for i in json.load(open(f'{{r}}/{{f}}'))['items']]
print('before',v('site_before.json'),'changed',v('site_changed.json'),'after',v('site_after.json'))
def clean(f):
    def walk(x):
        if isinstance(x,dict): return {{k:walk(y) for k,y in x.items() if k not in('LastUpdateDate','LastUpdatedBy','CreatedBy','CreationDate','LastUpdateLogin','links')}}
        if isinstance(x,list): return [walk(y) for y in x]
        return x
    return walk(json.load(open(f'{{r}}/{{f}}')))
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
4. Tested on one environment, release 26D, option {opt}. Whether the new value changes the behaviour of Project Financial Management screens or processes was not tested (the value was live for about a minute).

## Worked example (VERIFIED, 2026-12-05). Do not reuse these values.
| Step | Result |
|---|---|
| Step 1 export | 3 files; 0 rows each on a never-loaded option (1 / 1 / 3 rows after an earlier import) |
| Step 2 | option `{opt}` app {app}; SITE enabled and updatable; one SITE value `{orig}` |
| Step 4 CHANGE to `{alt}` | ProcessId {p.get('import_change', 'n/a')}: 2 rows processed, 0 failed; REST SITE = {alt} |
| Step 5 RESTORE to `{orig}` | ProcessId {p.get('import_restore', 'n/a')}: 2 rows processed, 0 failed; REST SITE = {orig}; option row, levels and values identical |
"""


def user_body(t):
    folder, run, task, name, opt, app, kind, orig, alt, vh, short, batch = t
    p = pids(run)
    return f"""**{name}** is the setup task that sets the profile option `{opt}` (Project Financial Management, application id {app}, VERIFIED by REST). The SITE value is {orig} (VERIFIED). The SITE and **USER** levels are enabled and updatable (the PRODUCT level is not).
This skill sets **one USER-level value for one own test user** (a test user nobody signs in with). That changes only that user's setting. It never changes the SITE value (that would change everyone; not covered here).
Two facts decide the route (VERIFIED): the task export is **empty** (3 files, header row only) until a value has been imported for the option, so then the option row (the parent of the value row) is built from REST (after an earlier import the export lists the option row and the builder copies it unchanged); and the export never shows USER values, so the read-back is REST `profileOptions/<OPTION>/child/userProfileOptionValues`.
Value to set: {vh}.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\\, shared\\ and core\\auth\\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds project-financial-management\\scripts\\ (rest_call.py, read_import_log.py, profile_value_package.py)
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
OPTION = {opt}
USER   = a test user that nobody signs in with, your own (PREFIX name), e.g. made with the gap skill common-features/create-implementation-users (no roles needed). Never a real person.
VALUE  = the USER value ({vh}). We used {alt} (the SITE value is {orig}). Pick a value different from the SITE value, so the change is visible; the same value also loads, but then only the user-value count (n to n+1) proves it.
```
{REST_HELPER.format(rest="python -B <GAPS>/project-financial-management/scripts/rest_call.py <FSCR>")}

""" + COMMON_SHELL.replace("{task}", task) + f"""## Prerequisites
1. Read the option and its levels, and check USER is enabled and updatable:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
R="/fscmRestApi/resources/11.13.18.05/profileOptions/<OPTION>"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/option.json"
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "$R/child/profileOptionLevels" --query onlyData=true --no-open-browser --timeout 90 --output "<RUN>/levels.json"
python -I -c "import json,sys; o=json.load(open(sys.argv[1])); l=json.load(open(sys.argv[2])); print(o['ProfileOptionName'],'app',o['ApplicationId']); print([(i['LevelName'],'enabled',i['EnabledFlag'],'updatable',i['UpdateableFlag']) for i in l['items']])" "<RUN>/option.json" "<RUN>/levels.json"
```
Expect (VERIFIED): `{opt} app {app}` and `('USER', 'enabled', 'Y', 'updatable', 'Y')` among the levels. If USER is not `Y`/`Y`, stop: this option cannot take a USER value (the builder checks too).
2. USER exists. Read its SCIM id (USERID); the CSV needs it as `LevelValue` (a user NAME is refused, FND-4686, seen in the Cash Management skill). Save it to a file and never print it:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/project-financial-management/scripts/rest_call.py" "<FSCR>" "/hcmRestApi/scim/Users" --scim-only \\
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
Expect (VERIFIED): `hasMore False user values n = <n>`, `USER has no value: OK` (a value would make the import an update: pick another test user), `SITE ['{orig}']`. Other users' names are never printed.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {task} --data \\
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \\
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
python -I "<GAPS>/project-financial-management/scripts/profile_value_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \\
  --option <OPTION> --option-json "<RUN>/option.json" --levels-json "<RUN>/levels.json" --level USER --level-value "$USERID" --value <VALUE> 2>&1 | sed "s/$USERID/<USERID>/"
```
Expect (VERIFIED): either `parent row of <OPTION> taken from --option-json (REST read)` (empty export) or `parent row of <OPTION> copied unchanged from the export` (export already holds the option row), then `FND_APP_PROFILE_OPTION.csv: 1 row (parent)`, `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv: 0 row(s)`, `FND_APP_PROFILE_VALUE.csv: 1 row(s) USER <USERID> = <VALUE>`, `ZIP: <path>`.

## Step 3. Import
Approval: a person must approve the environment, the task, OPTION, USER and VALUE before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \\
  --task-code {task} --task-name "{name}" \\
  --zip-file "<RUN>/payload/new.zip" \\
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \\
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
PASS (VERIFIED) = `USER [('<USER>', '<VALUE>')]`, user values before n, after n+1, SITE the same as before (`['{orig}']`).

## Rules and limits
1. USER level only, own test user only. Never set a SITE value and never a real person's value.
2. If USER already has a value, stop (a second import would update it).
3. The Step 2 `sed` only masks the id in the printed output. The test value stays (no delete by CSV); the test user does not sign in, so nobody sees a change.
4. Tested on one environment, release 26D, option {opt}.

## Worked example (VERIFIED, 2026-12-05). Do not reuse these names.
| Step | Result |
|---|---|
| Prerequisites | `{opt}` app {app}, USER enabled and updatable; a test user (32-character SCIM id); user values n = 0; SITE ['{orig}'] |
| Export before | 3 files, 0 rows on a never-loaded option (1 / 1 / 3 rows after an earlier import) |
| Build | parent row from REST (or copied from the export); value USER = {alt} |
| Import | ProcessId {p.get('import_result', 'n/a')}: 2 rows processed, 0 failed |
| REST after | user values n -> n+1 (ours 0 -> 1), the test user = {alt}; SITE ['{orig}'] unchanged |
"""


import os
for t in T:
    folder, run, task, name, opt, app, kind, orig, alt, vh, short, batch = t
    if os.environ.get('ONLY') and folder != os.environ['ONLY']:
        continue
    d = MOD / folder
    (d / "scripts").mkdir(parents=True, exist_ok=True)
    if kind == "SITE":
        desc = (f"Test-and-restore the SITE value of the profile option {opt} (task {name}) through FSCR's setup-task CSV import: change it, prove it by REST, "
                "put the old value back at once and prove that too. Added by GoSaaS, not part of official FSCR.")
        side = "One CSV import changes the shared SITE value for a few seconds, a second CSV import puts the old value back; REST reads before, during and after. No other record is touched."
        dep = ""
    else:
        desc = (f"Set ONE USER-level value of the profile option {opt} (task {name}) for one own test user through FSCR's setup-task CSV import, "
                "then prove it with REST userProfileOptionValues. Added by GoSaaS, not part of official FSCR.")
        side = "Read-only export and REST reads; one CSV import that sets one USER-level value for one test user. The SITE value and every other user's value stay as they are. No delete by CSV."
        dep = '  - "a test user nobody signs in with (PREFIX name), e.g. made with the gap skill common-features/create-implementation-users"\n'
    head = HEAD.format(folder=folder, name=name, desc=desc, task=task, ver=VER, side=side, dep=dep)
    body = site_body(t) if kind == "SITE" else user_body(t)
    (d / "SKILL.md").write_text(head + body, encoding="utf-8", newline="\n")
    print("wrote", folder)
