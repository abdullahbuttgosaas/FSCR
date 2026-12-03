# Manage Subledger Application (XLA_MANAGE_SUBLEDGER_APPLICATION) - FSM CSV

## What it is and when to use
A subledger application registers a source system with Subledger Accounting so that its events can be accounted and
sent to General Ledger through a journal source. A custom (customer-defined) application has `ApplicationTypeCode` `C`.
Use this skill to create a NEW custom subledger application, with its standard Manual and Third-Party Merge event
classes, through the FSM setup task CSV import, by copying (round trip) the rows of a custom application that already
works and renaming every key. It never updates an existing application. VERIFIED (loaded and read back live).

What gets created (VERIFIED): one application row in each of the two application files, two event class groups
(`MANUAL`, `THIRD_PARTY_MERGE`), two event classes and two entities with the same codes, five event types, and all their
US translations, all keyed by the new short name. No new journal source is created: the application points to an
EXISTING journal source (`JeSourceKey`), see Prerequisites. A new application with only the Manual and Third-Party
Merge classes has no transactions and changes no accounting.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Subledger Application" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PREFIX>` | your test prefix | `MYCO_` |
| `<APP>` | new application short name, starts with `<PREFIX>`, upper case, letters/digits/underscore. 15 and 16 characters loaded fine (VERIFIED); the real limit was not reached (GUESS: keep it at 25 or less) | `MYCO_SLA1` |
| `<TEMPLATE>` | `ApplicationShortName` of an existing custom application (`ApplicationTypeCode` `C`) in the before export | |
| `<JS>` | `JeSourceName` of an EXISTING journal source the new application will use. It must be NEW and UNUSED: one journal source per application (VERIFIED). For a test, first create a fresh one with `../journal-sources/SKILL.md` (e.g. `<PREFIX>JS2`), never one other people use | `MYCO_LEGACY_FEED` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`); its
name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`; the REST read below does not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A journal source `<JS>` that exists (read-only check):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/journalSourcesLOV --query "q=UserJeSourceName='<JS>'" --token-cache auto --no-open-browser`
   must return `"count": 1`; use its `JeSourceName` as `<JS>`. Do not print `links` (server address). VERIFIED.
   `JeSourceKey` must name an existing journal source: a new name (for example the application short name) is refused
   with `FND_CMN_CMPLT_FLDS` "You must complete the required fields" (VERIFIED) and no journal source is created.
   The journal source must also be UNUSED by any other subledger application: after the export, run
   `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <JS>` and check that no
   `XLA_SUBLEDGER.csv` row has `JeSourceKey` = `<JS>`. A used one is refused with `XLA_AB_JESOURCE_NOT_UNIQUE` "There's
   already a journal source with that name" (VERIFIED, fresh test ProcessId 4509867, nothing created). That refusal comes
   with a second `FND_CMN_CMPLT_FLDS` error on the second application row: both mean `JeSourceKey` was rejected.
2. A template: an existing custom application (`ApplicationTypeCode` `C`) in the before export; prefer your own
   `<PREFIX>` application if one exists. List them read-only with
   `python3 -c "import zipfile,glob,csv,io,sys; z=zipfile.ZipFile(glob.glob(sys.argv[1]+'/before/*.zip')[0]); [print(r['ApplicationShortName'],r['JeSourceKey']) for r in csv.DictReader(io.StringIO(z.read('XLA_SUBLEDGER.csv').decode('utf-8-sig'))) if r['ApplicationTypeCode']=='C']" <RUN>`. VERIFIED: a custom
   application with only the Manual and Third-Party Merge classes works.
3. Import route: an FSCR project with an active Run Book that holds the task "Manage Subledger Application". VERIFIED.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_APPLICATION --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED). The application is written twice, once per business object hierarchy, and both hierarchies hold the
same data:
- Hierarchy 1: `XLA_SUBLEDGER.csv` (key `ApplicationShortName`), `XLA_SUBLEDGER_TRANSLATION.csv`,
  `ORA_XLA_PROCESS_CATEGORY.csv` (+ `_TRANSLATION`, event class groups), `ORA_EVENT_CLASS_ATTRS.csv` (event class options),
  `XLA_EVENT_CLASS.csv` (+ `_TRANSLATION`), `XLA_EVENT_TYPE.csv` (+ `_TRANSLATION`), `XLA_TRANSACTION_OBJECT.csv`,
  `XLA_SOURCE_ASSIGNMENT.csv`, `XLA_ACCOUNTING_ATTRIBUTE.csv`, `XLA_REFERENCE_OBJECT.csv`, `ORA_XLA_ENTITY_MAPPING.csv`.
- Hierarchy 2: `ORA_XLA_SUBLEDGERS_EVENTMAPPING.csv` (+ `_TRANSLATION`), `XLA_PROCESS_CATEGORY.csv` (+ `_TRANSLATION`),
  `ORA_XLA_EVENT_CLASS_ATTRS.csv`, `XLA_ENTITY_TYPE.csv`, `ORA_XLA_EVENT_CLASS.csv`, `ORA_XLA_EVENT_MAPPING.csv`.
- `ORA_XLA_ACCT_FORMULA*.csv` are accounting formulas of other applications: never copy them.
Child files carry their parent keys in columns named `<PARENT FILE>.<column>`. Show rows only with `inspect_export.py`
(it hides CreatedBy/LastUpdatedBy).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <APP>`
must print no `row:` line. A row with the same key would be updated, not added.

