# Manage Collections Strategy Tasks (ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS): create a collections strategy task by FSM CSV import

## What it is and when to use
A collections strategy task is one step of a collections strategy (a call, a visit, a dunning letter...) with its
wait times and priority. Strategies (another task) are built from these tasks. Use this skill to create a NEW task
through the setup task's FSM CSV import, with no screen work. It never changes an existing task. Oracle has no public
REST resource for strategy tasks: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new strategy task name, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. A strategy task is stand-alone. VERIFIED
2. Copy the codes from a seeded manual task in the export (for example "Soft Customer Call"): CategoryType `CALL`,
   WorkType `MANUAL`, PriorityType `HIGH`, time units `DAY`/`HR`, flags `Y`/`N`. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 2 CSVs: `ORA_IEX_STRATEGY_TASK.csv` (36 columns: Name, CategoryType, WorkType, PriorityType, wait
times and units, flags, template and program columns) and `ORA_IEX_STRATEGY_TASK_TRANSLATION.csv`
(ORA_IEX_STRATEGY_TASK.Name, Name, Description, Language, SourceLang). VERIFIED Check that `<NAME>` is not already in
`ORA_IEX_STRATEGY_TASK.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"ORA_IEX_STRATEGY_TASK.csv": [{"Name": "<NAME>", "CategoryType": "CALL", "ClosureTimeLimit": "0",
   "ClosureTimeUom": "DAY", "Description": "<PREFIX> test strategy task", "EnabledFlag": "Y", "EscalateYn": "N",
   "ExecutionTimeUom": "DAY", "NotifyYn": "N", "OptionWaitTime": "0", "OptionWaitTimeUom": "DAY", "OptionalYn": "N",
   "PostExecutionWait": "0", "PreExecutionWait": "1", "PriorityType": "HIGH", "ScheduleUom": "HR",
   "ScheduleWait": "1", "WorkType": "MANUAL"}],
 "ORA_IEX_STRATEGY_TASK_TRANSLATION.csv": [{"ORA_IEX_STRATEGY_TASK.Name": "<NAME>", "Name": "<NAME>",
   "Description": "<PREFIX> test strategy task", "Language": "US", "SourceLang": "US"}]}
```
- Send the base-language translation row (Language = SourceLang = `US`) with the same Name and Description. VERIFIED
- A MANUAL call task needs no template or program: leave the template, program, request, competence and workflow
  columns empty, as on the seeded manual tasks; never copy an internal ID. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len Name=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "StrategyWorkItem ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `ORA_IEX_STRATEGY_TASK.csv ... added 1` and `ORA_IEX_STRATEGY_TASK_TRANSLATION.csv ... added 1`, both with
`<NAME>`, nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose name (and set) already exists would update that record: never send one.
- Name length: 15 characters loaded; longer names were not tried (`--max-len Name=15`). GUESS for longer names.
- Tasks of other types (dunning, automatic) need a template or program that this skill does not cover. GUESS

## Worked example
Created `FSCRT_AM_GF_ST1` (manual call task, high priority): import ProcessId 100004744444731; after-export: 1 task
and 1 translation added, 0 removed or changed. VERIFIED
