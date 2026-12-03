# Manage Accounting Class Usages (XLA_MANAGE_ACCOUNTING_CLASS_USAGES) - FSM CSV

## What it is and when to use
An accounting class usage (subledger accounting "post-accounting program") groups accounting classes for a purpose
such as reporting or reconciliation. It has a header (program code, name, description, application) and one or more
assignment definitions (an assignment code and name, an enabled flag, optionally a ledger) that list the accounting
classes. Use this skill to create a NEW class usage with one disabled assignment definition through the FSM setup task
CSV import. It never updates an existing class usage. VERIFIED (loaded and read back live).

A new class usage that no report or process uses changes nothing for anyone.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Accounting Class Usages" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new program code (`ProgramCode`), also used as the assignment code and name: upper case, no spaces | `MYCO_CU1` |
| `<NAME>` | new class usage name, NEW and unique (it is part of the import key) | `MYCO_CU1 Class Usage` |
| `<DESC>` | description | `Test class usage` |
| `<APP>` | `ApplicationShortName` copied from an existing class usage in the export | `ANC` |
| `<LEDGER>` | ledger name for the assignment definition (copy from the export or read it live), or empty | |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>/before <RUN>/after`. One export ZIP per folder. The export file name holds
the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Import route: an FSCR project with an active Run Book that holds the task "Manage Accounting Class Usages". VERIFIED.
2. Application: copy `ApplicationShortName` from an existing row of `XLA_ACCOUNTING_CLASS_USAGE.csv` in the before
   export (`ANC` on the test environment; `ApplicationShortNameXLA` was empty). VERIFIED that this value loads.
3. Ledger (`LedgerName` in `ORA_XLA_ACC_ASSIGN_DEF.csv`): copy the value an existing assignment definition uses, or
   read a ledger name live (read-only):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py ledgersLOV --query fields=Name --query limit=50 --token-cache auto --no-open-browser`
   (filter out links/hrefs before showing anything). The copied export value VERIFIED; the REST call is GUESS (not run
   in the test). Leaving `LedgerName` empty is GUESS.
4. No accounting class rows are needed: `ORA_XLA_ACC_CLASS_ASSIGN.csv` was empty on the test environment and was sent
   header-only. VERIFIED. Adding accounting class rows (`AccountingClassCode`) is GUESS.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_ACCOUNTING_CLASS_USAGES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`

Files (VERIFIED). The parent key is `ProgramOwnerCode` + `Name` (the NAME, not the code); children repeat it in
`XLA_ACCOUNTING_CLASS_USAGE.ProgramOwnerCode` / `XLA_ACCOUNTING_CLASS_USAGE.Name`, and the assignment children repeat
the assignment key in `ORA_XLA_ACC_ASSIGN_DEF.*` columns. User-defined rows have owner code `C`.
| CSV | One row per | Columns that matter |
|---|---|---|
| `XLA_ACCOUNTING_CLASS_USAGE.csv` | class usage (header) | `ProgramOwnerCode` `C`, `Name`, `ProgramCode`, `Description`, `ApplicationShortName`, `ApplicationShortNameXLA` (empty) |
| `XLA_ACCOUNTING_CLASS_USAGE_TRANSLATION.csv` | header and language | parent key, `ProgramCode`, `ProgramOwnerCode`, `Name`, `Description`, `Language`/`SourceLang` `US` |
| `ORA_XLA_ACC_ASSIGN_DEF.csv` | assignment definition | parent key, `ProgramCode`, `ProgramOwnerCode`, `AssignmentCode`, `AssignmentOwnerCode` `C`, `EnabledFlag`, `Name`, `LedgerName` |
| `ORA_XLA_ACC_ASSIGN_DEF_TRANSLATION.csv` | assignment definition and language | parent key, `ORA_XLA_ACC_ASSIGN_DEF.*` key, `ProgramCode`, `ProgramOwnerCode`, `AssignmentCode`, `AssignmentOwnerCode`, `Name`, `Language`/`SourceLang` `US` |
| `ORA_XLA_ACC_CLASS_ASSIGN.csv` | accounting class in an assignment (`AccountingClassCode`) | was empty; send header-only |

When you show rows, hide CreatedBy/LastUpdatedBy/LastUpdateLogin (`inspect_export.py` does this):
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 3`

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints no `row:` line,
and the same for `--match "<NAME>"`, so code and name are free. A row with an existing name would update that usage.

