"""Added by GoSaaS. Offline. Writes SKILL.md for Expenditure Types, Financial Plan Types and Event Types."""
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]

HEAD = '''---
skill_id: "gosaas.gap-fills.project-financial-management.{folder}"
name: "{name} (GoSaaS gap fill)"
description: "{desc} Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 4 (batch 08), 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "{code}"
task_name: "{name}"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs); one CSV import that adds one new {thing}. Plan as if it stays (this skill never deletes)."
---

# {name} (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
{what}
Use this skill to add a **new** {thing}. Do not use it to change, end-date or delete an existing one: a row with an existing name would update it.

## Placeholders
```text
FSCR    = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS    = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py
RUN     = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PY      = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX  = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME    = the new {thing} name: PREFIX + short name, upper case letters, digits and _ ; at most {maxlen} characters ({maxlen_label})
{extra_ph}```
Pick a NAME that does not exist yet (Step 1 lists the existing ones). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls.
- **Never read the import log or the export metadata XML with cat, sed or grep**: they hold the environment name and the submitting user name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `compare_exports.py` prints the whole row as the key for files without a `--key`. Do not paste its "added:" lines into reports: some rows carry an audit user name. Report the counts and `RESULT:` only.
- FSCR's export and import file names start with the environment name; never copy them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code {code} --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test.

## Sign-in
- Run FSCR scripts with their full path and `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`).
- On HTTP 401/403, or a call that hangs with no output, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
{prereq}

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; [print(r[sys.argv[2]]) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/{top}" {key}
```
{step1}

{steps}

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \\
  --task-code {code} --task-name "{name}" \\
  --zip-file "<RUN>/payload/new.zip" \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): {success}

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \\
  --key {top}={key} --expect {top}=<NAME> | grep -v "^   added:"
```
`RESULT: PASS` = nothing removed or changed in any file, and NAME is among the added rows of `{top}` (VERIFIED). {readback}

## Rules and limits
1. New records only; never send an existing name and never import a full export.
2. Keep every file of the export in the package; the metadata XML unchanged.
{rules}
Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse these names.
{example}
'''

CLONE_STEPS = '''## Step 2. Pick a working record to copy (read only)
Choose SOURCE = one name printed at the end of Step 1 that {choose}. Look at its rows without printing audit columns:
```bash
export PYTHONUTF8=1
<PY> -I -c "import sys,csv,glob,os
for f in sorted(glob.glob(sys.argv[1]+'/*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        if sys.argv[2] in (r.get('{key}'), r.get('{refcol}')):
            print(os.path.basename(f), {{k:v for k,v in r.items() if v and k not in ('CreatedBy','LastUpdatedBy','LastUpdateLogin','CreationDate','LastUpdateDate')}})" "<RUN>/export_before/unz" "<SOURCE>"
```
{check}

## Step 3. Build the package (copy of SOURCE under NAME)
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \\
  --prefix <PREFIX> --top {top} --key {key} --source "<SOURCE>" --new <NAME> --max-len {maxlen} \\
{sets}
```
The builder copies SOURCE's top row and every child row that points to it (column `{refcol}`), puts NAME in the key columns, clears the audit columns, keeps the metadata XML unchanged, writes every other file with its header only, and refuses a NAME without PREFIX, longer than {maxlen}, or already in the export (VERIFIED). Expect: {expect}'''

TASKS = []

