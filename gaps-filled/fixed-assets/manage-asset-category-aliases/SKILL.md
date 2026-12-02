---
skill_id: "gosaas.gap-fills.fixed-assets.manage-asset-category-aliases"
name: "Manage Asset Category Aliases (GoSaaS gap fill)"
description: "Add one NEW category alias (disabled) (task Manage Asset Category Aliases) through FSCR's setup-task CSV export and import, then prove it with a second export. Written, NOT tested live: needs a Fixed Assets key flexfield structure and System Controls (uses up a permanent slot). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 03, 2026-12-02. Written on one test environment; the live test was not run (unsafe to test). NOT official FSCR."
task_code: "ORA_FA_MANAGE_ASSET_CATEGORY_ALIAS"
task_name: "Manage Asset Category Aliases"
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

# Manage Asset Category Aliases (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> **Status: written, NOT tested live (unsafe to test).** It needs a deployed Fixed Assets key flexfield structure instance and the Fixed Assets System Controls that name it. Neither exists on our environment. System Controls is one row for the whole enterprise and cannot be deleted: making it **uses up a permanent slot**, and deploying a new key flexfield structure changes shared Fixed Assets pages.
> Labels: **VERIFIED** = seen live (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
An asset category alias is a short name for one category combination (the segment values of the asset category key flexfield), so users can pick the alias instead of typing every segment. The task export holds `ORA_FA_CATEGORY_ALIAS.csv` (Name, Description, EnabledFlag, StartDateActive, EndDateActive, StructureInstanceCode, Segment1..Segment7) and its translation file `ORA_FA_CATEGORY_ALIAS_TRANSLATION.csv` (Name, Description, Language, SourceLang) (VERIFIED). This skill adds **one new alias with `EnabledFlag N`**.

## Why it was not tested (VERIFIED proof)
- Manage Fixed Assets Key Flexfields export (read-only): all 7 files **0 rows** (VERIFIED): no structure or structure instance.
- Manage System Controls export: `FA_SYSTEM_CONTROL.csv` **0 rows** (VERIFIED): no Location, Category or Asset Key structure instance chosen.
- Manage Asset Categories, Asset Keys and Asset Locations exports: 0 rows (VERIFIED).
- A proof try with no structure instance was refused (VERIFIED, ProcessId 100004744500486): `Status details: Unable to find the StructureInstanceCode`. Nothing was created.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
SIC   = the asset category key flexfield structure instance code named in Fixed Assets System Controls (must exist; see Prerequisites)
ALIAS = the new alias name: PREFIX + short name, e.g. GAPFILL_AB_A1
SEG1..SEGn = the segment values of one existing category combination, in structure order (GUESS: each must be a valid value of its value set)
DESC  = a short description
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_FA_MANAGE_ASSET_CATEGORY_ALIAS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites (all must exist before Step 1; this skill does not make them)
1. Fixed Assets System Controls names a category structure instance (SIC): the FSCR task export of Manage System Controls has 1 row (VERIFIED: ours has 0, so we could not test).
2. SIC is deployed (FSCR Manage Fixed Assets Key Flexfields export lists it).
3. The combination SEG1..SEGn exists or its values are valid (GUESS; FSCR skill for the category task shows how to check values).
4. ALIAS is not in the Step 1 export.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FA_MANAGE_ASSET_CATEGORY_ALIAS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; `ORA_FA_CATEGORY_ALIAS.csv` and `ORA_FA_CATEGORY_ALIAS_TRANSLATION.csv` (+ the metadata XML). Row counts = aliases that already exist (ours: 0).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --key ORA_FA_CATEGORY_ALIAS.csv=Name \
  --row "ORA_FA_CATEGORY_ALIAS.csv|Name=<ALIAS>|Description=<DESC>|EnabledFlag=N|StructureInstanceCode=<SIC>|Segment1=<SEG1>|Segment2=<SEG2>" \
  --row "ORA_FA_CATEGORY_ALIAS_TRANSLATION.csv|ORA_FA_CATEGORY_ALIAS.Name=<ALIAS>|Name=<ALIAS>|Description=<DESC>|Language=US|SourceLang=US" --only
```
Give one `SegmentN=` per segment of the structure (GUESS). `--only` sends only these two files (VERIFIED accepted by the builder). The builder refuses a key that is already in the export (that would be an update) and a key without PREFIX (VERIFIED in other tasks).

## Step 3. Import
Approval: the person must approve the environment, the task and the new record name before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_FA_MANAGE_ASSET_CATEGORY_ALIAS --task-name "Manage Asset Category Aliases" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log). The log also prints `Total Objects Processed: <n>`.

Success (GUESS, from other Fixed Assets tasks): every `Business object: ... Status: Completed successfully`, `Total Objects Failed: 0`, `IMPORT: PASS`.
Known refusal (VERIFIED): `Unable to find the StructureInstanceCode` = SIC is empty or not a structure instance: nothing was created; fix the prerequisite, do not retry blindly.

## Step 4. Read back (second export and compare)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FA_MANAGE_ASSET_CATEGORY_ALIAS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/fixed-assets/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_FA_CATEGORY_ALIAS.csv=Name --key ORA_FA_CATEGORY_ALIAS_TRANSLATION.csv=ORA_FA_CATEGORY_ALIAS.Name+Language --expect ORA_FA_CATEGORY_ALIAS.csv=<ALIAS>
```
`RESULT: PASS` (GUESS) = the new record added 1 in each file you gave a row for, removed 0 and changed 0 everywhere.

## Rules and limits
1. New PREFIX records only; never send a key that is already in the export.
2. Test records stay (no CSV delete).
3. Always EnabledFlag N for a test alias.
4. Not tested live: treat every column rule marked GUESS as unproven until a test environment has the prerequisites.

## Worked example (VERIFIED proof tries, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Proof try (no SIC, Segment1 only) | ALIAS `GAPFILL_AB_F3_CA1`: ProcessId 100004744500486, `Unable to find the StructureInstanceCode`, 1 object failed, nothing created |
