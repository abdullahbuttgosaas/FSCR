---
skill_id: "gosaas.gap-fills.expenses.manage-terms-and-conditions"
name: "Manage Terms and Conditions of Expense Reimbursement (GoSaaS gap fill)"
description: "Turn on terms and conditions of expense reimbursement for ONE OWN test business unit with an own terms text (lookup ORA_EXM_TERMS_AGRMT code + business-unit option ENABLE_TERMS_AGREEMENTS + setting TERMS_AGREEMENTS_MSG). The task itself has no CSV (flag N): the rows go through the CSV packages of two other Expenses tasks. Own test business units only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 05, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_TERMS_AND_CONDITIONS_OF_EXPENSE_REIMBURSEMENT"
task_name: "Manage Terms and Conditions of Expense Reimbursement"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports and REST reads; two CSV imports: one new lookup code (own terms text) in ORA_EXM_TERMS_AGRMT, then one option row and one setting row for an own test business unit nobody uses. There is no delete by CSV: plan as if they stay."
---

# Manage Terms and Conditions of Expense Reimbursement (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has no skill for this task. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
The terms and conditions text that people accept when they submit an expense report is a **lookup code** of the extensible lookup type `ORA_EXM_TERMS_AGRMT` (its meaning and description hold the text; the seeded code is `ORA_DEFAULT`). A business unit uses it through two rows (VERIFIED from exports and REST):
- option `ENABLE_TERMS_AGREEMENTS` = `Y` in `EXM_SETUP_OPTION.csv`,
- setting `TERMS_AGREEMENTS_MSG` = the lookup code in `EXM_ORG_SETTING.csv` (optional: `TERMS_AGREEMENTS_URL` = a web link).
The task's own export is refused (`CSVExportImportSupportedFlag` N, no ZIP: VERIFIED), but the same rows load through the packages of **Manage Expense Report Auditing Lookup Types** (Expenses lookups) and **Manage Cash Advance and Authorization Policies** (business-unit settings). VERIFIED.
Use this skill on an **own test business unit** with no terms rows yet. A row for a real unit changes what its people must accept: never as a test.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it FIRST: mkdir -p "<RUN>"   then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"
       The check must print the OK line. (Run it only after mkdir: on a folder that does not exist it prints OK too and proves nothing.)
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BU = the name of your OWN test business unit (starts with PREFIX), e.g. GAPFILL_AB_X1BU
CODE = the new terms lookup code = PREFIX + short name (upper case, underscores), e.g. GAPFILL_AB_X1_TC1
MEANING = the terms text shown (max 80 characters, unique in the type, no "|"), e.g. "GAPFILL AB X1 TC1 test terms"
RUN1 = RUN/lookup (part A work folder), RUN2 = RUN/settings (part B work folder)
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<BU>`, `<CODE>`, `<MEANING>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN1 or RUN2>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run that part's read-back step; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code <the task code of the part> --process-id <n> --token-cache auto --no-open-browser --output "<RUN1 or RUN2>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. An own test business unit BU (GoSaaS Common Features skill `test-business-unit`). Check it (read only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
python -B "$H" "<FSCR>" /hcmRestApi/resources/11.13.18.05/organizations --query "q=Name='<BU>'" --query onlyData=true --no-open-browser --output "<RUN>/bu.json" > "<RUN>/bu.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print([(i.get('Name'),i.get('Status'),i.get('ClassificationCode')) for i in d['items']] or 'NOT FOUND')" "<RUN>/bu.json"
```
   Expect (VERIFIED) `rc=0` and `[('<BU>', 'A', 'FUN_BUSINESS_UNIT')]`. `NOT FOUND` = make it first; do not go on. Run `rest_call.py` **without** `-I` (FSCR sign-in needs packages from the user site on Windows). To look at an error safely: `sed -E 's#https?://[^ "]+#<URL>#g' "<RUN>/bu.out" | tail -3`.
2. BU must have no `ENABLE_TERMS_AGREEMENTS` option and no `TERMS_AGREEMENTS_MSG` setting yet: Step B1 checks it.
3. CODE must be new in `ORA_EXM_TERMS_AGRMT`: the Step A2 builder checks it.
Make the two sub-folders right after RUN (before any step): `mkdir -p "<RUN>/lookup" "<RUN>/settings"`.

## Check: the task itself has no CSV (read only, optional)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_TERMS_AND_CONDITIONS_OF_EXPENSE_REIMBURSEMENT --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/own_task_export" > "<RUN>/own_task_export.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP (expected for this task: do not retry)'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/own_task_export"
```
Expect (VERIFIED): `NO ZIP (expected for this task: do not retry)` and the line `CSVExportImportSupportedFlag: N` in `<RUN>/own_task_export.out` (`grep -o "CSVExportImportSupportedFlag: N" "<RUN>/own_task_export.out"`). Do not retry it: for this task NO ZIP is the expected result.