# ---------- Expenditure Types
TASKS.append(dict(folder="manage-expenditure-types", code="PJF_MANAGE_EXPENDITURE_TYPES", name="Manage Expenditure Types",
 thing="expenditure type", top="PJF_PROJECT_EXPENDITURE_TYPE.csv", key="ExpenditureTypeName", maxlen=30,
 maxlen_label="GUESS: the longest name seen in an export was 30",
 desc="Add ONE new project expenditure type (with its expenditure type class, set assignment and translation) through FSCR's setup-task CSV export and import, by copying a working expenditure type of the same environment under a new name, then prove it with a second export.",
 extra_ph="DESC    = a short description. Default: \"GoSaaS gap fill test expenditure type\"\nSTART   = start date, YYYY/MM/DD (e.g. 2026/01/01)\n",
 what="An expenditure type classifies project costs (for example labor hours). Each one belongs to an expenditure category, has a revenue category and a unit of measure, is assigned to one or more expenditure type classes (system linkages such as ST = straight time) and to reference data sets. The task export has 5 files (VERIFIED): `PJF_PROJECT_EXPENDITURE_TYPE.csv` (the type), `PJF_EXPENDITURE_TYPE_LINKAGE.csv` (classes), `PJF_PROJECT_EXPENDITURE_TYPE_ST.csv` (set assignments), `PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv` and `PJF_EXPENDITURE_TYPE_BU.csv` (tax codes per business unit).",
 prereq="1. **An expenditure category** (`ExpenditureCategoryName`). The copy keeps SOURCE's category. To use your own, create one first with `../manage-expenditure-categories/SKILL.md` and pass `--set \"PJF_PROJECT_EXPENDITURE_TYPE.csv:ExpenditureCategoryName=<your category>\"` (GUESS: not tested with a new category).\n2. **A revenue category** (`RevenueCategoryCode`, a code of the lookup type `PJF_REVENUE_CATEGORY`, readable by REST `standardLookups/PJF_REVENUE_CATEGORY/child/lookupCodes`). The copy keeps SOURCE's code (VERIFIED). A new one can be made with `../manage-revenue-categories/SKILL.md`.\n3. **A unit of measure** (`UnitOfMeasure1`, the unit's name as the export shows it, e.g. Hours). The copy keeps SOURCE's unit (VERIFIED).\n4. **A reference data set** for the set assignment (`SetCode`, e.g. COMMON). Step 3 keeps only the COMMON row (VERIFIED).\n5. **One working expenditure type** in the export to copy (Step 2). If the export is empty, STOP: this skill needs a working record (rows written in full are not covered).",
 step1="Expect 6 files: the metadata XML and the 5 CSV files above (the row-count command lists the 5 CSV files only). The last command prints the existing expenditure type names; NAME must not be among them. The export lists only types that were created or changed after implementation; seeded types may be missing (GUESS).",
 steps=CLONE_STEPS, refcol="PJF_PROJECT_EXPENDITURE_TYPE.ExpenditureTypeName",
 choose="has a set assignment row with SetCode COMMON and a linkage row with SystemLinkageFunction ST (straight time)",
 check="Expect one `PJF_PROJECT_EXPENDITURE_TYPE.csv` row, one or more `PJF_EXPENDITURE_TYPE_LINKAGE.csv` rows, one or more `_ST.csv` rows (keep COMMON only) and one US translation row (VERIFIED for SOURCE `Professional`: linkages OT and ST, set COMMON). Never copy a SOURCE whose name or description holds a customer or person name into a report.",
 sets='''  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:Description=<DESC>" \\
  --set "PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv:Description=<DESC>" \\
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:StartDateActive=<START>" \\
  --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:StartDateActive=<START>" \\
  --set "PJF_PROJECT_EXPENDITURE_TYPE.csv:EndDateActive=" --set "PJF_EXPENDITURE_TYPE_LINKAGE.csv:EndDateActive=" \\
  --keep-rows "PJF_PROJECT_EXPENDITURE_TYPE_ST.csv:SetCode=COMMON"''',
 expect="`PJF_PROJECT_EXPENDITURE_TYPE.csv: 1 row(s)`, `PJF_EXPENDITURE_TYPE_LINKAGE.csv: <n> row(s)` (one per SOURCE class), `PJF_PROJECT_EXPENDITURE_TYPE_ST.csv: 1 row(s)`, `PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv: 1 row(s)`, `PJF_EXPENDITURE_TYPE_BU.csv: 0 row(s)` (or SOURCE's tax rows) and the ZIP path. If `_ST.csv` shows 0 rows, SOURCE has no COMMON set: pick another SOURCE.",
 success="`Total Objects Processed: 4`, `Total Objects Succeeded: 4`, `Total Objects Failed: 0`, `IMPORT: PASS` (business objects Project Expenditure Type, Class Linkage, Set, Tax Code).",
 readback="Expect the type, its linkage rows, the COMMON set row and the translation row added in their files (VERIFIED: added 1 / 2 / 1 / 1). There is no REST resource for expenditure type setup in this route (GUESS); the export compare is the proof.",
 rules="3. The copy inherits SOURCE's category, revenue category, unit of measure and classes; change them only with `--set` values that exist in Oracle.\n4. Test expenditure types stay (no delete). An end date can hide one later (GUESS, not tested).",
 example='''| Step | Result |
|---|---|
| Export before | 8 types, 9 linkage rows, 9 set rows, 8 translations, 0 tax rows |
| SOURCE | an existing labor type with classes OT and ST and set COMMON |
| New type | `FSCRT_AA_GF_ET1`, start 2026/01/01, description "GoSaaS gap fill test expenditure type" |
| Import | ProcessId 100004743530570: 4 objects processed, 0 failed, IMPORT PASS |
| Export after + compare | type added 1, linkage added 2, set added 1, translation added 1; removed 0, changed 0: RESULT PASS |'''))

