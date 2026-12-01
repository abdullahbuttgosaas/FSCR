# Manage Journal Categories (GL_MANAGE_JOURNAL_CATEGORIES) - FSM CSV

## What it is and when to use
A journal category says what kind of entry a journal is (Accrual, Payments, Adjustment ...). Use this skill
to create a NEW journal category through the FSM setup task CSV import, without the setup screen. It never
updates an existing category. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project `project/<id>` with an active, bound Run Book that holds the task "Manage Journal Categories" | |
| `<RUN>` | an absolute run folder OUTSIDE the FSCR root (exports hold user names) | |
| `<CODE>` | the new category name, upper case, letters/digits/underscore, max 25 characters (GUESS: the screen limit; 16 characters loaded fine) | `MYCO_ACCRUAL_ADJ` |
| `<DESC>` | description, max 240 characters (GUESS) | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. FSCR names each export ZIP `<environment name>_setup_task_csv_export_<task>_<number>.zip`; below it is written `<RUN>/before/*.zip`. The file name names the environment: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`; a REST read below does not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in with their own login). A sign-in lasts about an hour; on 401/403 sign in again.

## Prerequisites
1. None for the category itself (stand-alone record). VERIFIED.
2. For the import route: an FSCR project with an active Run Book that contains the task "Manage Journal Categories"
   (`runID` set in `core/data-loader/config/env.properties`). Check: `<PROJECT_ROOT>/state/project-state.json`
   has `runbook_control.status = active`.
3. Check the name is free (read-only): 
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/journalCategoriesLOV --query "q=UserJeCategoryName=<CODE>" --token-cache auto --no-open-browser`
   must return `"items": []`. If it exists, pick another name (never load over an existing one).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_JOURNAL_CATEGORIES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Look: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip`
Expected files: `GL_JOURNAL_CATEGORY_DEF.csv` and `GL_JOURNAL_CATEGORY_DEF_TRANSLATION.csv` (one row per category each).

## Build rows
Write `<RUN>/rows.json` (only your new record; three name columns hold the same value):
```json
{"GL_JOURNAL_CATEGORY_DEF.csv": [{"JeCategoryName": "<CODE>", "UserJeCategoryName": "<CODE>", "JeCategoryKey": "<CODE>", "Description": "<DESC>"}],
 "GL_JOURNAL_CATEGORY_DEF_TRANSLATION.csv": [{"GL_JOURNAL_CATEGORY_DEF.JeCategoryName": "<CODE>", "JeCategoryName": "<CODE>", "UserJeCategoryName": "<CODE>", "Language": "US", "SourceLang": "US", "Description": "<DESC>"}]}
```
Package (keeps every CSV header, writes only your rows, stamps the dates):
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`
(`--prefix` is any text every new row must hold; using `<CODE>` is fine.)
If your installation has more languages, add one translation row per installed language (GUESS; only US was tested).

## Import
Before importing, check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows only your rows.
The Task Hook steps inside the import need no typing.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Journal Categories" --run-dir <RUN>/import`
It runs FSCR's Data Loader: preflight, Task Hook preview + approval + archive check, upload, then waits and saves the
FSM process log. Keep the `fsm_process_id` from `<RUN>/import/import_result.json`. Expected: Succeeded, 1 loaded, 0 failed.
Never run the import twice for the same ZIP. If the connection drops after "uploaded", wait 2 minutes and read back.
To only re-read a finished load: add `--resume-id <the data_loader_request_id>`.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_JOURNAL_CATEGORIES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   (both arguments are ZIP files). The last line must end with `-> PASS` and show `removed_or_changed_existing_rows=0`.
   Expected: `added_prefix_rows=2` (one row in each CSV); row counts go from N to N+1.
3. REST: the GET of Prerequisite 3 now returns `"count": 1` with your `<CODE>` and `<DESC>` (ignore `links`).
4. Side effect (VERIFIED): Oracle adds one default line for the new category to EVERY journal reversal criteria set
   (task Manage Journal Reversal Criteria Sets). Those are new rows; no existing row changes.
`import_result.json` writes the status with an icon (`"✅ Succeeded"`): match on the word, not the whole value.
When you show export rows, leave out CreatedBy/LastUpdatedBy (they hold user names).

## Rules and limits
- New categories only. Never put an existing category's row in the ZIP: an FSM import merges by key and would update it.
- There is no delete through this route; a test category stays. Use clearly named test codes.
- Do not print tokens, server addresses or user names; the export metadata holds user names: keep `<RUN>` private.

## Worked example
Code `FSCRT_SS_GF_JC1` -> FSM ProcessId 4489746, Succeeded 1/1; compare PASS (`added_prefix_rows=2`, 0 changed);
REST journalCategoriesLOV returned the record. Fresh test `FSCRT_SS_GF_JC1F` -> ProcessId 4489802, PASS.
