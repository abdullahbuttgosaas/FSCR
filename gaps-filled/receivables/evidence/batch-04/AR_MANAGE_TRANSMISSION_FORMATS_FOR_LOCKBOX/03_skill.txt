# Manage Transmission Formats for Lockbox (AR_MANAGE_TRANSMISSION_FORMATS_FOR_LOCKBOX): create a lockbox transmission format by FSM CSV import

## What it is and when to use
A lockbox transmission format describes the layout of a bank's lockbox file: its record types and the position of
each field. Use this skill to create a NEW format, copied from an existing one, through the setup task's FSM CSV
import, with no screen work. It never changes an existing format. Oracle has no public REST resource for
transmission formats: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new format name (FormatName), starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<MODEL>` | an existing format to copy, for example the seeded `DEFAULT` (1 record, 10 fields) |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. The new format is a copy of `<MODEL>`; pick a small one to keep the package short. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_TRANSMISSION_FORMATS_FOR_LOCKBOX --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `AR_TRANSMISSION_FORMAT.csv` (FormatName, Description, StatusLookupCode, ZenginCharSet ...),
`AR_TRANSMISSION_RECORD_FORMAT.csv` (per record type: RecordIdentifier, RecordTypeLookupCode ...) and
`AR_TRANSMISSION_FIELD_FORMAT.csv` (per field: record identifier, FieldTypeLookupCode, start and end position, fill
and justification codes ...). VERIFIED Check that `<NAME>` is not already in `AR_TRANSMISSION_FORMAT.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
(made by the helper; see below)
```
Make `<RUN>/rows.json` with the helper, which copies `<MODEL>`'s format, record and field rows under `<NAME>` (audit
columns and ModuleId left out):
```
python <SKILL_DIR>/scripts/copy_record_rows.py --export <RUN>/before/<zip> --key AR_TRANSMISSION_FORMAT.csv=FormatName AR_TRANSMISSION_RECORD_FORMAT.csv=AR_TRANSMISSION_FORMAT.FormatName AR_TRANSMISSION_FIELD_FORMAT.csv=AR_TRANSMISSION_FORMAT.FormatName --from <MODEL> --to <NAME> --set "AR_TRANSMISSION_FORMAT.csv:Description=<PREFIX> test transmission format" --out <RUN>/rows.json
```
It prints the row count per CSV (for `DEFAULT`: 1, 1, 10). VERIFIED
- Change field positions only if you design a real format; the test kept the model's layout. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len FormatName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_TRANSMISSION_FORMATS_FOR_LOCKBOX --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "TransmissionFormat ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". The log counts only the format; the compare shows the record and field rows. VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_TRANSMISSION_FORMATS_FOR_LOCKBOX --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = the format, record and field files show `added` equal to the helper's counts, all with `<NAME>`, nothing
removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Name length: 15 characters loaded; longer names were not tried (`--max-len FormatName=15`). GUESS for longer names.
- A lockbox (task Manage Lockbox) can use the new format afterwards.

## Worked example
Created `FSCRT_AM_GF_TF1` (copy of DEFAULT): import ProcessId 100004744496341; after-export: 1 format, 1 record and
10 field rows added, 0 removed or changed. VERIFIED
