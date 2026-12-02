---
skill_id: "gosaas.gap-fills.fixed-assets.manage-bonus-rules"
name: "Manage Bonus Rules (GoSaaS gap fill)"
description: "Create a NEW Fixed Assets bonus rule (with one bonus rate row) through FSCR's setup-task CSV export and import, then prove it with a second export. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Fixed Assets batch 01, 2026-12-02. Written and tested live on one test environment. NOT official FSCR."
task_code: "FA_MANAGE_BONUS_RULE"
task_name: "Manage Bonus Rules"
offering: "Financials (Fixed Assets)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new bonus rule (set COMMON) and its rate row. A bonus rule is used only when someone assigns it to an asset or category. No delete by CSV."
---

# Manage Bonus Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-02) · **GUESS** = judgment, not tested.

## What it is and when to use
A bonus rule gives extra depreciation (a bonus rate) for chosen years of an asset's life. It is a set-enabled setup record (reference data set, usually `COMMON`) with one or more rate rows (start year, end year, rate). Use this skill to add **one new bonus rule** with one rate row. It changes nothing for existing assets: a rule acts only when a person picks it on an asset or category default. Never send a rule name that already exists (same name = update).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS   = the gaps-filled folder that holds fixed-assets\scripts\
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
         Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
RULE = the new bonus rule name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_BR1. Our 17-character name was accepted (VERIFIED); limit GUESS 30.
SET  = the reference data set code, COMMON (VERIFIED).
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"`. VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing records may carry people's names in their codes: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the read-back export; if your record is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code FA_MANAGE_BONUS_RULE --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (a file path, not a folder) and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.


## Prerequisites
None. A bonus rule needs no book, category or calendar (VERIFIED: imported with only the columns below).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_BONUS_RULE --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I -c "import csv,glob,os,sys; [print(os.path.basename(f), sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))), 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect (VERIFIED): `ZIP written`; `FA_BONUS_RULE.csv` and `ORA_FA_BONUS_RATE.csv` (+ the metadata XML). Rows = the bonus rules that already exist (ours: 1 before the test). RULE must not be in `FA_BONUS_RULE.csv` (the builder checks).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/fixed-assets/scripts/build_csv_package.py" --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix <PREFIX> --key FA_BONUS_RULE.csv=BonusRule \
  --row "FA_BONUS_RULE.csv|BonusRule=<RULE>|SetCode=COMMON|Description=<RULE> test bonus rule|OneTimeFlag=NO" \
  --row "ORA_FA_BONUS_RATE.csv|FA_BONUS_RULE.BonusRule=<RULE>|FA_BONUS_RULE.SetCode=COMMON|StartYear=1|EndYear=1|BonusRate=0.1"
```
Expect (VERIFIED): `FA_BONUS_RULE.csv: 1 row(s)`, `ORA_FA_BONUS_RATE.csv: 1 row(s)`, a ZIP line. The builder STOPs when RULE does not start with PREFIX or is already in the export.
Values (VERIFIED): `OneTimeFlag` takes `NO`/`YES` (word, not letter); `BonusRate` is a fraction (0.1 = 10%); years are whole numbers.

## Step 3. Import
Approval: the person must approve the environment, the task and the new record name before this step.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code FA_MANAGE_BONUS_RULE --task-name "Manage Bonus Rules"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/fixed-assets/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId (it is the only key to the full log).

Success (VERIFIED): `Business object: Fixed Asset Bonus Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Fixed Asset Bonus Rate. Status: Completed successfully`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`.

## Step 4. Read back (second export, compare)
There is no REST resource for bonus rules (GUESS; none found). The proof is a second export compared with the first.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code FA_MANAGE_BONUS_RULE --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/fixed-assets/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key FA_BONUS_RULE.csv=BonusRule --expect FA_BONUS_RULE.csv=<RULE>
```
`RESULT: PASS` (VERIFIED) = `FA_BONUS_RULE.csv` added 1 (RULE), `ORA_FA_BONUS_RATE.csv` added 1 (RULE+COMMON+1+1+0.1...), removed 0, changed 0.

## Rules and limits
1. New rules only, with your PREFIX. Never send an existing rule name.
2. Test rules stay (no delete by CSV); nobody uses them unless they are assigned to an asset.
3. Tested on one environment, release 26D.

## Worked example (VERIFIED, 2026-12-02). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 1 bonus rule, 1 rate row |
| New rule | `GAPFILL_AB_F1_BR1`, set COMMON, rate 0.1 for year 1 to 1 |
| Import | ProcessId 100004744494975: 2 objects succeeded, 0 failed |
| Compare | rules 1 -> 2, rates 1 -> 2; RESULT: PASS |
