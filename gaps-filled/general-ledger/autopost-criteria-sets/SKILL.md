# Manage AutoPost Criteria Sets (GL_MANAGE_AUTOMATIC_POSTING_CRITERIA_SETS) - FSM CSV

## What it is and when to use
An AutoPost criteria set lists which journals (ledger, source, category, period, balance type) the AutoPost process
posts, by priority. Use this skill to create a NEW criteria set with its criteria lines through the FSM CSV import.
It never updates an existing set. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds "Manage AutoPost Criteria Sets" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new set name (16 characters loaded fine; limit not checked) | `MYCO_POST_ACTUALS` |
| `<DESC>` | description | |
| `<ENABLED>` | `Y` active, `N` inactive. Use `N` while testing so nobody's AutoPost run picks it up | `N` |
| `<LEDGER>` | ledger name or `ALL` | `ALL` |
| `<SOURCE>` / `<CATEGORY>` | journal source / category name, or `ALL` | `ALL` |
| `<PERIOD>` | accounting period name or `ALL` | `ALL` |
| `<BAL>` | balance type: `A` actual (VERIFIED); `B` budget, `E` encumbrance (GUESS) | `A` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. FSCR names each export ZIP `<environment name>_setup_task_csv_export_<task>_<number>.zip`; below it is written `<RUN>/before/*.zip`. The file name names the environment: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`; a REST read below does not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in with their own login). A sign-in lasts about an hour; on 401/403 sign in again.

## Prerequisites
1. Ledger, source, category and period named in a criteria line must exist, unless you use `ALL`. Read names live:
   source and category with the REST LOVs `journalSourcesLOV` / `journalCategoriesLOV` (see the journal-sources and
   journal-categories skills), ledgers with `/fscmRestApi/resources/11.13.18.05/ledgersLOV`. With `ALL` there is no prerequisite. VERIFIED for ALL.
2. Import route: FSCR project with an active Run Book holding the task (as in the journal-categories skill).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_AUTOMATIC_POSTING_CRITERIA_SETS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Name check (right after this export): `GL_AUTO_POST_SET_DEF.csv` must not hold `<CODE>` (`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints the file summaries but no `row:` line).
Files: `GL_AUTO_POST_SET_DEF.csv` (set header) and `ORA_GL_AUTO_POST_SET_OPTION_DEF.csv` (criteria lines; parent column
`GL_AUTO_POST_SET_DEF.AutopostSetName`).

## Build rows
`<RUN>/rows.json` (one header row, one row per criteria line; PostingPriority 1 = first):
```json
{"GL_AUTO_POST_SET_DEF.csv": [{"AutopostSetName": "<CODE>", "SubmitAllPrioritiesFlag": "Y", "EnabledFlag": "<ENABLED>", "SecurityFlag": "Y", "SubmitApprovalAsCreator": "N", "Description": "<DESC>"}],
 "ORA_GL_AUTO_POST_SET_OPTION_DEF.csv": [{"GL_AUTO_POST_SET_DEF.AutopostSetName": "<CODE>", "ActualFlag": "<BAL>", "LedgerNameTrans": "<LEDGER>", "JeSourceKeyTrans": "<SOURCE>", "JeCategoryKeyTrans": "<CATEGORY>", "PeriodName": "<PERIOD>", "AllLiteralTrans": "ALL", "PostingPriority": "1"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Before importing, check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows only your rows.
The Task Hook steps inside the import need no typing.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage AutoPost Criteria Sets" --run-dir <RUN>/import`
Expected: Succeeded, 2 loaded (header + line), 0 failed. Keep `fsm_process_id`. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_AUTOMATIC_POSTING_CRITERIA_SETS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   (both arguments are ZIP files). The last line must end with `-> PASS` and show `removed_or_changed_existing_rows=0`.
   Expected: `added_prefix_rows=2` (one header row, one criteria line); row counts go from N to N+1 in each CSV.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows your values.
No REST resource for AutoPost sets was found; the export is the proof. The process log counts the AutomaticPostingSet
object as "1 rows" while the loader says 2 loaded (header + line): both are right.
`import_result.json` writes the status with an icon (`"✅ Succeeded"`): match on the word, not the whole value.
When you show export rows, leave out CreatedBy/LastUpdatedBy (they hold user names).

## Rules and limits
- New sets only; never put an existing set's row in the ZIP.
- An enabled set with `ALL` everywhere posts every unposted journal of every ledger when someone runs AutoPost with it.
  Test with `<ENABLED>` = `N`.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_AP1` (disabled, ALL, actual, priority 1) -> FSM ProcessId 4489748, Succeeded 2/2; compare PASS.
Fresh test `FSCRT_SS_GF_AP1F` -> ProcessId 4489795, PASS.
