---
skill_id: "gosaas.gap-fills.receivables.receivables-document-sequences"
name: "Manage Receivables Document Sequences: add a new Receivables document sequence with no assignment by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new automatic document sequence for the Receivables application (222) through the task's FSM CSV import, with NO assignment, so it numbers nothing. Read back by REST documentSequences and an export compare. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 11, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "ORA_AR_MANAGE_RECEIVABLES_DOCUMENT_SEQUENCES"
task_name: "Manage Receivables Document Sequences"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts (rest_call.py, read_import_log.py)"
side_effects:
  - "One CSV import that adds one document sequence (application Receivables). With no assignment it numbers no document. There is no delete by CSV: plan as if the record stays."
---

# Manage Receivables Document Sequences (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
A document sequence gives Receivables documents (transactions, receipts, adjustments) a unique audit number. A sequence numbers nothing until an **assignment** links it to a document sequence category (and a ledger or business unit). The package (VERIFIED) has 2 CSVs:
| File | What |
|---|---|
| `FND_APP_DOCSEQ.csv` (16 columns) | the sequence: `Name, ApplicationId, ModuleId, TableName, Type, InitialValue, StartDate, MessageFlag, ValidateTransactionDate`, ... |
| `ORA_FND_APP_DOCSEQ_ASSIGNMENT.csv` (12 columns) | assignments: `FND_APP_DOCSEQ.Name, ApplicationId, CategoryCode, DeterminantValue, MethodCode, StartDate` (not used in a test) |

The task export shows only Receivables sequences, so it can be **empty** (VERIFIED: 0 rows here). Then no row can be copied, and the values below are used.

Use it to add a new Receivables sequence. Do not use it to change or end-date an existing sequence, and do not add an assignment without the person's approval (it starts numbering real documents).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
NAME   = new sequence name = PREFIX + short name
TODAY  = today as yyyy/mm/dd
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML, FSCR's `.out` files or FSCR's output file names: they hold the environment name and a user name.
- If an export makes no ZIP (dropped connection, `WinError 10060`), run it again into a NEW folder and use that folder name later.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Prerequisites
None for a sequence with no assignment. An assignment (not in this skill) needs a Receivables document sequence category (task Manage Receivables Document Sequence Categories) and approval.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_AR_MANAGE_RECEIVABLES_DOCUMENT_SEQUENCES --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob,csv,io; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP count', len(z)); f=zipfile.ZipFile(z[0]); r=list(csv.DictReader(io.TextIOWrapper(f.open('FND_APP_DOCSEQ.csv'),'utf-8-sig'))); print('sequences', len(r), 'name used' if any(x['Name']=='<NAME>' for x in r) else 'name free')" "<RUN>/exp1"
```
Expect `ZIP count 1` and `name free` (any count of sequences is fine; earlier tests add rows).

## Step 2. Values (VERIFIED)
If the export has a Receivables row with a `TableName`, copy `ApplicationId`, `ModuleId` and `TableName` from it (the other columns still come from the table below). List the rows (safe columns only):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import sys,zipfile,glob,csv,io; f=zipfile.ZipFile(glob.glob(sys.argv[1]+'/*.zip')[0]); [print(r['Name'], r['ApplicationId'], r['ModuleId'], r['TableName'], r['Type']) for r in csv.DictReader(io.TextIOWrapper(f.open('FND_APP_DOCSEQ.csv'),'utf-8-sig'))]" "<RUN>/exp1"
```
Take a row with `ApplicationId 222` and a `TableName` (an earlier test row is fine, VERIFIED). If there is none (VERIFIED case on a fresh environment), use:
| Column | Value | Why |
|---|---|---|
| `ApplicationId` | `222` | Receivables |
| `ModuleId` | the Receivables module id: the `ModuleId` of any Receivables profile option (see the one-liner below the table) | VERIFIED accepted |
| `TableName` | `RA_CUSTOMER_TRX_ALL` | the Receivables transactions table (VERIFIED accepted) |
| `Type` | `A` | automatic |
| `InitialValue` | `1` | |
| `MessageFlag`, `ValidateTransactionDate` | `N` | |
Only if the export is empty: to read MODULE_ID, export task `AR_MANAGE_RECEIVABLES_PROFILE_OPTIONS` (Step 1 command with that task code and `<RUN>/expPO` as output folder), then:
```bash
python -I -c "import sys,zipfile,glob,csv,io; f=zipfile.ZipFile(glob.glob(sys.argv[1]+'/*.zip')[0]); print(sorted({r['ModuleId'] for r in csv.DictReader(io.TextIOWrapper(f.open('FND_APP_PROFILE_OPTION.csv'),'utf-8-sig')) if r['ApplicationId']=='222'}))" "<RUN>/expPO"
```
Expect one 32-character id. Leave `EndDate`, `AuditTableName` and the audit columns empty. Write `<RUN>/rows.json`:
```json
{"FND_APP_DOCSEQ.csv": [{"Name": "<NAME>", "ApplicationId": "222", "ModuleId": "<MODULE_ID>", "TableName": "RA_CUSTOMER_TRX_ALL", "Type": "A", "InitialValue": "1", "StartDate": "<TODAY>", "MessageFlag": "N", "ValidateTransactionDate": "N"}]}
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success: `wrote new.zip {'FND_APP_DOCSEQ.csv': 1}`.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_AR_MANAGE_RECEIVABLES_DOCUMENT_SEQUENCES --task-name "Manage Receivables Document Sequences" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Application Document Sequence. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.
- `0 rows were processed` is a failure even if the status says completed.
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped; the import still runs. **Never import again.** Wait 2 minutes, then do Step 4.

## Step 4. Read back two ways
Run Step 4 only after Step 3 has printed `IMPORT: PASS` (or 2 minutes after a dropped connection).
**A. REST** (no `fields` parameter: this resource refuses `TableName` in `fields`; print only safe columns):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/documentSequences --query "q=Name='<NAME>'" --output rb.json > rb.log 2>&1
python -I -c "import json; d=json.load(open('rb.json')); it=d.get('items') or d.get('body',{}).get('items',[]); print(len(it), [(r['Name'], r['ApplicationShortName'], r['Type'], r['InitialValue']) for r in it])"
```
Pass (VERIFIED): `1 [('<NAME>', 'AR', 'A', 1)]`.

**B. Export compare:** run only the export command of Step 1 and the ZIP count, with `exp1` replaced by `exp2` (also the `.out` name; the name check would now say `name used`, which is expected), then
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX> | cut -c1-300
```
Pass (VERIFIED): `FND_APP_DOCSEQ.csv: ... added 1, removed or changed 0` (your NAME) and `RESULT: only prefix rows added, nothing removed or changed`.

## Rules and limits
1. No assignment in a test (an assignment starts numbering real documents).
2. New names only; never send an existing sequence (the import would update it). No delete by CSV.
3. Other table names (receipts, adjustments) are GUESS. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Before | 0 Receivables sequences, 0 assignments; REST: no `AR` sequence |
| Import | `GAPFILL_AB_AR11_DS1` (A, 1, `RA_CUSTOMER_TRX_ALL`): ProcessId 100004744564262; 1 row, 0 failed |
| Read back | REST 1 row (AR, A, 1); export 0 -> 1, added 1, removed or changed 0: PASS |
