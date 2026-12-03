# Manage Accounting Attributes (XLA_MANAGE_ACCOUNTING_ATTRIBUTES) - FSM CSV

Status: NOT LOADED (2 tries refused by Oracle, nothing created). The file layout and the refusals are VERIFIED; a
successful load is a GUESS. See "Rules and limits".

## What it is and when to use
An accounting attribute (for example `GL_DATE`, `ENTERED_CURRENCY_CODE`, `ENTERED_CURRENCY_AMOUNT`) is a value Create
Accounting needs on every journal. "Manage Accounting Attributes" assigns, per event class of a subledger application,
the source that supplies each attribute (the event class default). Use this skill to add a NEW assignment on an event
class of YOUR OWN custom subledger application through the FSM setup task CSV import. It never updates an existing
assignment or another application.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Accounting Attributes" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PREFIX>` | your test prefix | `MYCO_` |
| `<APP>` | short name of your own custom subledger application (subledger-application skill) | `MYCO_SLA1` |
| `<EC>` / `<ENT>` / `<GRP>` | event class, its entity and its event class group in `<APP>`. Must be a normal event class: Manual and Third-Party Merge are refused (VERIFIED) | |
| `<ATTR>` | accounting attribute code. Codes seen in exports (VERIFIED as codes): `GL_DATE`, `ENTERED_CURRENCY_CODE`, `ENTERED_CURRENCY_AMOUNT`, `EXCHANGE_DATE`, `EXCHANGE_RATE`, `EXCHANGE_RATE_TYPE`, `LEDGER_AMOUNT` | `GL_DATE` |
| `<SRC>` / `<SRCAPP>` / `<SRCTYPE>` | the source: code, its application, type (`S` standard, `Y` system). Seen in working journal entry rule sets for `GL_DATE`: `XLA_EVENT_DATE` / `XLA` / `Y` (VERIFIED as values) | `XLA_EVENT_DATE` / `XLA` / `Y` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, ...); its name holds the
environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Your own custom application `<APP>` (subledger-application skill; VERIFIED it can be created).
2. A normal event class `<EC>` in `<APP>`. BLOCKED: a new application only has Manual and Third-Party Merge, and both
   are refused for accounting attributes (`XLA_AAA_INVALID_APP_ECC`, VERIFIED). Adding a normal event class needs a
   transaction view (`XLA_AB_INVALID_TRX_VIEW_NAME`, VERIFIED), which a cloud customer cannot create.
3. Import route: an FSCR project with an active Run Book that holds the task. VERIFIED.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_ACCOUNTING_ATTRIBUTES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
VERIFIED: it exports the same 26 files as "Manage Subledger Application". The assignment lives in
`XLA_ACCOUNTING_ATTRIBUTE.csv`, child of the event class (path SubledgerApplication > ProcessCategory > EventClassAttr >
EventClass > EventClassAccountingAttribute). Columns (VERIFIED): `XLA_SUBLEDGER.ApplicationShortName`,
`ORA_XLA_PROCESS_CATEGORY.EventClassGroupCode`, `ORA_XLA_PROCESS_CATEGORY.Name`, `ORA_EVENT_CLASS_ATTRS.EntityCode`,
`ORA_EVENT_CLASS_ATTRS.EventClassCode`, `XLA_EVENT_CLASS.EntityCode`, `XLA_EVENT_CLASS.EventClassCode`,
`ApplicationShortName`, `EventClassCode`, `SourceApplicationShortName`, `SourceTypeCode`, `AccountingAttributeCode`,
`SourceCode`, `AssignmentLevelCodeTrans`, `AssignmentOwnerCode`, `DefaultFlag`, `SourceCodeChoiceTrans`,
`SourceOriginCode`, `userTrans`, plus who-columns. The source must be assigned to the event class:
`XLA_SOURCE_ASSIGNMENT.csv` (`EntityCode`, `EventClassCode`, `SourceCode`, `SourceTypeCode`,
`SourceApplicationShortName`, `ActiveFlag`, `LevelCode`, `SourceColumnName`, `SourceTableName`, `SplitTransactionFlag`,
`SummarizationFlag`, with the same parent columns). In the tested environment both files had 0 rows.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <APP>` shows your application
rows and no `XLA_ACCOUNTING_ATTRIBUTE.csv` row for `<EC>` and `<ATTR>`.

## Build rows (structure VERIFIED as accepted by the file check; load GUESS)
Parents in the same ZIP, copied unchanged from YOUR application only (who-columns emptied): `XLA_SUBLEDGER.csv`,
`ORA_XLA_PROCESS_CATEGORY.csv` (`<GRP>`), `ORA_EVENT_CLASS_ATTRS.csv` (`<EC>`), `XLA_EVENT_CLASS.csv` (`<EC>`). Then:
```python
par = {"XLA_SUBLEDGER.ApplicationShortName": "<APP>", "ORA_XLA_PROCESS_CATEGORY.EventClassGroupCode": "<GRP>",
       "ORA_XLA_PROCESS_CATEGORY.Name": "<group name>", "ORA_EVENT_CLASS_ATTRS.EntityCode": "<ENT>",
       "ORA_EVENT_CLASS_ATTRS.EventClassCode": "<EC>"}
