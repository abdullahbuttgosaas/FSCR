# Manage Aging Methods (IEX_MANAGE_AGING_METHODS): create an aging method by FSM CSV import

## What it is and when to use
An aging method (aging bucket set) defines the day ranges used to age open receivables in aging reports and in
Collections (Current, 1-30, 31-60 ...).
Use this skill to create a NEW one through the setup task's FSM CSV import, with no screen work. It never changes an
existing or seeded record. Oracle has no public REST resource for this object: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new aging method name (BucketName), starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<SET>` | the reference data set code, for example `COMMON` (the only set seen on existing rows) |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. The record and its buckets are stand-alone rows in a reference data set. VERIFIED
2. Copy codes from existing rows of the export: AgingType `4BUCKET`, Status `A`, bucket Type `CURRENT` or `PAST`,
   Language and SourceLang `US`. VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IEX_MANAGE_AGING_METHODS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `IEX_AGING_BUCKET.csv` (one row per aging method or interest tier: BucketName, SetCode,
Status, AgingType, Description), `IEX_AGING_BUCKET_LINE.csv` (its buckets: BucketSequenceNum, DaysStart, DaysTo,
Type, ReportHeading1/2) and `IEX_AGING_BUCKET_LINE_TRANSLATION.csv` (one translation per bucket). VERIFIED
The tasks Manage Aging Methods (IEX_MANAGE_AGING_METHODS) and Manage Interest Tiers (AR_MANAGE_INTEREST_TIERS) export
the SAME package; the AgingType column tells them apart. Check that `<NAME>` is not already in `IEX_AGING_BUCKET.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"IEX_AGING_BUCKET.csv": [{"BucketName": "<NAME>", "SetCode": "<SET>", "Status": "A", "AgingType": "4BUCKET",
   "Description": "<PREFIX> test aging method"}],
 "IEX_AGING_BUCKET_LINE.csv": [
  {"IEX_AGING_BUCKET.BucketName": "<NAME>", "IEX_AGING_BUCKET.SetCode": "<SET>", "BucketSequenceNum": "0",
   "DaysStart": "-9999", "DaysTo": "0", "Type": "CURRENT", "ReportHeading1": "Current"},
  {"IEX_AGING_BUCKET.BucketName": "<NAME>", "IEX_AGING_BUCKET.SetCode": "<SET>", "BucketSequenceNum": "1",
   "DaysStart": "1", "DaysTo": "30", "Type": "PAST", "ReportHeading1": "1-30", "ReportHeading2": "Past Due"},
  {"IEX_AGING_BUCKET.BucketName": "<NAME>", "IEX_AGING_BUCKET.SetCode": "<SET>", "BucketSequenceNum": "2",
   "DaysStart": "31", "DaysTo": "9999", "Type": "PAST", "ReportHeading1": "31+", "ReportHeading2": "Past Due"}],
 "IEX_AGING_BUCKET_LINE_TRANSLATION.csv": [
  {"IEX_AGING_BUCKET.BucketName": "<NAME>", "IEX_AGING_BUCKET.SetCode": "<SET>", "IEX_AGING_BUCKET_LINE.BucketSequenceNum": "0",
   "ReportHeading1": "Current", "Language": "US", "SourceLang": "US"},
  {"IEX_AGING_BUCKET.BucketName": "<NAME>", "IEX_AGING_BUCKET.SetCode": "<SET>", "IEX_AGING_BUCKET_LINE.BucketSequenceNum": "1",
   "ReportHeading1": "1-30", "ReportHeading2": "Past Due", "Language": "US", "SourceLang": "US"},
  {"IEX_AGING_BUCKET.BucketName": "<NAME>", "IEX_AGING_BUCKET.SetCode": "<SET>", "IEX_AGING_BUCKET_LINE.BucketSequenceNum": "2",
   "ReportHeading1": "31+", "ReportHeading2": "Past Due", "Language": "US", "SourceLang": "US"}]}
```
- Send one `IEX_AGING_BUCKET.csv` row, one `IEX_AGING_BUCKET_LINE.csv` row per bucket, and one
  `IEX_AGING_BUCKET_LINE_TRANSLATION.csv` row per bucket with the SAME BucketSequenceNum and ReportHeading1. All three
  files are needed: the buckets and their headings read back only when the translation rows are sent too. GUESS
  (always sent together in the tests; leaving the translations out was not tried)
- Buckets: number BucketSequenceNum from the first bucket up, make DaysStart..DaysTo ranges follow each other without
  gaps, and start the first bucket at -9999 and end the last at 9999, like every seeded record. VERIFIED (pattern)
- AgingType values seen on existing aging methods: `4BUCKET`, `7BUCKET`, `STATEMENT` (`INTTIER` is used by interest
  tiers, another task). Seeded methods number their buckets from 0 (Current). VERIFIED
- Leave audit columns (CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin) out; the builder
  leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len BucketName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code IEX_MANAGE_AGING_METHODS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "AgingBuckets ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects Failed:
0". The log counts only the top object (1 row); the after-export compare is the proof for the bucket rows. VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IEX_MANAGE_AGING_METHODS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `IEX_AGING_BUCKET.csv` shows your record among the added rows and the line and translation files show one added
row per bucket, all with `<NAME>`; nothing removed or changed. If someone else loaded into the same package between
your two exports, their prefix rows may also show as added: only `removed or changed 0` and your own rows matter. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose BucketName and SetCode already exist would update that record: never send one.
- Name length: 15 characters loaded; longer names were not tried (`--max-len BucketName=15`). GUESS for longer names.

## Worked example
Created `FSCRT_AM_GF_AM1` (4BUCKET, 3 buckets: Current, 1-30, 31+): import ProcessId 100004743474941; after-export:
IEX_AGING_BUCKET 1 added, IEX_AGING_BUCKET_LINE 3 added, translations 3 added, 0 removed or changed. VERIFIED