# ---------- Financial Plan Types
TASKS.append(dict(folder="manage-financial-plan-types", code="PJO_MANAGE_FINANCIAL_PLAN_TYPES", name="Manage Financial Plan Types",
 thing="financial plan type", top="PJO_FINANCIAL_PLAN_TYPE.csv", key="Name", maxlen=30,
 maxlen_label="GUESS: Oracle allows longer names; 30 keeps it short",
 desc="Add ONE new financial plan type (budget or forecast template with its planning options) through FSCR's setup-task CSV export and import, by copying a working non-default plan type under a new name, then prove it with a second export.",
 extra_ph="DESC    = a short description. Default: \"GoSaaS gap fill test financial plan type\"\n",
 what="A financial plan type is the template for project budgets or forecasts: its class (budget or forecast), approval flags, currency and calculation options. The export has 8 files (VERIFIED): `PJO_FINANCIAL_PLAN_TYPE.csv`, `PJO_FINANCIAL_PLAN_TYPE_TRANSLATION.csv`, `PJO_PLAN_OPTION_GEN_OPT.csv` (planning options), `ORA_PJO_FIN_PLAN_TYPE_EXCEL_OPT.csv`, `ORA_PJO_FIN_PLAN_TYPE_SET_ASMT.csv` (reference set), `ORA_PJO_FIN_PLAN_TYPE_XCC_OPT.csv`, `PJO_PLAN_OPTION_CUR_SETTING.csv` and `PJO_PLAN_OPTION_RATE_SCH.csv`.",
 prereq="1. **One working plan type** in the export to copy (Step 2). Our environment had the 6 standard ones (VERIFIED).\n2. **A reference data set** (`SetCode`, e.g. COMMON) on SOURCE's set assignment row; the copy keeps it (VERIFIED).\n3. **No rate schedules or currencies** are needed when SOURCE has none (VERIFIED: 0 rows in the rate-schedule and currency files). If SOURCE has rate schedule rows, they name rate schedules that must exist (GUESS).\nNever copy a SOURCE with `DefaultFinPlanTypeFlag=Y`, an approved flag `Y` or a primary-forecast flag (`PrimaryCostForecastFlag`, `PrimaryRevForecastFlag`) `Y` without changing them to N in Step 3: a second default, approved or primary plan type changes how other people's projects are planned (GUESS; Step 3 sets all of them to N).",
 step1="Expect 9 files: the metadata XML and the 8 CSV files above. The last command prints the existing plan type names; NAME must not be among them.",
 steps=CLONE_STEPS, refcol="PJO_FINANCIAL_PLAN_TYPE.Name",
 choose="is a forecast or budget type with `DefaultFinPlanTypeFlag` N (VERIFIED with a cost-only forecast type)",
 check="Expect one top row, one translation row, one planning-option row, one Excel-option row and one set-assignment row (VERIFIED). Note SOURCE's `PlannedForCode` (e.g. COST); it stays the same in the copy.",
 sets='''  --set "PJO_FINANCIAL_PLAN_TYPE.csv:Description=<DESC>" \\
  --set "PJO_FINANCIAL_PLAN_TYPE_TRANSLATION.csv:Description=<DESC>" \\
  --set "PJO_FINANCIAL_PLAN_TYPE.csv:DefaultFinPlanTypeFlag=N" \\
  --set "PJO_FINANCIAL_PLAN_TYPE.csv:ApprovedCostPlanTypeFlag=N" --set "PJO_FINANCIAL_PLAN_TYPE.csv:ApprovedRevPlanTypeFlag=N" \\
  --set "PJO_PLAN_OPTION_GEN_OPT.csv:ApprovedCostPlanTypeFlag=N" --set "PJO_PLAN_OPTION_GEN_OPT.csv:ApprovedRevPlanTypeFlag=N" \\
  --set "PJO_FINANCIAL_PLAN_TYPE.csv:PrimaryCostForecastFlag=N" --set "PJO_FINANCIAL_PLAN_TYPE.csv:PrimaryRevForecastFlag=N" \\
  --set "PJO_PLAN_OPTION_GEN_OPT.csv:PrimaryCostForecastFlag=N" --set "PJO_PLAN_OPTION_GEN_OPT.csv:PrimaryRevForecastFlag=N"''',
 expect="`PJO_FINANCIAL_PLAN_TYPE.csv: 1 row(s)`, translation 1, `PJO_PLAN_OPTION_GEN_OPT.csv: 1`, `ORA_PJO_FIN_PLAN_TYPE_EXCEL_OPT.csv: 1`, `ORA_PJO_FIN_PLAN_TYPE_SET_ASMT.csv: 1`, the other 3 files 0 (for a SOURCE like ours), and the ZIP path.",
 success="7 business objects (Project Financial Plan Type, Planning Option Currency Setting, Planning Generation Option, Planning Option Rate Schedule, Plan Type Excel Option, Plan Type Set Assignment, Budgetary Control Option) `Completed successfully`; `Total Objects Processed: 7`, `Total Objects Failed: 0`, `IMPORT: PASS`.",
 readback="Expect 1 row added in the top, translation, planning-option, Excel-option and set-assignment files (VERIFIED). The import also fills a few option columns with defaults; that is normal.",
 rules="3. The new plan type must never become the default, an approved or a primary-forecast plan type (Step 3 sets those flags to N).\n4. Test plan types stay (no delete). An end date (`EndDate`) can retire one later (GUESS, not tested).",
 example='''| Step | Result |
|---|---|
| Export before | 6 plan types (the standard cost/revenue budget and forecast types); on your environment the count is higher by one for each earlier run of this skill (VERIFIED: 7 in the fresh test) |
| SOURCE | a cost-only forecast type (default N, approved N, PlannedForCode COST) |
| New plan type | `FSCRT_AA_GF_FP1`, description "GoSaaS gap fill test financial plan type" |
| Import | ProcessId 100004743530678: 7 objects processed, 0 failed, IMPORT PASS |
| Export after + compare | 1 row added in each of 5 files; removed 0, changed 0: RESULT PASS |'''))

