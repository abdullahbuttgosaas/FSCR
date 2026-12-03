# Manage Close Monitor Setup (GL_MANAGE_CLOSE_MONITOR_SETUP) - FSM CSV (not loaded: no own ledger set)

## What it is and when to use
Close Monitor shows the period close status of a ledger set. This setup ties a ledger set to a contact person (the person
shown as close contact for that ledger set). One CSV row = ledger set name + person number. Use this skill to add a
contact to a ledger set YOU own. Attaching a contact to someone else's ledger set changes their close monitor: do not.
Status: export VERIFIED; import NOT run (no test ledger set existed), so the Build/Import/Read back steps are GUESS.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ |
| `<PROJECT_ROOT>` | FSCR project with an active, bound Run Book that holds "Manage Close Monitor Setup" |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root |
| `<PREFIX>` | your test prefix |
| `<LEDGER_SET>` | name of a ledger set you created, starting with `<PREFIX>` |
| `<PERSON_NUMBER>` | person number of the contact (never a name); reuse only a number already in the export |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (Windows: `python`). First `mkdir -p <RUN>`. One export ZIP per folder
(`<RUN>/before`, `<RUN>/after`). The export file name holds the environment name: never share it. Never print or save
person names; the CSV holds only the person number.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login).

## Prerequisites
1. A ledger set of your own. Read-only check (ledger sets have `LedgerTypeCode` `S`):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/ledgersLOV --query limit=500 --query onlyData=true --token-cache auto --no-open-browser > <RUN>/ledgers.json`
   then list only names with `LedgerTypeCode` = `S` that start with `<PREFIX>`. Must be 1 or more. VERIFIED (the resource
   returns ledgers `L` and ledger sets `S`). Note: `fields=` with unknown names returns HTTP 400; use `onlyData=true`.
   If none: create one first with the task "Manage Ledger Sets" (GL_MANAGE_LEDGER_SETS; its own skill), or stop.
2. `<PERSON_NUMBER>`: reuse the person number of the existing row in the before export (do not look up other people).
3. Import route: `<PROJECT_ROOT>` holding the task "Manage Close Monitor Setup".

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_CLOSE_MONITOR_SETUP --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `ORA_GL_CLOSE_MONITOR.csv`, columns `Name` (ledger set name), `PersonNumber`, plus who/when columns.
Look: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 3` (hides user names).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <LEDGER_SET>` prints no `row:`
line (the ledger set has no contact yet; key is GUESS = Name, possibly Name + PersonNumber).

## Build rows (GUESS)
`<RUN>/rows.json`:
```json
{"ORA_GL_CLOSE_MONITOR.csv": [{"Name": "<LEDGER_SET>", "PersonNumber": "<PERSON_NUMBER>"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --out <RUN>/cm.zip`
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/cm.zip --match <PREFIX>` shows 1 row.

## Import (GUESS)
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/cm.zip --project-root <PROJECT_ROOT> --task-name "Manage Close Monitor Setup" --run-dir <RUN>/import`
Expected: status contains `Succeeded` (written with an icon), 0 failed; keep `fsm_process_id`. Never import a ZIP twice.

## Read back (GUESS)
Export again to `<RUN>/after` (same command), then
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
Expected last line: `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.

## Rules and limits
- Only your own ledger set. A row on an existing ledger set changes that ledger set's close monitor contact: UNSAFE.
- Never put the existing row in the ZIP (merge by key = update). No PATCH/DELETE.
- Person values: number only, never names.

## Worked example
Before export: 1 existing row (another tester's ledger set). ledgersLOV: 3 ledger sets, none with the test prefix ->
not loaded (UNSAFE without an own ledger set).