## Build rows (round trip of the template, every key renamed)
Every row whose values contain `<TEMPLATE>` is copied (all files except `ORA_XLA_ACCT_FORMULA*`), who-columns emptied,
every value equal to `<TEMPLATE>` replaced by `<APP>`, `ApplicationName` = `<APP>`, `JeSourceKey` = `<JS>`, and the
application description made neutral. Event class, entity and event type codes (`MANUAL`, `MANUAL_ALL`,
`THIRD_PARTY_MERGE`, ...) stay as they are: they are keyed under `<APP>`, so they are new rows.
```python
import zipfile, glob, csv, io, json
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
OLD, NEW, JS = "<TEMPLATE>", "<APP>", "<JS>"
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
out = {}
for n in z.namelist():
    if not n.endswith(".csv") or n.startswith("ORA_XLA_ACCT_FORMULA"):
        continue
    sel = []
    for r in csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))):
        if OLD not in r.values():
            continue
        r = {k: ("" if k in WHO else (NEW if v == OLD else v)) for k, v in r.items()}
        if "ApplicationName" in r: r["ApplicationName"] = NEW
        if "JeSourceKey" in r: r["JeSourceKey"] = JS
        if n in ("XLA_SUBLEDGER.csv", "ORA_XLA_SUBLEDGERS_EVENTMAPPING.csv", "XLA_SUBLEDGER_TRANSLATION.csv",
                 "ORA_XLA_SUBLEDGERS_EVENTMAPPING_TRANSLATION.csv"):
            r["Description"] = NEW + " neutral test subledger"
        sel.append(r)
    if sel:
        out[n] = sel
json.dump(out, open("<RUN>/rows.json", "w"), indent=1)
print({k: len(v) for k, v in out.items()})
```
Values kept from the template (VERIFIED): `ApplicationTypeCode` `C`, `AccountingEnabled` `Y`, `AlcEnabledFlag` `Y`,
`ControlAccountTypeCode` `N`, `RowLockingFlag` `N`, `ValuationMethodFlag` `Y`, `ImplementationModeCode` `ORIGINAL`,
`AllowReversalsFlag` / `AutoDeleteFlag` / `PsftGlFlag` `N`, `DefaultCalcSrBalanceFlag` `Y`; event classes with
`JeCategoryKey` `Other`, `EnabledFlag` `Y`; translations `Language` / `SourceLang` `US`.
Expected counts for a template with only Manual and Third-Party Merge: 32 rows in 15 files (1 + 1 application rows,
1 + 1 application translations, 2 groups + 2 group translations in each hierarchy, 2 + 2 event class options, 2 event
classes + 2 translations, 5 event types + 5 translations, 2 entities).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --max-len 25 --out <RUN>/app.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/app.zip --match <APP>` shows one
`row:` per copied row (32 in the example) and no `<TEMPLATE>` value.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/app.zip --project-root <PROJECT_ROOT> --task-name "Manage Subledger Application" --run-dir <RUN>/import`
No typing needed. The log also lists a detail object "Formula" with 0 rows processed: harmless. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 16, loaded 16, failed 0
(the import counts business objects, not rows; detail objects `SubledgerApplication` and `SubledgerApplication1` each
"1 rows processed, 0 failed"); about 2 minutes. Keep `fsm_process_id`.
Never import the same ZIP twice; if `<RUN>/import/` already holds `upload.txt` or `import_result.json`, do not upload
again (use `--resume-id` to read the result).

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_APPLICATION --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <APP>`
   The last line must be `SUMMARY added_prefix_rows=32 removed_or_changed_existing_rows=0 -> PASS` (for the 32-row example).
   Lines with "added other" rows in `ORA_XLA_ACCT_FORMULA*` come from other people's work in the meantime and are fine.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <APP>` shows `XLA_SUBLEDGER.csv`
   with `ApplicationTypeCode` `C` and `JeSourceKey` `<JS>`.
