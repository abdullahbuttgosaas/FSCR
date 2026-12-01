# Manage Journal Sources (GL_MANAGE_JOURNAL_SOURCES) - FSM CSV

## What it is and when to use
A journal source says where a journal comes from (Manual, Spreadsheet, Payables ...). Use this skill to create a
NEW journal source through the FSM setup task CSV import. It never updates an existing source. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project `project/<id>` with an active, bound Run Book that holds the task "Manage Journal Sources" | |
| `<RUN>` | an absolute run folder OUTSIDE the FSCR root (exports hold user names) | |
| `<CODE>` | new source name, upper case, letters/digits/underscore, max 25 characters (GUESS; 16 characters loaded fine) | `MYCO_LEGACY_FEED` |
| `<DESC>` | description | |
| `<APPROVAL>` | `N` (no journal approval) or `Y` (journals from this source need approval) | `N` |
| `<EFFDATE>` | effective date rule: `R` reject, `F` fail, `L` leave alone (Oracle's Effective Date Rule; GUESS for F/L, R VERIFIED) | `R` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. FSCR names each export ZIP `<environment name>_setup_task_csv_export_<task>_<number>.zip`; below it is written `<RUN>/before/*.zip`. The file name names the environment: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`; a REST read below does not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in with their own login). A sign-in lasts about an hour; on 401/403 sign in again.

## Prerequisites
1. None for the source itself (stand-alone record). VERIFIED.
2. Import route: an FSCR project with an active Run Book that holds the task "Manage Journal Sources"
   (`runID` in `core/data-loader/config/env.properties`; `runbook_control.status = active` in the project state).
3. Name free (read-only):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/journalSourcesLOV --query "q=UserJeSourceName=<CODE>" --token-cache auto --no-open-browser`
   must return `"items": []`.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_JOURNAL_SOURCES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip`
Expected files: `GL_JOURNAL_SOURCE_DEF.csv`, `GL_JOURNAL_SOURCE_DEF_TRANSLATION.csv`.

## Build rows
`<RUN>/rows.json`:
```json
{"GL_JOURNAL_SOURCE_DEF.csv": [{"JeSourceName": "<CODE>", "UserJeSourceName": "<CODE>", "JeSourceKey": "<CODE>", "OverrideEditsFlag": "N", "JournalReferenceFlag": "N", "JournalApprovalFlag": "<APPROVAL>", "ImportUsingKeyFlag": "N", "EffectiveDateRuleCode": "<EFFDATE>", "SingleCurrencyJournalFlag": "N", "Description": "<DESC>"}],
 "GL_JOURNAL_SOURCE_DEF_TRANSLATION.csv": [{"GL_JOURNAL_SOURCE_DEF.JeSourceName": "<CODE>", "JeSourceName": "<CODE>", "UserJeSourceName": "<CODE>", "Language": "US", "SourceLang": "US", "Description": "<DESC>"}]}
```
Flags are Y/N. Columns you leave out stay empty and Oracle uses its default. Screen options map to columns (GUESS from the
column names): Freeze Journals -> `OverrideEditsFlag`, Import Journal References -> `JournalReferenceFlag`, Import Using Key ->
`ImportUsingKeyFlag`, Require Journal Approval -> `JournalApprovalFlag`. Copy values from an existing row in the export when unsure.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Before importing, check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows only your rows.
The Task Hook steps inside the import need no typing.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Journal Sources" --run-dir <RUN>/import`
Expected: Succeeded, 1 loaded, 0 failed; keep `fsm_process_id` from `<RUN>/import/import_result.json`.
Never import the same ZIP twice; after a dropped connection wait 2 minutes and read back (`--resume-id` re-reads a load).

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_JOURNAL_SOURCES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   (both arguments are ZIP files). The last line must end with `-> PASS` and show `removed_or_changed_existing_rows=0`.
   Expected: `added_prefix_rows=2` (one row in each CSV); row counts go from N to N+1.
3. REST: the GET of Prerequisite 3 now returns `"count": 1` with `<CODE>` and `<DESC>`. The LOV shows only names and
   description; check the flags (approval, effective date rule) in the after export:
   `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>`.
`import_result.json` writes the status with an icon (`"✅ Succeeded"`): match on the word, not the whole value.
When you show export rows, leave out CreatedBy/LastUpdatedBy (they hold user names).

## Rules and limits
- New sources only; never put an existing source's row in the ZIP (merge by key = update).
- Journal approval on a source matters only when the ledger has journal approval enabled.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Code `FSCRT_SS_GF_JS1` (approval N, rule R) -> FSM ProcessId 4489745, Succeeded 1/1; compare PASS; REST journalSourcesLOV
returned it. Fresh test `FSCRT_SS_GF_JS1F` -> ProcessId 4489798, PASS.