rows["XLA_SOURCE_ASSIGNMENT.csv"] = [dict(par, EntityCode="<ENT>", EventClassCode="<EC>", SourceCode="<SRC>",
    SourceTypeCode="<SRCTYPE>", SourceApplicationShortName="<SRCAPP>", ActiveFlag="Y", LevelCode="H",
    SplitTransactionFlag="N", SummarizationFlag="N")]
rows["XLA_ACCOUNTING_ATTRIBUTE.csv"] = [dict(par, **{"XLA_EVENT_CLASS.EntityCode": "<ENT>",
    "XLA_EVENT_CLASS.EventClassCode": "<EC>"}, ApplicationShortName="<APP>", EventClassCode="<EC>",
    SourceApplicationShortName="<SRCAPP>", SourceTypeCode="<SRCTYPE>", AccountingAttributeCode="<ATTR>",
    SourceCode="<SRC>", AssignmentOwnerCode="C", DefaultFlag="Y")]
```
`LevelCode` `H` (header), `AssignmentOwnerCode` `C` and `DefaultFlag` `Y` are GUESS (no working row seen).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --out <RUN>/attr.zip`
Check: `inspect_export.py <RUN>/attr.zip --match <APP>` shows 6 `row:` lines.

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/attr.zip --project-root <PROJECT_ROOT> --task-name "Manage Accounting Attributes" --run-dir <RUN>/import`
Expected on success (GUESS): status contains `Succeeded` (written with an icon). Seen (VERIFIED) with `<EC>` = `MANUAL`
or `THIRD_PARTY_MERGE`: status Failed, total 4, loaded 0, failed 4, detail object `SubledgerApplication` 1 row failed,
`XLA_AAA_INVALID_APP_ECC` "The selected event class doesn't belong to the specified application." A refused row creates
nothing (VERIFIED by a new export). Never import the same ZIP twice.

## Read back
1. Export again to `<RUN>/after` (same command as above).
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
   expected on success (GUESS): `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS` (source
   assignment + attribute; parents unchanged). After the refused tries it was (VERIFIED)
   `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.

## Rules and limits
- Only on your own custom application; never put another application's rows in the ZIP (an FSM import merges by key).
- Manual and Third-Party Merge event classes cannot take accounting attribute assignments through this route (VERIFIED,
  same error for both). Not proven: whether the system source `XLA_EVENT_DATE` (application `XLA`) is part of the cause;
  the same source is used for `GL_DATE` in working journal entry rule sets of other applications.
- A normal event class needs a transaction view; see the subledger-application-transaction-objects skill. Until an
  Oracle-documented view exists for custom applications, this task cannot be tested safely on a new application, and
  testing it on another product's event class would change that product's accounting (unsafe).
- There is no delete through this route.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Application `FSCRT_SS_GF_SA2` (own test record), `GL_DATE` <- `XLA_EVENT_DATE` (`XLA`, `Y`):
- Try 1 event class `MANUAL`: FSM ProcessId 4509816, Failed 0/4, `XLA_AAA_INVALID_APP_ECC`; check export: nothing created.
- Prerequisite try: own event class `FSCRT_SS_GF_EC1` through "Manage Subledger Application": FSM ProcessId 4509827,
  Failed, `XLA_AB_INVALID_TRX_VIEW_NAME` (transaction view required); check export: nothing created.
- Try 2 event class `THIRD_PARTY_MERGE`: FSM ProcessId 4509836, Failed 0/4, `XLA_AAA_INVALID_APP_ECC`; final export:
  `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.