# ---------- Event Types
TASKS.append(dict(folder="manage-event-types", code="PJF_MANAGE_EVENT_TYPES", name="Manage Event Types",
 thing="event type", top="PJF_PROJECT_EVENT_TYPE.csv", key="EventTypeName", maxlen=30,
 maxlen_label="GUESS: 30 keeps it short",
 desc="Add ONE new project event type (billing and revenue event classification) through FSCR's setup-task CSV export and import, with rows written in full and the revenue category read live by REST, then prove it with a second export.",
 extra_ph="DESC    = a short description. Default: \"GoSaaS gap fill test event type\"\nSTART   = start date, YYYY/MM/DD (e.g. 2026/01/01)\nREVCAT  = a revenue category code, read live in Step 2 (e.g. ORA_OTHER)\n",
 what="An event type classifies project billing and revenue events (for example milestones). It says whether events of the type create invoices, revenue or both, and its revenue category. The export has 3 files (VERIFIED): `PJF_PROJECT_EVENT_TYPE.csv`, `PJF_PROJECT_EVENT_TYPE_TRANSLATION.csv` and `PJF_PROJECT_EVENT_TYPE_TAX_CODE.csv` (output tax classification per business unit, optional).",
 prereq="1. **A revenue category** (`RevenueCategoryCode`): an enabled code of the lookup type `PJF_REVENUE_CATEGORY`, read live in Step 2. A new one can be made with `../manage-revenue-categories/SKILL.md`; none is needed when a seeded one (e.g. ORA_OTHER) is enabled (VERIFIED).\nNothing else: the event type is a stand-alone record; the tax-code file stays empty.",
 step1="Expect 4 files: the metadata XML and the 3 CSV files. Seeded event types are not in the export (VERIFIED), so the rows are written in full in Step 3. On a clean environment all 3 CSV files hold 0 rows (VERIFIED); on a shared environment the type and translation files already list event types created by earlier imports, for example earlier FSCRT_ test types such as the worked example's (VERIFIED: 1 row each in a re-test). Both are normal. The last command prints the existing event type names; NAME must not be among them.",
 steps='''## Step 2. Read the revenue categories by REST (read only)
```bash
export PYTHONUTF8=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJF_REVENUE_CATEGORY/child/lookupCodes \\
  --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/revcat.json"; echo "rc=$?"
<PY> -I -c "import json,sys; d=json.load(open(sys.argv[1])); [print(i['LookupCode'], i['EnabledFlag']) for i in d['items']]" "<RUN>/revcat.json"
```
Pick REVCAT = a code with `Y` (VERIFIED: ORA_OTHER, ORA_FEE and others were enabled). There is no REST resource for event types (VERIFIED: `projectEventTypes` gave HTTP 404); the export is the read-back.

## Step 3. Build the package (rows written in full)
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \\
  --key PJF_PROJECT_EVENT_TYPE.csv=EventTypeName \\
  --row "PJF_PROJECT_EVENT_TYPE.csv|EventTypeName=<NAME>|Description=<DESC>|StartDateActive=<START>|InvoiceFlag=Y|RevenueFlag=Y|RevenueCategoryCode=<REVCAT>|PredefinedFlag=N|ReclassifyFlag=N|AllowAdjustmentFlag=Y|MigrationFlag=N|AllowItemFlag=N|PrepaymentRequest=N|PrepaymentApplication=N" \\
  --row "PJF_PROJECT_EVENT_TYPE_TRANSLATION.csv|PJF_PROJECT_EVENT_TYPE.EventTypeName=<NAME>|EventTypeName=<NAME>|Description=<DESC>|Language=US|SourceLang=US"
```
Expect `PJF_PROJECT_EVENT_TYPE.csv: 1 row(s)`, `PJF_PROJECT_EVENT_TYPE_TRANSLATION.csv: 1 row(s)`, `PJF_PROJECT_EVENT_TYPE_TAX_CODE.csv` with the header only, and the ZIP path (VERIFIED). Flags: `InvoiceFlag`/`RevenueFlag` Y = events create both invoice and revenue (VERIFIED accepted); `PredefinedFlag` N (only Oracle's own types are predefined; GUESS); the prepayment and item flags N. Keep the length of NAME at most 30 (GUESS). Leave the Attribute columns and the end date empty. The builder refuses a NAME without PREFIX or already in the export.''',
 success="`Business object: Project Event Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Project Event Type Tax Code. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`.",
 readback="Expect the event type and its translation added (VERIFIED: added 1 and 1). The export lists only event types created by import, so the before-count is 0 on a clean environment and grows with each run (VERIFIED).",
 rules="3. Use only an enabled revenue category read live (Step 2); never copy a code from this file without checking it.\n4. Test event types stay (no delete). An end date can retire one later (GUESS, not tested).",
 example='''| Step | Result |
|---|---|
| Export before | 0 rows in all 3 files |
| REVCAT | ORA_OTHER (enabled, read live) |
| New event type | `FSCRT_AA_GF_EV1`, start 2026/01/01, invoice Y, revenue Y |
| Import | ProcessId 100004743531526: 2 objects processed, 0 failed, IMPORT PASS |
| Export after + compare | type added 1, translation added 1; removed 0, changed 0: RESULT PASS |'''))

for t in TASKS:
    t.setdefault("refcol", "")
    t.setdefault("choose", ""); t.setdefault("check", ""); t.setdefault("sets", ""); t.setdefault("expect", "")
    steps = t["steps"].format(**t) if "{top}" in t["steps"] else t["steps"]
    t2 = dict(t); t2["steps"] = steps
    d = MOD / t["folder"]; d.mkdir(exist_ok=True)
    (d / "SKILL.md").write_text(HEAD.format(**t2), encoding="utf-8")
    print("wrote", t["folder"])
