---
task_code: ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES
---
# Manage Supply Chain Financial Orchestration Documentation and Accounting Rules (ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.2. v1.0.1: Step 2 now lists the rule sets to pick `<SOURCE>` from (fresh tester had to write own code). v1.0.2: import log object names corrected (R tester); needs an R2 re-test. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A documentation and accounting rule set lists, for each transaction type of a financial orchestration flow (PO create, SO create, intransit issue and receipt, receivables and payables invoices, returns...), whether the document is created and accounted, in which order, and how currency and profit tracking work. Flows name a rule set in other tasks. This skill creates one new rule set by copying the document lines of an existing one; no flow uses it.

Use this skill to create a NEW documentation and accounting rule set through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new rule set name: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 30 characters |
| `<SOURCE>` | the name of an existing rule set in Step 1's export whose document lines you copy (read only; it is not changed) |
| `<TODAY>` | today's date as `YYYY/MM/DD` (only where a row asks for it) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (the person signs in in the browser with their own Oracle account; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. The FSCR export and import commands below already carry `--token-cache auto --no-open-browser`; `rest_read.py` adds them itself, and the other helpers work offline. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED" if you may not).

Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user. Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
None. The record stands alone (VERIFIED: it loaded with no other record created first).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_FOS_TA_RULE_SET.csv` (one row per rule set: 3 rows when this skill was written; counts grow with test records), `ORA_FOS_TA_RULE_SET_DOCUMENT.csv` (12 document lines per rule set: 36), `ORA_FOS_TA_RULE_SET_TRANSLATION.csv` (one US row per rule set: 3) and `ORA_FOS_TA_RULE_SET_DOCUMENT_TRANSLATION.csv` (0 rows). Some files have a `LastUpdatedBy` column that holds user names: never print it (the helper below leaves it out).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "ORA_FOS_TA_RULE_SET.csv": [ {"TaRuleSetName": "<NAME>", "EffectiveStartDate": "<TODAY>", "EffectiveEndDate": "4712/12/31",
     "CurrencyOption": "...", "TrackProfitsFlag": "...", "EnterpriseId": "...", "UserConversionType": "..."} ],
  "ORA_FOS_TA_RULE_SET_DOCUMENT.csv": [ "one row per document line of <SOURCE>, with <NAME> and <TODAY>" ],
  "ORA_FOS_TA_RULE_SET_TRANSLATION.csv": [ {"Description": "<NAME> test rule set", "Language": "US", "...": "..."} ]
}
```
Do not write these rows by hand. First list the rule sets of Step 1's export (names and line counts only; no user names):
```bash
python3 "<GF_SCRIPTS>/ta_rule_set_rows.py" "<RUN>/export_before/"*.zip --list
```
Pick `<SOURCE>` = a rule set that is not one of your own test records (any line with your prefix is an earlier test) and has document lines above 0. Copying only reads it; it is never changed (VERIFIED). Then the helper copies the header and every document line of `<SOURCE>` and changes only the name and the start dates (`EffectiveEndDate` and every flag, task sequence, event id and `EnterpriseId` stay as on `<SOURCE>`; VERIFIED with 12 lines):
```bash
python3 "<GF_SCRIPTS>/ta_rule_set_rows.py" "<RUN>/export_before/"*.zip "<SOURCE>" <NAME> <TODAY> "<RUN>/rows.json"
```
It must print `wrote ... 1 rule set <NAME>, N document rows copied from <SOURCE>, 1 translation row` with N above 0 (it stops if `<NAME>` already exists).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len TaRuleSetName=30
```
It must print `wrote ... load.zip` with 1 row in `ORA_FOS_TA_RULE_SET.csv`, N rows in `ORA_FOS_TA_RULE_SET_DOCUMENT.csv` (N from the helper) and 1 row in `ORA_FOS_TA_RULE_SET_TRANSLATION.csv` and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; it is the only key to the full process log; if the grep prints nothing, the ProcessId is the 15-digit number in the file names under `<RUN>/import`).
Success (VERIFIED): `Status: Completed successfully` and the last line `IMPORT RESULT: OK (0 failed objects)`. `StatusCode: (unknown)` in FSCR's own output is normal. If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4 (the record may already exist).

## Step 4: Read back
1. Export again (same command as Step 1, output folder `<RUN>/export_after`; again exactly one `*.zip`), then compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in `ORA_FOS_TA_RULE_SET.csv` (1 row), `ORA_FOS_TA_RULE_SET_DOCUMENT.csv` (N rows) and `ORA_FOS_TA_RULE_SET_TRANSLATION.csv` (1 row). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. No REST read-back is used for this object (no resource name was tried). The export compare in point 1 is the proof (VERIFIED).

## Rules and limits
- Create a NEW rule set only; never change one that a financial orchestration flow uses (it changes which documents live flows create and account).
- The import log counts 2 objects (the rule set and its Document object, which says "already processed"; VERIFIED); the document lines are proved only by the compare.
- `TaRuleSetName` maximum 30 is a GUESS (an 18-character name was VERIFIED).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_CM3_TA1` copied from an existing rule set (12 document lines), ProcessId 100004743560289: rule sets 3 -> 4, document lines 36 -> 48, translations 3 -> 4, existing changed 0.
