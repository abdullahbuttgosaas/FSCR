---
skill_id: "gosaas.gap-fills.receivables.collections-scoring-strategy-assignments"
name: "Manage Collections Scoring and Strategy Assignments: add one new disabled assignment by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new DISABLED scoring-and-strategy assignment (business level + business unit + profile class -> score + strategy group) through the task's FSM CSV import, using an existing score and strategy group. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 09, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Advanced Collections)"
task_code: "ORA_IEX_MANAGE_COLLECTIONS_SCORING_AND_STRATEGIES_ASSIGNMENTS"
task_name: "Manage Collections Scoring and Strategy Assignments"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "ORA_IEX_MANAGE_COLLECTIONS_SCORING (a score) and ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES (a strategy group): existing ones are used, read from this task's export"
  - "AR_MANAGE_CUSTOMER_PROFILE_CLASSES (a profile class name) and a business unit name"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts/read_import_log.py"
side_effects:
  - "One CSV import that adds one assignment row. A test loads it DISABLED (EnabledFlag N), so the collections scoring and strategy processes do not use it. The score, strategy group, business unit and profile class it names are only referenced, never changed. There is no delete by CSV: plan as if the record stays."
---

# Manage Collections Scoring and Strategy Assignments (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
An assignment tells Advanced Collections which **score** and which **strategy group** to use for delinquent customers at one business level (customer `PARTY`, account `IEX_ACCOUNT`, bill-to site `IEX_BILLTO`), optionally only for one business unit and one customer profile class. The task's package (VERIFIED) is one CSV, `ORA_IEX_STRATEGY_ASSIGNMENT_MATRIX.csv` (36 columns), keyed by `StrategyAssignMatrixName`. VERIFIED: the seeded rows (one per level, e.g. `Site Delinquent Strategy Assignment`) leave business unit and profile class empty, but a NEW row must name both.

