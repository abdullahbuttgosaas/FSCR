# Smart Operations Configurations (ORA_WIE_SMART_OPERATIONS_CONFIGURATIONS): create a new workstation reason code by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Manufacturing module, 2026-12-03. Version 1.0.0.
Labels: **VERIFIED** = seen live (2026-12-03) · **GUESS** = not run live.

## What it is and when to use
Smart Operations Configurations holds the production execution settings used by smart manufacturing (workstation monitoring, OEE): per-plant execution parameters, per-work-center parameters, and **workstation reason codes** (why a workstation is down, idle or in use, and which loss category that counts as).
This skill creates ONE NEW workstation reason code (plus its US translation row) through the task's FSM CSV import. It never changes an existing reason code and never loads plant or work-center parameters (those are one row per existing plant: changing them changes how other people's plants behave).
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare and REST `workstationReasonCodes`. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/manufacturing/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new reason code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 30 characters (GUESS; 18 VERIFIED) |
| `<STATUS>` | workstation status code, read live (Prerequisite 1), for example `DOWN` |
| `<LOSS>` | loss category code, read live (Prerequisite 1), for example `AVAILABILITY_LOSS` |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`. In Git Bash also set `MSYS_NO_PATHCONV=1`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser with their own Oracle account; never type or print user
names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. The export and import commands below carry
`--token-cache auto --no-open-browser`; `rest_read.py` adds them itself. A sign-in lasts about an hour; on HTTP 401/403
or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED" if you may not).

Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user.
Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
1. Read valid status / loss category pairs live from the existing reason codes (seeded ones included):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" workstationReasonCodes limit=50 --fields ReasonCode,WorkstationStatusCode,LossCategoryCode
```
Take `<STATUS>` and `<LOSS>` from one row (VERIFIED pairs: `DOWN` + `AVAILABILITY_LOSS`, `IDLE` + `AVAILABILITY_LOSS`, `IN_USE` + `NOT_A_LOSS`, `DOWN` + `BREAK`). Use `DOWN` + `AVAILABILITY_LOSS` if unsure.
2. Check that `<NAME>` is free:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" workstationReasonCodes "q=ReasonCode='<NAME>'" --fields ReasonCode
```
Want `count 0`. (The same read with a code from Prerequisite 1 must show `count 1`: that proves the filter works.)

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_WIE_SMART_OPERATIONS_CONFIGURATIONS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `ORA_WIE_PRODUCTION_EXECUTION_PARAMETER.csv`, `ORA_WIE_PRODUCTION_EXECUTION_WORK_CENTER_PARAMETER.csv`, `ORA_WIE_WORKSTATION_REASON_CODE.csv` (columns `ReasonCode, ReasonCodeName, WorkstationStatusCode, LossCategoryCode, InactiveDate, ResourceActivityCode`) and `ORA_WIE_WORKSTATION_REASON_CODE_TRANSLATION.csv`. The reason code file lists only codes people added (seeded codes such as `RUN` or `SETUP` are not in it, VERIFIED), so it can be short or empty.
With `--grep` the script prints per file its name, row count and columns, plus a `row:` line only for rows containing `<NAME>`. A `row:` line whose code equals `<NAME>` means the name is taken: pick another.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "ORA_WIE_WORKSTATION_REASON_CODE.csv": [
    {"ReasonCode": "<NAME>", "ReasonCodeName": "<NAME> test stop", "WorkstationStatusCode": "<STATUS>", "LossCategoryCode": "<LOSS>"}
  ],
  "ORA_WIE_WORKSTATION_REASON_CODE_TRANSLATION.csv": [
    {"ORA_WIE_WORKSTATION_REASON_CODE.ReasonCode": "<NAME>", "Language": "US", "SourceLang": "US", "ReasonCodeName": "<NAME> test stop"}
  ]
}
```
Build the package (copies the export's metadata and every CSV header, writes only your rows; stops if a row has no `<PREFIX>` value):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len ReasonCode=30
```
It must print `wrote ... load.zip` with 1 row in each of the two reason code files and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_WIE_SMART_OPERATIONS_CONFIGURATIONS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`).
Success (VERIFIED): three business objects (Production Execution Parameter, Production Execution Work Center Parameter, Workstation Reason Code) each `Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, last line `IMPORT RESULT: OK (0 failed objects)`. The two parameter objects get no rows and do nothing. If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4.

## Step 4: Read back
1. Export again (same command as Step 1, output folder `<RUN>/export_after`; exactly one `*.zip`), then compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added once in `ORA_WIE_WORKSTATION_REASON_CODE.csv` and once in `ORA_WIE_WORKSTATION_REASON_CODE_TRANSLATION.csv`; the parameter files `added 0`. Other prefix rows made by other people after your before-export may also show as added; existing changed or missing must be 0.
2. REST (read only):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" workstationReasonCodes "q=ReasonCode='<NAME>'" --fields ReasonCode,ReasonCodeName,WorkstationStatusCode,LossCategoryCode
```
Expected (VERIFIED): `count 1` with your name, status and loss category.

## Rules and limits
- Create a NEW reason code only. Never send rows for `ORA_WIE_PRODUCTION_EXECUTION_PARAMETER` or `..._WORK_CENTER_PARAMETER`: they are one row per existing plant or work center, and a test would change targets and check-in rules for that plant (not tested; written here as GUESS only).
- New records only: never edit, re-send or delete an existing record; never import the full export.
- A test reason code stays (no delete by CSV); give it a name that says it is a test. To hide it later, a person can set `InactiveDate` on it (GUESS, not tried).
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, change one thing, confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_MF1_RC1` (`DOWN` + `AVAILABILITY_LOSS`), ProcessId 100004743559465: reason codes 2 -> 3, translations 2 -> 3, parameter files 0 -> 0, existing changed 0; REST `workstationReasonCodes` count 1.