4. Journal source: the GET of Prerequisite 1 still returns `<JS>` unchanged; a GET with `q=UserJeSourceName='<APP>'`
   returns `"count": 0` (no journal source is created by the application). VERIFIED.

## Rules and limits
- New applications only; never put an existing application's rows in the ZIP (an FSM import merges by key = update).
- `JeSourceKey` must be an existing journal source that no other application uses (VERIFIED: a shared one is refused
  with `XLA_AB_JESOURCE_NOT_UNIQUE`). Create one new journal source per test application.
- Never copy `ORA_XLA_ACCT_FORMULA*` rows (other applications' formulas).
- An event class other than Manual / Third-Party Merge needs a transaction view (`ReportingViewName`): loading one
  without it fails with `XLA_AB_INVALID_TRX_VIEW_NAME` "Transaction view is required for all event classes other than
  Manual and Third-Party Merge event classes." (VERIFIED). In a cloud service you cannot create database views, so
  custom event classes cannot be added through this route without an Oracle-provided view (see the
  subledger-application-transaction-objects skill).
- There is no delete through this route; the test application stays (it has no transactions).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
(`FSCRT_SS_GF_JS1` is now taken by `FSCRT_SS_GF_SA2`; a new application needs another journal source.)
Template: an existing custom application with only Manual and Third-Party Merge (32 rows).
- Try 1 `FSCRT_SS_GF_SA1` with `JeSourceKey` = the new short name: FSM ProcessId 4509757, Failed 0/16,
  `FND_CMN_CMPLT_FLDS` "You must complete the required fields"; check export: nothing created.
- Try 2 `FSCRT_SS_GF_SA2` with `JeSourceKey` = own existing journal source `FSCRT_SS_GF_JS1`: data loader request
  UCMFA04591328, FSM ProcessId 4509773, Succeeded 16/16; compare `SUMMARY added_prefix_rows=32
  removed_or_changed_existing_rows=0 -> PASS`; no new journal source.
- Fresh test (03/12/2026): new journal source `FSCRT_SS_GF_JS2F` (ProcessId 4509890, compare PASS), then application
  `FSCRT_SS_GF_SA4F` from template `FSCRT_SS_GF_SA2` -> ProcessId 4509908, Succeeded 16/16, compare
  `SUMMARY added_prefix_rows=32 removed_or_changed_existing_rows=0 -> PASS`; JeSourceKey `FSCRT_SS_GF_JS2F`.