## Part A. Own terms text: new lookup code in ORA_EXM_TERMS_AGRMT (in RUN1)
### Step A1. Read-only export of the Expenses lookups
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_AUDIT_LOOKUP_TYPES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN1>/export_before" > "<RUN1>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN1>/export_before"
```
Expect (VERIFIED): `ZIP written`; files `FUN_APP_GENERIC_LOOKUP.csv`, `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv` and the metadata XML. The export scope is the whole Expenses module, so `ORA_EXM_TERMS_AGRMT` codes load through it (VERIFIED).

### Step A2. Read the type by REST (read only) and build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
B="/fscmRestApi/resources/11.13.18.05/standardLookups/ORA_EXM_TERMS_AGRMT"
python -B "$H" "<FSCR>" "$B" --query onlyData=true --no-open-browser --output "<RUN1>/type_before.json" > "<RUN1>/rest_before.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" "$B/child/lookupCodes" --query limit=500 --query onlyData=true --no-open-browser --output "<RUN1>/codes_before.json" >> "<RUN1>/rest_before.out" 2>&1; echo "rc=$?"
python -I "<GAPS>/expenses/scripts/generic_lookup_package.py" \
  --export-dir "<RUN1>/export_before/unz" --type-json "<RUN1>/type_before.json" --codes-json "<RUN1>/codes_before.json" \
  --out "<RUN1>/payload/new.zip" --prefix <PREFIX> --code <CODE> --meaning "<MEANING>" --desc "<MEANING>"
```
Expect (VERIFIED): both `rc=0`; `TYPE ORA_EXM_TERMS_AGRMT level E codes 2` (or more), `FUN_APP_GENERIC_LOOKUP.csv: 1 row(s)`, `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv: 1 row(s)`, the two type files `0 row(s)`, then `ZIP ...`. `STOP: ...` = nothing built: `MEANING TAKEN` = choose another MEANING; `CODE already exists` = choose another CODE.

### Step A3. Import (lookup code)
Approval: the person must approve the environment, the tasks, CODE and BU before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code EXM_MANAGE_AUDIT_LOOKUP_TYPES --task-name "Manage Expense Report Auditing Lookup Types" \
  --zip-file "<RUN1>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN1>/import_result" > "<RUN1>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN1>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN1>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Financials Generic Lookup. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Succeeded: 1`, `IMPORT: PASS` (earlier `In progress` / `0 rows` lines are normal).

### Step A4. Read back the code (REST)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
B="/fscmRestApi/resources/11.13.18.05/standardLookups/ORA_EXM_TERMS_AGRMT"
python -B "$H" "<FSCR>" "$B" --query onlyData=true --no-open-browser --output "<RUN1>/type_after.json" > "<RUN1>/rest_after.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" "$B/child/lookupCodes" --query limit=500 --query onlyData=true --no-open-browser --output "<RUN1>/codes_after.json" >> "<RUN1>/rest_after.out" 2>&1; echo "rc=$?"
python -I "<GAPS>/expenses/scripts/lookup_readback.py" "<RUN1>" <CODE> Y
```
`READBACK: PASS` (VERIFIED) = the type did not change, no code removed or changed, CODE added with `EnabledFlag` `Y`. Do not go on to part B without it.

## Part B. Turn the terms on for BU (in RUN2)
### Step B1. Read-only export (business-unit settings) and BU check
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN2>/export_before" > "<RUN2>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN2>/export_before"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN2>/export_before/unz/EXM_SETUP_OPTION.csv" BuName=<BU> OptionCode=ENABLE_TERMS_AGREEMENTS --must-be-zero
python -I "<GAPS>/expenses/scripts/bu_rows.py" "<RUN2>/export_before/unz/EXM_ORG_SETTING.csv" BuName=<BU> SettingCode=TERMS_AGREEMENTS_MSG --must-be-zero
```
Expect (VERIFIED): `ZIP written` (files `EXM_CASH_ADV_SETUP_AND_POLICY.csv`, `EXM_ORG_SETTING.csv`, `EXM_SETUP_OPTION.csv` and the metadata XML) and `0 row(s) ...` twice. `STOP` = BU already has terms rows: pick another own test unit.

