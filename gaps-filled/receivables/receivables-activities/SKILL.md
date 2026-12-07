---
skill_id: "gosaas.gap-fills.receivables.receivables-activities"
name: "Manage Receivables Activities: add one new non-accounting adjustment activity by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new Receivables activity (type ADJUST, no accounting, so no GL account) to an existing business unit through the task's FSM CSV import. A test loads it INACTIVE. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 09, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_RECEIVABLES_ACTIVITIES"
task_name: "Manage Receivables Activities"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py, inspect_export.py) and revenue-management/scripts/read_import_log.py"
side_effects:
  - "One CSV import that adds one activity to a business unit. A test loads it with Status I (inactive) and AccountingAffectFlag N, so no adjustment page offers it and it creates no accounting. There is no delete by CSV: plan as if the record stays."
---

# Manage Receivables Activities (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
A Receivables activity is a named reason used for adjustments, discounts, miscellaneous receipts, write-offs, netting and similar entries, per business unit. The task's export (VERIFIED) has two CSVs: `AR_RECEIVABLES_ACTIVITY.csv` (one row per activity; key = business unit name `BuName` + ledger name `SOBName` + `Name`) and `ORA_LE_RECEIVABLE_ACTIVITY_LEGAL_ENTITY.csv` (legal entity tax codes; 0 rows on the test environment). VERIFIED types seen: ADJUST, UNEDISC, EDISC, CLAIM_INVESTIGATION, NETTING.

This skill adds the simplest kind: an **ADJUST** activity with `AccountingAffectFlag N` (a non-accounting adjustment), which needs no GL account, no tax code and no distribution set. Activities that create accounting need `GlAccountSource` and a GL account (`Ccidsegments`): GUESS, not covered here. Do not use this skill to change an existing activity (a row with an existing BU + ledger + name would update it).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder (holds receivables\scripts\ and revenue-management\scripts\)
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
NAME   = new activity name = PREFIX + short name (upper case, digits, _), not used yet in the business unit
BU     = an existing business unit name, LEDGER = its ledger name (both read from the export, Prerequisite 1)
DAY    = today as YYYY/MM/DD (Git Bash: date +%Y/%m/%d)
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML or FSCR's `.out` files whole: they hold the environment name and a user name. Never copy FSCR's output file names (they start with the environment name).
- If an export makes no ZIP (dropped connection, `WinError 10060`), run it again into a NEW folder (read only) and use that folder in every later command.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_ACTIVITIES --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/exp1"
```

## Prerequisites (from the export, read only)
1. Choose BU and LEDGER: list business units that already have a non-accounting ADJUST activity (proof the BU is set up for Receivables), and check NAME is free:
   ```bash
   export PYTHONUTF8=1
   cd "<RUN>"; python -I -c "import csv,sys; R=list(csv.DictReader(open('exp1/unz/AR_RECEIVABLES_ACTIVITY.csv',encoding='utf-8-sig'))); print(sorted({(r['BuName'],r['SOBName']) for r in R if r['Type']=='ADJUST' and r['AccountingAffectFlag']=='N'})); print('NAME used:', [r['BuName'] for r in R if r['Name']==sys.argv[1]])" <NAME>
   ```
   Pick one pair (BU, LEDGER) exactly as printed, including any trailing space inside the quotes (VERIFIED: one business unit name ends with a space). `NAME used: []` must be empty. VERIFIED: several business units have a seeded `Non-Accounting Adjustment` (ADJUST, AccountingAffectFlag N).

## Step 2. Build (offline)
Write `<RUN>/rows.json`:
```json
{"AR_RECEIVABLES_ACTIVITY.csv": [{"BuName": "<BU>", "SOBName": "<LEDGER>", "Name": "<NAME>", "Description": "<PREFIX> test activity", "Type": "ADJUST", "Status": "I", "AccountingAffectFlag": "N", "StartDateActive": "<DAY>"}]}
```
```bash
export PYTHONUTF8=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success (VERIFIED): `wrote new.zip {'AR_RECEIVABLES_ACTIVITY.csv': 1}`. `Status I` = inactive (VERIFIED accepted and kept); `A` = active.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task, BU and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_RECEIVABLES_ACTIVITIES --task-name "Manage Receivables Activities" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Receivables Activity. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Receivables Activity Legal Entity ... Completed successfully`, `IMPORT: PASS`.
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped while waiting; the import still runs. **Never import again.** Wait 2 minutes, then fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code AR_MANAGE_RECEIVABLES_ACTIVITIES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt" > "<RUN>/recover.out" 2>&1` and read it with the `read_import_log.py` line.
- If the log shows `JBO-26041` or another generic database error after `1 rows processed, 0 failed` at validation, build again with `--fill-audit` (fills CreatedBy/LastUpdatedBy from the export's metadata; GUESS here, not needed in our run).

## Step 4. Read back
Export again (Step 1 with `exp1` replaced by `exp2` everywhere), then:
```bash
export PYTHONUTF8=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX>
```
Pass (VERIFIED) = `AR_RECEIVABLES_ACTIVITY.csv: ... added 1, removed or changed 0` with your row (`Status: I`, `Type: ADJUST`) and `RESULT: only prefix rows added, nothing removed or changed`. There is no REST resource for activities (VERIFIED: `receivablesActivities` HTTP 404), so the export compare is the proof.

## Rules and limits
1. A test loads `Status I` and `AccountingAffectFlag N` only. An active activity appears in adjustment lists of that business unit.
2. New names only; never send a row with an existing BU + ledger + name (it would update that activity). There is no delete by CSV.
3. Only the ADJUST non-accounting shape is tested. Accounting activities (GL account source, tax code source, distribution set) are GUESS.
4. Tested on one environment (one business unit).

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Before | 178 activity rows, 0 legal entity rows (later runs see more: earlier test rows stay) |
| Import | `GAPFILL_AB_AR9_RA1` (ADJUST, Status I, AccountingAffectFlag N): ProcessId 100004743594666; 1 row processed, 0 failed |
| Read back | 179 rows, added 1 (own row), removed or changed 0: RESULT PASS |
