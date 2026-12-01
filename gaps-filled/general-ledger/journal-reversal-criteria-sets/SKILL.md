# Manage Journal Reversal Criteria Sets (GL_MANAGE_JOURNAL_REVERSAL_CRITERIA_SETS) - FSM CSV

## What it is and when to use
A journal reversal criteria set says, per journal category, how and when journals are reversed (method, period, date,
automatic reversal, automatic posting of the reversal). A ledger points to one set in Specify Ledger Options. Use this
skill to create a NEW criteria set through the FSM CSV import. It never updates an existing set or a ledger. VERIFIED.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds "Manage Journal Reversal Criteria Sets" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new set name (16 characters loaded fine) | `MYCO_REV_SET` |
| `<DESC>` | description | |
| `<CATEGORY>` | journal category key of the line you set (must exist; read it live) | `Other` |
| `<METHOD>` | `S` switch debit/credit (VERIFIED loaded); `C` change sign (VERIFIED as a stored value in Oracle's own default lines) | `S` |
| `<PERIOD>` | reversal period code: `NO_DEFAULT` (VERIFIED). Other codes exist in Oracle's lookup; codes we guessed were refused | `NO_DEFAULT` |
| `<AUTOREV>` / `<AUTOPOST>` | `Y`/`N`: reverse automatically / post the reversal automatically | `N` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. FSCR names each export ZIP `<environment name>_setup_task_csv_export_<task>_<number>.zip`; below it is written `<RUN>/before/*.zip`. The file name names the environment: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`; a REST read below does not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in with their own login). A sign-in lasts about an hour; on 401/403 sign in again.

## Prerequisites
1. The journal category of each line exists. Read it live:
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/journalCategoriesLOV --query "q=JeCategoryName=<CATEGORY>" --token-cache auto --no-open-browser`
   (one item). To use your own category, create it first with the journal-categories skill.
2. Import route: FSCR project with an active Run Book holding the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_JOURNAL_REVERSAL_CRITERIA_SETS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Name check (right after this export): `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints the file summaries but no `row:` line.
Files: `ORA_GL_AUTO_REVERSE_CRITERIA_DEF.csv` (set header) and `GL_AUTO_REVERSE_DEF.csv` (one row per category; parent
column `ORA_GL_AUTO_REVERSE_CRITERIA_DEF.CriteriaSetName`). Copy the valid code values (MethodCode, ReversalPeriodCode,
ReversalDateCode) from an existing set's rows when you need values other than the ones here.

## Build rows
`<RUN>/rows.json` (one header row, one line row; Oracle adds the other categories itself):
```json
{"ORA_GL_AUTO_REVERSE_CRITERIA_DEF.csv": [{"CriteriaSetName": "<CODE>", "CriteriaSetDesc": "<DESC>", "SecurityFlag": "Y", "HeaderFlag": "E"}],
 "GL_AUTO_REVERSE_DEF.csv": [{"ORA_GL_AUTO_REVERSE_CRITERIA_DEF.CriteriaSetName": "<CODE>", "JeCategoryKey": "<CATEGORY>", "MethodCode": "<METHOD>", "ReversalPeriodCode": "<PERIOD>", "AutoreverseFlag": "<AUTOREV>", "AutopostReversalFlag": "<AUTOPOST>", "AutorevUIFlag": "N"}]}
```
Leave `ReversalDateCode` empty with `NO_DEFAULT`: a date code we guessed was refused (VERIFIED refusal).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Before importing, check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows only your rows.
The Task Hook steps inside the import need no typing.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Journal Reversal Criteria Sets" --run-dir <RUN>/import`
Expected: Succeeded, 2 loaded, 0 failed. Keep `fsm_process_id`. Never import the same ZIP twice.
On a refusal: read the messages in `import_result.json` (`log_messages`). Note: Oracle may create the set header and its
default category rows even when your line row is refused; check with an export before a second try, and on a retry use a
new `<CODE>`.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_JOURNAL_REVERSAL_CRITERIA_SETS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   (both arguments are ZIP files). The last line must end with `-> PASS` and show `removed_or_changed_existing_rows=0`.
   Expected: `added_prefix_rows` = 1 (header) + one line per journal category (Oracle fills every category with its
   default; count the categories with journalCategoriesLOV). `added other` above 0 is fine only when those rows belong to a
   journal category created by someone between your two exports (Oracle then adds a line for it to every set).
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows your line with your values.
`import_result.json` writes the status with an icon (`"✅ Succeeded"`): match on the word, not the whole value.
When you show export rows, leave out CreatedBy/LastUpdatedBy (they hold user names).

## Rules and limits
- New sets only; never put an existing set's row in the ZIP. Do not assign the set to a ledger here (that changes a shared ledger).
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_RV1` (line Other, S, NO_DEFAULT, N, N) -> FSM ProcessId 4489747, Succeeded 2/2; compare PASS
(`added_prefix_rows=157`: header + 156 category lines, 0 changed). Fresh test `FSCRT_SS_GF_RV1F` -> ProcessId 4489799, PASS; `FSCRT_SS_GF_RV1R` -> ProcessId 4489833, PASS
(`added_prefix_rows=158`, because one more category existed by then). The number grows with the category count: it is
not a fixed target. The process log counts the AutorevCriteriaSet object as "1 rows" while the loader says 2 loaded: both are right.