Column meaning (VERIFIED by Oracle's refusals and the accepted row):
| Column | Meaning |
|---|---|
| `StrategyAssignMatrixName` | the new assignment name (key) |
| `BusinessLevelCode` | `PARTY`, `IEX_ACCOUNT` or `IEX_BILLTO` |
| `ScoreName` | an existing score of that level (e.g. `Bill-To Scoring`) |
| `GroupName` | an existing strategy group of that level (e.g. `Bill To Collections Strategy Group`) |
| `Name` | **business unit name** (empty: `FND_CMN_REQ_ATTRIB_API_SERV3` "You must enter the Business Unit attribute") |
| `Name1` | **customer profile class name** (empty: "You must enter the Profile Class attribute") |
| `EnabledFlag` | `N` for a test |
| `StartDate` | `YYYY/MM/DD` |
| `PredelinqFlag` | `N` (pre-delinquency off) |
Amount range columns (`LowSegmentAmount`, `HighSegmentAmount`, currencies), `GroupName1` to `GroupName3` and the pre-delinquency columns stay empty (GUESS: other optional parts of the matrix).

Use it to add an assignment. Do not use it to change an existing one (a row with an existing name would update it).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
NAME   = new assignment name = PREFIX + short name, not in the export
LEVEL, SCORE, GROUP = business level, score name and strategy group name copied from ONE existing row of the export (Prerequisite 1)
BU     = an existing business unit name that uses Receivables (Prerequisite 2)
PCLASS = an existing customer profile class name (Prerequisite 3); DEFAULT exists in every Receivables setup (VERIFIED here)
DAY    = today as YYYY/MM/DD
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
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_SCORING_AND_STRATEGIES_ASSIGNMENTS --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/exp1"
```

## Prerequisites (read only)
1. LEVEL, SCORE, GROUP: list the existing assignments and check NAME is free:
   ```bash
   export PYTHONUTF8=1
   cd "<RUN>"; python -I -c "import csv,sys; R=list(csv.DictReader(open('exp1/unz/ORA_IEX_STRATEGY_ASSIGNMENT_MATRIX.csv',encoding='utf-8-sig'))); [print(r['StrategyAssignMatrixName'],'|',r['BusinessLevelCode'],'|',r['ScoreName'],'|',r['GroupName'],'|',r['EnabledFlag']) for r in R]; print('NAME used:', [r for r in R if r['StrategyAssignMatrixName']==sys.argv[1]]!=[])" <NAME>
   ```
   Take LEVEL, SCORE and GROUP from ONE printed row (they belong together). VERIFIED: 3 seeded rows, one per level. `NAME used: False` is required. A test may use the seeded score and group: they are only referenced. (Own ones can be made first with the Collections Scoring and Collections Strategies gap skills, GUESS for this task.)
2. BU: a business unit name exactly as Oracle shows it. Read-only sources: the `Name` column of a non-seeded row already in THIS export (earlier test rows carry one), the export of `AR_MANAGE_RECEIVABLES_ACTIVITIES` (column `BuName`), or ask the person. VERIFIED: a business unit with Receivables activities was accepted.
3. PCLASS: a customer profile class name. `DEFAULT` was accepted (VERIFIED). Others: the export of `AR_MANAGE_CUSTOMER_PROFILE_CLASSES` (GUESS for the column name: profile class name).

## Step 2. Build (offline)
Write `<RUN>/rows.json`:
```json
{"ORA_IEX_STRATEGY_ASSIGNMENT_MATRIX.csv": [{"StrategyAssignMatrixName": "<NAME>", "BusinessLevelCode": "<LEVEL>", "ScoreName": "<SCORE>", "GroupName": "<GROUP>", "Name": "<BU>", "Name1": "<PCLASS>", "EnabledFlag": "N", "StartDate": "<DAY>", "PredelinqFlag": "N"}]}
```
```bash
export PYTHONUTF8=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success (VERIFIED): `wrote new.zip {'ORA_IEX_STRATEGY_ASSIGNMENT_MATRIX.csv': 1}`.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task, NAME, BU and PCLASS before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_SCORING_AND_STRATEGIES_ASSIGNMENTS --task-name "Manage Collections Scoring and Strategy Assignments" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Collections Scoring and Strategy Assignment Matrix. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.
- `You must enter the Business Unit attribute` / `... the Profile Class attribute` (`FND_CMN_REQ_ATTRIB_API_SERV3`) = `Name` / `Name1` empty. A refused row creates nothing (VERIFIED by an export); fix the row and import again with a NEW NAME.
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped while waiting; the import still runs. **Never import again.** Wait 2 minutes, then fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_IEX_MANAGE_COLLECTIONS_SCORING_AND_STRATEGIES_ASSIGNMENTS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt" > "<RUN>/recover.out" 2>&1` and read it with the `read_import_log.py` line.

## Step 4. Read back
Export again (Step 1 with `exp1` replaced by `exp2` everywhere), then:
```bash
export PYTHONUTF8=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX>
```
Pass (VERIFIED) = `ORA_IEX_STRATEGY_ASSIGNMENT_MATRIX.csv: ... added 1, removed or changed 0` with your row (`EnabledFlag: N`, `Name: <BU>`, `Name1: <PCLASS>`) and `RESULT: only prefix rows added, nothing removed or changed`. No REST resource was tried for this object; the export compare is the proof.

## Rules and limits
1. A test loads `EnabledFlag N` only. An enabled assignment for a business unit and profile class changes which strategy delinquent customers of that unit get.
2. New names only; never send a row with an existing `StrategyAssignMatrixName`. There is no delete by CSV.
3. Tested with the bill-to level, a seeded score and group, one business unit and profile class `DEFAULT`; amount ranges and pre-delinquency are GUESS. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Try | Row | Result |
|---|---|---|
| 1 | `GAPFILL_AB_AR9_SA1`, no `Name`, no `Name1` | refused: Business Unit required (ProcessId 100004743594650); export: nothing created |
| 2 | `GAPFILL_AB_AR9_SA2`, `Name` = a business unit | refused: Profile Class required (ProcessId 100004744562854); export: nothing created |
| 3 | `GAPFILL_AB_AR9_SA3`, `Name` = business unit, `Name1` = `DEFAULT`, level `IEX_BILLTO`, `Bill-To Scoring`, `Bill To Collections Strategy Group`, EnabledFlag N | PASS: ProcessId 100004743594760; export 3 -> 4 rows, added 1, removed or changed 0 |
