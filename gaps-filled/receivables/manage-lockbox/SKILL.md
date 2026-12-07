---
skill_id: "gosaas.gap-fills.receivables.manage-lockbox"
name: "Manage Lockbox: add a new inactive lockbox by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new INACTIVE Receivables lockbox in one business unit, using an existing automatic receipt source, through the task's FSM CSV import. Read back by an export compare. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 11, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_LOCKBOX"
task_name: "Manage Lockbox"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts/read_import_log.py"
  - "task AR_MANAGE_RECEIPT_SOURCES (read only: an existing automatic receipt source in the business unit)"
side_effects:
  - "One CSV import that adds one lockbox with Status I (inactive). An inactive lockbox is not used by the lockbox import program. The receipt source it names is only referenced, not changed. There is no delete by CSV: plan as if the record stays."
---

# Manage Lockbox (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
A lockbox is a bank service that collects customer payments; Receivables imports the bank's lockbox file and makes receipts. The setup row says which business unit, receipt source (batch source), receipt method and matching rules a lockbox uses. The package (VERIFIED) is one CSV, `AR_LOCKBOX.csv` (74 columns, many flexfield columns).

Required by Oracle (VERIFIED, `JBO-27014 ... is required` on a first try without them): `BankOriginationNumber`, `RequireBillingLocationFlag`, the set (`SetCode`) and the receipt source (`BatchSourceName`). Used in the test:
| Column | Value | Note |
|---|---|---|
| `LockboxNumber` | NAME | new, PREFIX + short name |
| `BUName` | BU | an existing Receivables business unit |
| `BatchSourceName` | SOURCE | an existing receipt source of `Type1 AUTOMATIC` in BU (referenced only) |
| `SetCode` | `COMMON` | VERIFIED accepted |
| `BankOriginationNumber` | a number of your choice, e.g. `999111` | VERIFIED accepted |
| `RequireBillingLocationFlag` | `N` | |
| `Status` | `I` | inactive |
| `BatchSize` | `1` | |
| `GlDateSource` | `DEPOSIT_DATE` | VERIFIED accepted |
Receipt method, bank account, AutoMatch and exception rules were left empty (VERIFIED accepted). A lockbox that is used needs them (GUESS).

Use it to add a new lockbox. Do not use it to change an existing lockbox, and do not load `Status A` in a test.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
NAME   = new lockbox number = PREFIX + short name (30 characters or fewer)
BU     = the business unit the person names
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block (shell variables do not survive between calls, so write the paths out in each block).

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`, never `$PWD`). Shell variables do not survive between tool calls.
- FSCR scripts: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML, FSCR's `.out` files or FSCR's output file names: they hold the environment name and a user name.
- Business unit and receipt source names are customer data: the commands below never print them; do not print them yourself.
- If an export makes no ZIP (dropped connection, `WinError 10060`), run it again into a NEW folder and use that folder name in every later command.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Prerequisites
An automatic receipt source in BU (Step 1 checks). Without one: stop (making a receipt source is another task).

## Step 1. Read-only exports (lockbox and receipt sources)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_LOCKBOX --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_RECEIPT_SOURCES --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/src" > "<RUN>/src.out" 2>&1
python -I -c "import sys,zipfile,glob; [print(d, 'ZIP count', len(glob.glob(sys.argv[1]+'/'+d+'/*.zip'))) for d in ('exp1','src')]" "<RUN>"
```
Expect `ZIP count 1` twice.

## Step 2. Build (offline)
This writes `rows.json`, picking the first automatic receipt source of BU. It prints counts only:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I -c "
import sys,zipfile,glob,csv,io,json
bu,name=sys.argv[1],sys.argv[2]
rd=lambda d,f: list(csv.DictReader(io.TextIOWrapper(zipfile.ZipFile(glob.glob(d+'/*.zip')[0]).open(f),'utf-8-sig')))
lb=rd('exp1','AR_LOCKBOX.csv'); src=[r['Name'] for r in rd('src','AR_RECEIPT_SOURCE.csv') if r['BUName']==bu and r['Type1']=='AUTOMATIC' and not r['EndDateActive']]
print('lockboxes', len(lb), 'name used' if any(r['LockboxNumber']==name for r in lb) else 'name free', '| automatic sources in BU', len(src))
src and json.dump({'AR_LOCKBOX.csv':[{'LockboxNumber':name,'BUName':bu,'BatchSourceName':src[0],'SetCode':'COMMON','BankOriginationNumber':'999111','RequireBillingLocationFlag':'N','Status':'I','BatchSize':'1','GlDateSource':'DEPOSIT_DATE'}]},open('rows.json','w'))
" "<BU>" <NAME>
python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Expect `name free` and `automatic sources in BU` 1 or more (VERIFIED: 1), then `wrote new.zip {'AR_LOCKBOX.csv': 1}`. `name used` or 0 sources: stop.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task, BU and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_LOCKBOX --task-name "Manage Lockbox" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Failed: 0`, `IMPORT: PASS`.
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped; the import still runs. **Never import again.** Wait 2 minutes, then do Step 4.

## Step 4. Read back
Run it only after Step 3 printed `IMPORT: PASS` (or 2 minutes after a dropped connection). Run only the first export command of Step 1 again with `exp1` replaced by `exp2` (also the `.out` name), check `ZIP count 1` (else use `exp3`), then (business unit and source are masked):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX> | python -I -c "import sys,re; [print(re.sub(r\"'(BUName|BatchSourceName)': '[^']*'\", r\"'\1': '<masked>'\", l).rstrip()[:300]) for l in sys.stdin]"
```
Pass (VERIFIED): `AR_LOCKBOX.csv: ... added 1, removed or changed 0` with your NAME and `'Status': 'I'` (counts before/after grow with earlier tests; only `added 1` matters), and `RESULT: only prefix rows added, nothing removed or changed`. No REST resource is known for lockboxes; the export compare is the proof.

## Rules and limits
1. A test loads `Status I` only. New names only; never send an existing lockbox (the import would update it). No delete by CSV.
2. Receipt method, bank account, AutoMatch and exception rules are GUESS (not tested). Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Before (at that time) | 0 lockboxes; 19 receipt sources, 1 automatic in the test business unit |
| Try 1 | `GAPFILL_AB_AR11_LB1` with only number, BU, status: refused `JBO-27014` (BankOriginationNumber, RequireBillingLocationFlag, SetId, BatchSourceSeqId required), ProcessId 100004743595186; export after: not created |
| Try 2 | `GAPFILL_AB_AR11_LB2` with the table above: ProcessId 100004743592959; 1 row, 0 failed |
| Read back | export 0 -> 1 (`LB2` only, Status I), added 1, removed or changed 0: PASS |
