# Manage Collections Scoring (ORA_IEX_MANAGE_COLLECTIONS_SCORING): create a collections scoring formula by FSM CSV import

## What it is and when to use
A collections scoring formula (score) rates customers, accounts or transactions, for example to decide the
delinquency status of a transaction. Use this skill to create a NEW, disabled score through the setup task's FSM CSV
import by copying the rows of an existing score under a new name, with no screen work. It never changes an existing
score. The FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new score name (ScoreName), starting with `<PREFIX>`, at most 15 characters |
| `<SOURCE>` | the name of an existing score to copy, as shown in `ORA_IEX_SCORE.csv` |
| `<DATE>` | valid-from date, YYYY-MM-DD |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. The copy reuses the source score's components (scoring data points) by name. VERIFIED
2. The new score is created disabled (`EnabledFlag` N), so no scoring process uses it. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_SCORING --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 6 CSVs, all children keyed by `ORA_IEX_SCORE.ScoreName`: `ORA_IEX_SCORE.csv` (the score),
`ORA_COLLECTIONS_SCORING_COMPONENTS.csv`, `ORA_COLLECTIONS_SCORING_OBJECT_FILTER.csv`, `ORA_IEX_SCORE_STATUS.csv`
(score range to delinquency status), `ORA_IEX_SCORE_COMPONENT_DTL.csv` (value ranges per component) and
`ORA_IEX_SCORE_COMP_PARAM.csv`. VERIFIED Pick a `<SOURCE>` with a small number of rows; check `<NAME>` is new.

## Build rows
Make rows.json by copying every row of `<SOURCE>` and renaming it (one command):
```
python <SKILL_DIR>/scripts/copy_record_rows.py --export <RUN>/before/<zip> --key ORA_IEX_SCORE.csv=ScoreName ORA_COLLECTIONS_SCORING_COMPONENTS.csv=ORA_IEX_SCORE.ScoreName ORA_COLLECTIONS_SCORING_OBJECT_FILTER.csv=ORA_IEX_SCORE.ScoreName ORA_IEX_SCORE_STATUS.csv=ORA_IEX_SCORE.ScoreName ORA_IEX_SCORE_COMPONENT_DTL.csv=ORA_IEX_SCORE.ScoreName ORA_IEX_SCORE_COMP_PARAM.csv=ORA_IEX_SCORE.ScoreName --from "<SOURCE>" --to <NAME> --set ORA_IEX_SCORE.csv:EnabledFlag=N "ORA_IEX_SCORE.csv:ScoreDescription=<NAME> test score" ORA_IEX_SCORE.csv:ValidFromDt=<DATE> --out <RUN>/rows.json
```
- It copies only non-empty, non-audit values and replaces every cell equal to `<SOURCE>` with `<NAME>`, so the
  object filter that is named after the score (type IEXSCORE) is renamed too. VERIFIED
- Object filters of other types (for example IEXSTRAT, a strategy filter) keep their own names. GUESS (the source
  tried had only the IEXSCORE filter)
- Dates: write YYYY-MM-DD; the export shows YYYY/MM/DD. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len ScoreName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_SCORING --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "IEXScore ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed: 0".
(Child rows are counted under the score.) VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_IEX_MANAGE_COLLECTIONS_SCORING --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `ORA_IEX_SCORE.csv added 1` and each child CSV added the same number of rows the source has, all with
`<NAME>`. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Name length: 15 characters loaded (`--max-len ScoreName=15`). GUESS for longer.
- Keep `EnabledFlag` N. Enabling a test score could change customer scoring: do not.

## Worked example
Copied "Quick Delinquency Status Determination" to `FSCRT_AM_GF_CS1` (disabled): import ProcessId
100004744527685; after-export: 1 score, 1 component, 1 object filter, 2 statuses, 2 component details added,
0 removed or changed. VERIFIED
