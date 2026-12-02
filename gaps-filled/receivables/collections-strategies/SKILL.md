# Manage Collections Strategies (ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES): create a collections strategy by FSM CSV import

## What it is and when to use
A collections strategy is an ordered list of strategy tasks (calls, visits, letters) that Collections runs for a
delinquent customer, account or site. Strategies sit in strategy groups (one per level). Use this skill to create a
NEW, disabled strategy inside an existing group through the setup task's FSM CSV import, with no screen work. It never
changes the group or any existing strategy. Oracle has no public REST resource for strategies: the FSM export is the
read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new strategy name, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<GROUP>` | an existing strategy group name and its StrategyLevel, for example `Customer Collections Strategy Group` / `10` |
| `<TASK>` | an existing strategy task name (task Manage Collections Strategy Tasks; see the gap skill collections-strategy-tasks) |
| `<START>` | valid-from date, `YYYY-MM-DD` |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. A strategy task must exist. Create one with the gap skill `collections-strategy-tasks` or use one named in
   `ORA_IEX_STRATEGY_WORK_TEMPLATE.csv` (column Name). Check it exists in that task's export first. VERIFIED
2. The strategy group must exist; take it from `ORA_IEX_STRATEGY_TEMPLATE_GROUP.csv`. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 9 CSVs; this skill uses 4: `ORA_IEX_STRATEGY_TEMPLATE_GROUP.csv` (groups), `ORA_IEX_STRATEGY_TEMPLATE.csv`
(strategies, keyed by group level + group name + level + name), `ORA_COLLECTIONS_STRATEGY_TEMPLATE_TRANSLATED.csv`
and `ORA_IEX_STRATEGY_WORK_TEMPLATE.csv` (the tasks of each strategy, by task Name and WorkItemOrder). VERIFIED Check
that `<NAME>` is not already in `ORA_IEX_STRATEGY_TEMPLATE.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"ORA_IEX_STRATEGY_TEMPLATE_GROUP.csv": [{"_parent_unchanged": true, "StrategyLevel": "<GROUP level>",
   "GroupName": "<GROUP name>"}],
 "ORA_IEX_STRATEGY_TEMPLATE.csv": [{"ORA_IEX_STRATEGY_TEMPLATE_GROUP.StrategyLevel": "<GROUP level>",
   "ORA_IEX_STRATEGY_TEMPLATE_GROUP.GroupName": "<GROUP name>", "StrategyLevel": "<GROUP level>", "StrategyName": "<NAME>",
   "CategoryType": "DELINQUENT", "ChangeStrategyYn": "Y", "CheckListYn": "N", "EnabledFlag": "N", "StrategyRank": "99",
   "ValidFromDt": "<START>"}],
 "ORA_COLLECTIONS_STRATEGY_TEMPLATE_TRANSLATED.csv": [{"ORA_IEX_STRATEGY_TEMPLATE_GROUP.StrategyLevel": "<GROUP level>",
   "ORA_IEX_STRATEGY_TEMPLATE_GROUP.GroupName": "<GROUP name>", "ORA_IEX_STRATEGY_TEMPLATE.StrategyLevel": "<GROUP level>",
   "ORA_IEX_STRATEGY_TEMPLATE.StrategyName": "<NAME>", "Language": "US", "SourceLang": "US", "StrategyName": "<NAME>"}],
 "ORA_IEX_STRATEGY_WORK_TEMPLATE.csv": [{"ORA_IEX_STRATEGY_TEMPLATE_GROUP.StrategyLevel": "<GROUP level>",
   "ORA_IEX_STRATEGY_TEMPLATE_GROUP.GroupName": "<GROUP name>", "ORA_IEX_STRATEGY_TEMPLATE.StrategyLevel": "<GROUP level>",
   "ORA_IEX_STRATEGY_TEMPLATE.StrategyName": "<NAME>", "WorkItemOrder": "100", "Name": "<TASK>"}]}
```
- This is a hierarchical package: the new strategy is processed only when its parent group row is in the same ZIP.
  The `_parent_unchanged` row tells the builder to copy the existing group row exactly as exported (it must match one
  export row); the after-export must show the group file `added 0, removed or changed 0`. VERIFIED
- Give the task by `Name` only and leave `WorkItemTempId1` empty: Oracle filled the task's internal ID itself.
  Never copy an internal ID from an export. VERIFIED
- `EnabledFlag` `N` keeps the test strategy out of collections runs; rank 99 puts it after the seeded ones. VERIFIED (N)
- One work-template row per task, WorkItemOrder 100, 200 ... VERIFIED (one task)
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len StrategyName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "IEXStrategyTemplateGroups ... A total of 1 rows were processed. 0 rows of them failed" and "Total
Objects Failed: 0" (the log counts the group row). VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `ORA_IEX_STRATEGY_TEMPLATE.csv`, `ORA_COLLECTIONS_STRATEGY_TEMPLATE_TRANSLATED.csv` and
`ORA_IEX_STRATEGY_WORK_TEMPLATE.csv` each `added 1` with `<NAME>`, and `ORA_IEX_STRATEGY_TEMPLATE_GROUP.csv ... added 0,
removed or changed 0`. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. Never change the group row: it goes in exactly as exported, only so its child is processed.
- Name length: 15 characters loaded; longer names were not tried (`--max-len StrategyName=15`). GUESS for longer names.

## Worked example
Created `FSCRT_AM_GF_SG1` (disabled, in Customer Collections Strategy Group, one task FSCRT_AM_GF_ST1): import
ProcessId 100004743539174; after-export: 1 strategy, 1 translation, 1 work template added; group changed 0. VERIFIED
