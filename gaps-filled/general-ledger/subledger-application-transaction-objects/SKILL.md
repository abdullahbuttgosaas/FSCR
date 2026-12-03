# Manage Subledger Application Transaction Objects (XLA_MANAGE_SUBLEDGER_APPLICATION_TRANSACTION_OBJECTS) - FSM CSV

Status: NOT LOADED LIVE. The file layout is VERIFIED from the export; every load step is a GUESS. The blocker is
explained under "Rules and limits".

## What it is and when to use
A transaction object is a database table or view that holds a subledger application's transaction data, in the form
Create Accounting reads, for one event class. Each event class needs at least one header transaction object; line and
MLS (translated) objects are optional, and reference objects can be joined to a transaction object. Use this skill to
register a NEW transaction object on YOUR OWN custom subledger application through the FSM setup task CSV import. It
never updates an existing object or another application.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Subledger Application Transaction Objects" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PREFIX>` | your test prefix | `MYCO_` |
| `<APP>` | short name of your own custom subledger application (subledger-application skill) | `MYCO_SLA1` |
| `<EC>` / `<ENT>` / `<GRP>` | event class, its entity code and its event class group in `<APP>` | `MANUAL` / `MANUAL` / `MANUAL` |
| `<OBJ>` | database table or view name. It must exist in the database and follow Oracle's transaction object rules. No value documented by Oracle or present in any export was found (see Rules and limits) | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder; its name holds the environment name, which the
export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Your own custom application `<APP>` exists (subledger-application skill; VERIFIED that it can be created).
2. A database object name `<OBJ>` that Oracle documents for this purpose. NOT FOUND: the Oracle page "Manage Transaction
   Objects" describes header, line and MLS objects and their primary keys, but names no object; no export of this
   environment holds a transaction object row or a source with a table name. In a cloud service customers cannot
   create tables or views. GUESS: without such a name this task cannot be completed.
3. Import route: an FSCR project with an active Run Book that holds the task. VERIFIED (the task is in the Run Book).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_APPLICATION_TRANSACTION_OBJECTS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
VERIFIED: it exports the same 26 files as "Manage Subledger Application" (see that skill). The object lives in
`XLA_TRANSACTION_OBJECT.csv`, child of the event class options, path
SubledgerApplication > ProcessCategory > EventClassAttr > ExtractObject. Columns (VERIFIED):
`XLA_SUBLEDGER.ApplicationShortName`, `ORA_XLA_PROCESS_CATEGORY.EventClassGroupCode`, `ORA_XLA_PROCESS_CATEGORY.Name`,
`ORA_EVENT_CLASS_ATTRS.EntityCode`, `ORA_EVENT_CLASS_ATTRS.EventClassCode`, `ApplicationShortName`, `EntityCode`,
`EventClassCode`, `ObjectName`, `AlwaysPopulatedFlag`, `ObjectTypeCode`, `ViewDefinition`, `IncompatibleView`
(boolean), `OverrideColumnMapping`, plus who-columns. Reference objects go in `XLA_REFERENCE_OBJECT.csv` (parent
columns `XLA_TRANSACTION_OBJECT.*`). In the tested environment the file had 0 rows (no example to copy).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <APP>` must show your
application rows; `--match <OBJ>` must print no `row:` line in `XLA_TRANSACTION_OBJECT.csv`.

## Build rows (GUESS)
Child rows need their parents in the same ZIP. Copy your own application's rows unchanged (never another
application's): `XLA_SUBLEDGER.csv` (your `<APP>` row), `ORA_XLA_PROCESS_CATEGORY.csv` (`<GRP>`),
`ORA_EVENT_CLASS_ATTRS.csv` (`<EC>`), with who-columns emptied; then add:
```json
{"XLA_TRANSACTION_OBJECT.csv": [{
  "XLA_SUBLEDGER.ApplicationShortName": "<APP>", "ORA_XLA_PROCESS_CATEGORY.EventClassGroupCode": "<GRP>",
  "ORA_XLA_PROCESS_CATEGORY.Name": "<group name>", "ORA_EVENT_CLASS_ATTRS.EntityCode": "<ENT>",
  "ORA_EVENT_CLASS_ATTRS.EventClassCode": "<EC>", "ApplicationShortName": "<APP>", "EntityCode": "<ENT>",
  "EventClassCode": "<EC>", "ObjectName": "<OBJ>", "ObjectTypeCode": "HEADER", "AlwaysPopulatedFlag": "Y"}]}
```
`ObjectTypeCode` values (GUESS from the Oracle page: header, line, MLS header, MLS line) and `AlwaysPopulatedFlag`
were never seen in a row. Build with
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --out <RUN>/obj.zip`

## Import (GUESS)
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/obj.zip --project-root <PROJECT_ROOT> --task-name "Manage Subledger Application Transaction Objects" --run-dir <RUN>/import`
Expected: status contains `Succeeded` (written with an icon). Never import the same ZIP twice.

## Read back (GUESS)
1. Export again to `<RUN>/after` (same command as above).
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
   expected last line `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS` (only the new object row;
   the re-sent parent rows are unchanged).

## Rules and limits
- Only on your own custom application; never put another application's rows in the ZIP.
- Blocker (why this was not loaded): `ObjectName` must be a real database table or view. No Oracle-documented name and
  no name in any export was found; inventing one, or pointing your application at another product's internal view, is
  not safe. VERIFIED related fact: Oracle also refuses any event class other than Manual / Third-Party Merge without a
  transaction view (`XLA_AB_INVALID_TRX_VIEW_NAME`, see the subledger-application skill), so the same view problem
  blocks custom event classes.
- What would make it testable: an Oracle-documented object name for custom subledgers (for example one generated by the
  "Create Subledger Application Setups in Spreadsheet" task, GUESS), or an environment where such an object exists.
- There is no delete through this route.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
None loaded. Test application `FSCRT_SS_GF_SA2` (created with the subledger-application skill, FSM ProcessId 4509773)
was ready; the load was not attempted because no safe `ObjectName` exists.