### Step B2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN2>/export_before/unz" --out "<RUN2>/payload/new.zip" --prefix <PREFIX> \
  --row "EXM_SETUP_OPTION.csv|BuName=<BU>|OptionCode=ENABLE_TERMS_AGREEMENTS|ValueCode=Y" \
  --row "EXM_ORG_SETTING.csv|BuName=<BU>|SettingCode=TERMS_AGREEMENTS_MSG|SettingValue=<CODE>|SettingValueDecoded=<CODE>"
```
Expect (VERIFIED): `EXM_CASH_ADV_SETUP_AND_POLICY.csv: 0 row(s)`, `EXM_ORG_SETTING.csv: 1 row(s)`, `EXM_SETUP_OPTION.csv: 1 row(s)`, then `ZIP: <path>`. Put the option row in `EXM_SETUP_OPTION.csv` (a row in `EXM_CASH_ADV_SETUP_AND_POLICY.csv` is skipped: VERIFIED in the cash advance skill). No `--key ...=BuName` here: an own test unit may already hold other settings; the Step B1 checks (unit + code) are the right ones.

### Step B3. Import (business-unit rows)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --task-name "Manage Cash Advance and Authorization Policies" \
  --zip-file "<RUN2>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN2>/import_result" > "<RUN2>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN2>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN2>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Cash Advance Setup and Policy. Status: Completed successfully` with `A total of 1 rows were processed. 0 rows of them failed` (the option row), `Business object: Expense Business Unit Setting. Status: Completed successfully` (the setting row; it may print no row-count line of its own), `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`. Step B4 is the real proof.

### Step B4. Read back (second export and compare)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CASH_ADVANCE_POLICIES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN2>/export_after" > "<RUN2>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN2>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN2>/export_before/unz" "<RUN2>/export_after/unz" \
  --key EXM_CASH_ADV_SETUP_AND_POLICY.csv=BuName+OptionCode --key EXM_SETUP_OPTION.csv=BuName+OptionCode \
  --key EXM_ORG_SETTING.csv=BuName+SettingCode \
  --expect EXM_SETUP_OPTION.csv=<BU>+ENABLE_TERMS_AGREEMENTS --expect EXM_ORG_SETTING.csv=<BU>+TERMS_AGREEMENTS_MSG
```
`RESULT: PASS` (VERIFIED) = `EXM_SETUP_OPTION.csv` and `EXM_CASH_ADV_SETUP_AND_POLICY.csv` each added 1 (`<BU>+ENABLE_TERMS_AGREEMENTS`: the two files show the same data), `EXM_ORG_SETTING.csv` added 1 (`<BU>+TERMS_AGREEMENTS_MSG`), removed 0 and changed 0 everywhere. Rows others add meanwhile also show as "added".

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Terms and Conditions of Expense Reimbursement**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. Own test business units only, and only a unit with no terms rows (a row for an existing unit + code would update it). Never change the seeded code `ORA_DEFAULT` or another person's code.
2. `EXM_ORG_SETTING` / `EXM_SETUP_OPTION` are shared with other Expenses business-unit tasks, and the lookup package with every Expenses lookup task: run those imports one after the other.
3. Test rows stay (no delete by CSV); a lookup code can be disabled on the page. Record them.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Own task export | refused: `CSVExportImportSupportedFlag: N`, no ZIP |
| Part A | code `GAPFILL_AB_E5_TC1` in `ORA_EXM_TERMS_AGRMT`, ProcessId 100004743499051, codes 2 -> 3, READBACK PASS |
| Part B | own test unit `GAPFILL_AB_B15_BU1`, ProcessId 100004743499066: option + setting; options 58 -> 59, settings 77 -> 78, compare PASS |