## Build rows (JSON)
Send the WHOLE new usage: header + header translation + assignment definition + its translation, all with your own
code and name. Do NOT send only an assignment definition under an existing usage: the import needs the parent row in the
same ZIP (it skips the child, see Rules), and re-sending an existing parent would update it. VERIFIED.
Write `<RUN>/rows.json` (who-columns empty, `EnabledFlag` `N`):
```json
{
 "XLA_ACCOUNTING_CLASS_USAGE.csv": [
  {"ProgramOwnerCode": "C", "Name": "<NAME>", "ProgramCode": "<CODE>", "Description": "<DESC>",
   "CreatedBy": "", "LastUpdateDate": "", "LastUpdatedBy": "", "LastUpdateLogin": "", "CreationDate": "",
   "ApplicationShortName": "<APP>", "ApplicationShortNameXLA": ""}],
 "XLA_ACCOUNTING_CLASS_USAGE_TRANSLATION.csv": [
  {"XLA_ACCOUNTING_CLASS_USAGE.ProgramOwnerCode": "C", "XLA_ACCOUNTING_CLASS_USAGE.Name": "<NAME>",
   "ProgramCode": "<CODE>", "ProgramOwnerCode": "C", "Name": "<NAME>", "Description": "<DESC>",
   "Language": "US", "SourceLang": "US",
   "CreationDate": "", "CreatedBy": "", "LastUpdateDate": "", "LastUpdatedBy": "", "LastUpdateLogin": ""}],
 "ORA_XLA_ACC_ASSIGN_DEF.csv": [
  {"XLA_ACCOUNTING_CLASS_USAGE.ProgramOwnerCode": "C", "XLA_ACCOUNTING_CLASS_USAGE.Name": "<NAME>",
   "ProgramCode": "<CODE>", "ProgramOwnerCode": "C", "AssignmentCode": "<CODE>", "AssignmentOwnerCode": "C",
   "EnabledFlag": "N", "Name": "<CODE>",
   "CreatedBy": "", "LastUpdateDate": "", "LastUpdatedBy": "", "LastUpdateLogin": "", "CreationDate": "",
   "LedgerName": "<LEDGER>"}],
 "ORA_XLA_ACC_ASSIGN_DEF_TRANSLATION.csv": [
  {"XLA_ACCOUNTING_CLASS_USAGE.ProgramOwnerCode": "C", "XLA_ACCOUNTING_CLASS_USAGE.Name": "<NAME>",
   "ORA_XLA_ACC_ASSIGN_DEF.ProgramCode": "<CODE>", "ORA_XLA_ACC_ASSIGN_DEF.ProgramOwnerCode": "C",
   "ORA_XLA_ACC_ASSIGN_DEF.AssignmentCode": "<CODE>", "ORA_XLA_ACC_ASSIGN_DEF.AssignmentOwnerCode": "C",
   "ProgramCode": "<CODE>", "ProgramOwnerCode": "C", "AssignmentCode": "<CODE>", "AssignmentOwnerCode": "C",
   "Name": "<CODE>", "Language": "US", "SourceLang": "US",
   "CreationDate": "", "CreatedBy": "", "LastUpdateDate": "", "LastUpdatedBy": "", "LastUpdateLogin": ""}]
}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --max-len 30 --out <RUN>/usage.zip`
(The ZIP also holds a header-only `ORA_XLA_ACC_CLASS_ASSIGN.csv`; that loaded fine. VERIFIED.)

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/usage.zip --match <CODE>` shows
4 `row:` lines (one per CSV above) and no existing usage's name appears in it.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/usage.zip --project-root <PROJECT_ROOT> --task-name "Manage Accounting Class Usages" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), `total` 3 / `loaded` 3 /
`failed` 0 (these count the 3 business objects, not CSV rows), and the log says
"Detail Object: PostAccountingProgram ... A total of 1 rows were processed. 0 rows of them failed" (FSM counts the
whole new usage as 1 row). Keep `fsm_process_id`. About 1 minute. Never import the same ZIP twice.

Warning (VERIFIED): `Succeeded` with `loaded` 3 does NOT prove a row was created. If the log says
"A total of 0 rows were processed" (and the import log shows "Completed with warnings ... Parent row is missing in file
XLA_ACCOUNTING_CLASS_USAGE.csv ... Row will be skipped"), nothing was created. Always read back.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_ACCOUNTING_CLASS_USAGES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=4 removed_or_changed_existing_rows=0 -> PASS` (header, header
   translation, assignment definition, assignment translation). `added_prefix_rows=0 ... -> CHECK` means nothing was
   created.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows the header with your `ApplicationShortName` and the
   assignment definition with `EnabledFlag` `N` and your `LedgerName`.
No REST resource for class usages was used (GUESS: none is published); the export is the proof.

## Rules and limits
- New class usages only, with your own code AND your own name (the name is part of the key). Never put an existing
  usage's rows in the ZIP: the import merges by key and would update it.
- A child (assignment definition) can only be loaded together with its parent row in the same ZIP. A child-only ZIP
  pointing at an existing usage is skipped with "Parent row is missing", yet the import still reports `Succeeded`.
  VERIFIED. Adding an assignment to someone else's usage would need re-sending their parent = update: do not.
- Codes: upper case, no spaces. A 15-character code and a 27-character name loaded fine (VERIFIED); the 30-character
  limit enforced by `--max-len 30` is GUESS.
- Keep `EnabledFlag` `N` on the assignment definition (VERIFIED it loads and stays `N`).
- No delete through this route. To retire a test usage, leave its assignment disabled.
- Keep `<RUN>` private; never print tokens, server addresses or user names (import logs can hold a submitter name).

## Worked example
Try 1: assignment definition `FSCRT_SS_GF_CU1` alone under an existing class usage (no parent row in the ZIP) ->
FSM ProcessId 4504075, status Succeeded, total 3 / loaded 3 / failed 0, but "A total of 0 rows were processed"
(parent row missing, row skipped); compare `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`:
nothing created, nothing changed.
Try 2: full new usage `FSCRT_SS_GF_CU2` (header, translation, disabled assignment definition, translation) ->
FSM ProcessId 4504094, Succeeded, total 3 / loaded 3 / failed 0, "A total of 1 rows were processed";
compare `SUMMARY added_prefix_rows=4 removed_or_changed_existing_rows=0 -> PASS`.
