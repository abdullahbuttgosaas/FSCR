# Manage Dunning Configurations (IEX_MANAGE_DUNNING_CONFIGURATIONS): create a dunning configuration by FSM CSV import

## What it is and when to use
A dunning configuration (dunning plan) decides when and with which letter customers are reminded of overdue items,
either by aging bucket (aged) or by days since the last letter (staged). Use this skill to create a NEW, disabled
staged dunning configuration through the setup task's FSM CSV import, with no screen work. It never changes an
existing configuration. Oracle has no public REST resource for dunning configurations: the FSM export is the
read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new configuration name, starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<SET>` | the reference data set code, for example `COMMON` |
| `<START>` | start date, `YYYY-MM-DD` |
| `<TEMPLATE>` | a dunning letter template name copied from an existing detail row (seen: Soft, Medium, Hard, Final Dunning Letter) |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. A dunning letter template must exist; take its name from `IEX_DUN_CONF_DETAIL.csv` (TemplateName). VERIFIED
2. An aged configuration also needs an aging method (BucketName; see the Manage Aging Methods gap skill). This skill
   makes a staged one, which needs none. VERIFIED (staged)

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IEX_MANAGE_DUNNING_CONFIGURATIONS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `IEX_DUNNING_PLAN.csv` (Name, Description, StartDate, EndDate, EnabledFlag, AgedStagedFlag
`A`/`S`, IncludeCurrent, IncludeDisputed, IncludeTrxCopy, IncludeCreditMemo, BucketName, SetCode ...),
`IEX_DUN_CONF_DETAIL.csv` (stages or buckets with the letter: StageNumber, BucketSequenceNum, WaitDays, CallbackFlag,
CallbackDays, XdoTemplateId, TemplateName ...) and `IEX_DUNNING_PLAN_TRANSLATION.csv`. VERIFIED Check that `<NAME>` is
not already in `IEX_DUNNING_PLAN.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"IEX_DUNNING_PLAN.csv": [{"Name": "<NAME>", "Description": "<PREFIX> test staged dunning", "StartDate": "<START>",
   "EnabledFlag": "N", "AgedStagedFlag": "S", "IncludeCurrent": "Y", "IncludeTrxCopy": "N", "SetCode": "<SET>"}],
 "IEX_DUN_CONF_DETAIL.csv": [{"IEX_DUNNING_PLAN.Name": "<NAME>", "StageNumber": "1", "CallbackFlag": "N",
   "CallbackDays": "0", "WaitDays": "0", "TemplateName": "<TEMPLATE>"}],
 "IEX_DUNNING_PLAN_TRANSLATION.csv": [{"IEX_DUNNING_PLAN.Name": "<NAME>", "Name": "<NAME>",
   "Description": "<PREFIX> test staged dunning", "Language": "US", "SourceLang": "US"}]}
```
- `EnabledFlag` `N` keeps the test configuration out of dunning runs. VERIFIED (N)
- Leave `XdoTemplateId` empty and give only `TemplateName`: the detail row loaded and read back with the name.
  Never copy an internal ID from an export. VERIFIED
- One detail row per stage (StageNumber 1, 2 ... with WaitDays). VERIFIED (one stage)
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
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code IEX_MANAGE_DUNNING_CONFIGURATIONS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "DunningPlan ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed: 0".
The log counts only the plan; the compare shows the detail and translation rows. VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IEX_MANAGE_DUNNING_CONFIGURATIONS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `IEX_DUNNING_PLAN.csv`, `IEX_DUN_CONF_DETAIL.csv` and `IEX_DUNNING_PLAN_TRANSLATION.csv` each `added 1`, all
with `<NAME>`, nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose name (and set) already exists would update that record: never send one.
- Name length: 15 characters loaded; longer names were not tried (`--max-len Name=15`). GUESS for longer names.

## Worked example
Created `FSCRT_AM_GF_DN1` (staged, disabled, one stage with Soft Dunning Letter): import ProcessId 100004744494609;
after-export: 1 plan, 1 detail and 1 translation added, 0 removed or changed. VERIFIED
