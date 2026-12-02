---
skill_id: "gosaas.gap-fills.fixed-assets.manage-property-configuration"
name: "Manage Property Configuration (GoSaaS gap fill)"
description: "Add one NEW property type with one level (task Manage Property Configuration) through FSCR's setup-task CSV export and import, then prove it with a second export. Written, NOT tested live: needs a business unit with Lease Accounting system options (shared setting that cannot be put back). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 03, 2026-12-02. Written on one test environment; the live test was not run (unsafe to test). NOT official FSCR."
task_code: "ORA_FLA_MANAGE_PROPERTY_CONFIGURATION"
task_name: "Manage Property Configuration"
offering: "Financials (Fixed Assets)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
status: "written (unsafe to test)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new record. No delete by CSV."
---

# Manage Property Configuration (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> **Status: written, NOT tested live (unsafe to test).** It needs a business unit with Lease Accounting system options. None exists on our environment, and creating them means turning on Lease Accounting for a business unit with a ledger: a shared setting that cannot be put back (one system options row per business unit, no delete). Own test business units have no ledger, so they cannot take system options either.
> Labels: **VERIFIED** = seen live (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
A property type (for example Building) describes leased property with levels (for example Floor, Unit) for Lease Accounting. Each type belongs to one business unit. The task export holds `ORA_FLA_PROPERTY_TYPE.csv` (PropTypeName, BuName, Active, UOM) and `ORA_FLA_PROPERTY_TYPE_LEVELS.csv` (parent keys, PropertyTypeLevelNum, PropertyTypeLevel, LeasableLevel) (VERIFIED). This skill adds **one new property type with one level**.

## Why it was not tested (VERIFIED proof)
- The Manage Lease Accounting Configuration export holds `ORA_FLA_SYSTEM_OPTION.csv` with **0 rows** (VERIFIED): no business unit has Lease Accounting system options.
- Our own test business units (PREFIX names) have no primary ledger (REST `finBusinessUnitsLOV`, VERIFIED).
- Oracle says it plainly for a discount index (VERIFIED, ProcessId 100004744498735): `FUN_FUNCON_DISC_IND_SYS_SET_ER` "You must create the Lease Accounting system options before defining a discount rate index for the <BU> business unit". Nothing was created.
- Our own try here (VERIFIED, ProcessId 100004743540875) was refused with `FUN_SER_VALID_BU_ERR` (business unit), `FUN_FLA_VALID_PROPTYPE_NAM_ERR` (property type name) and a UOM error. Nothing was created.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
BU    = a business unit WITH Lease Accounting system options
PT    = the property type: GUESS a code of lookup ORA_FLA_PROPERTY_TYPE (Oracle refused a free name with FUN_FLA_VALID_PROPTYPE_NAM_ERR, VERIFIED); add a PREFIX code to that lookup first with the skill manage-lease-accounting-lookups (the type is level U, VERIFIED)
PL    = the level: GUESS a code of lookup ORA_FLA_PROPERTY_TYPE_LEVEL, added the same way
UOM   = a unit of measure: GUESS the meaning of a code of ORA_FLA_ASSET_UOM_CODE (codes CFT, EA, SFT, SMT, SYD, VERIFIED); the code SFT was refused
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_FLA_MANAGE_PROPERTY_CONFIGURATION --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites (all must exist before Step 1; this skill does not make them)
1. BU has Lease Accounting system options (`ORA_FLA_SYSTEM_OPTION.csv` lists it; VERIFIED ours has 0 rows).
2. PT is an enabled code of ORA_FLA_PROPERTY_TYPE and PL of ORA_FLA_PROPERTY_TYPE_LEVEL (GUESS; both types had 0 codes on our environment, VERIFIED).
3. PT is not in the Step 1 export.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FLA_MANAGE_PROPERTY_CONFIGURATION --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; `ORA_FLA_PROPERTY_TYPE.csv`, `ORA_FLA_PROPERTY_TYPE_LEVELS.csv` (+ the metadata XML). Row counts = property types that already exist (ours: 0).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --key ORA_FLA_PROPERTY_TYPE.csv=PropTypeName \
  --row "ORA_FLA_PROPERTY_TYPE.csv|PropTypeName=<PT>|BuName=<BU>|Active=Y|UOM=<UOM>" \
  --row "ORA_FLA_PROPERTY_TYPE_LEVELS.csv|ORA_FLA_PROPERTY_TYPE.PropTypeName=<PT>|ORA_FLA_PROPERTY_TYPE.BuName=<BU>|PropertyTypeLevelNum=1|PropertyTypeLevel=<PL>|LeasableLevel=Y"
```
 The builder refuses a key that is already in the export (that would be an update) and a key without PREFIX (VERIFIED in other tasks).

## Step 3. Import
Approval: the person must approve the environment, the task and the new record name before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_FLA_MANAGE_PROPERTY_CONFIGURATION --task-name "Manage Property Configuration" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log). The log also prints `Total Objects Processed: <n>`.

Success (GUESS, from other Fixed Assets tasks): every `Business object: ... Status: Completed successfully`, `Total Objects Failed: 0`, `IMPORT: PASS`.
Known refusals (VERIFIED): `FUN_SER_VALID_BU_ERR` = BU not valid for Lease Accounting; `FUN_FLA_VALID_PROPTYPE_NAM_ERR` = PT not accepted; a UOM error for the code SFT. Nothing is created on a refusal.

## Step 4. Read back (second export and compare)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FLA_MANAGE_PROPERTY_CONFIGURATION --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/fixed-assets/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_FLA_PROPERTY_TYPE.csv=PropTypeName --key ORA_FLA_PROPERTY_TYPE_LEVELS.csv=ORA_FLA_PROPERTY_TYPE.PropTypeName+PropertyTypeLevelNum --expect ORA_FLA_PROPERTY_TYPE.csv=<PT>
```
`RESULT: PASS` (GUESS) = the new record added 1 in each file you gave a row for, removed 0 and changed 0 everywhere.

## Rules and limits
1. New PREFIX records only; never send a key that is already in the export.
2. Test records stay (no CSV delete).
3. Use only PREFIX lookup codes you added yourself as PT and PL.
4. Not tested live: treat every column rule marked GUESS as unproven until a test environment has the prerequisites.

## Worked example (VERIFIED proof tries, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Proof try | `GAPFILL_AB_F3_PT1`, level `GAPFILL_AB_F3_PL1`, UOM SFT, own test BU: ProcessId 100004743540875, refused (BU, name, UOM), nothing created |
