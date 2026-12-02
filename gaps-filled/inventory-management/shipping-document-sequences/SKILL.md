# Manage Shipping Document Sequences (WSH_MANAGE_SHIPPING_DOCUMENT_SEQUENCE): create a new record by FSM CSV

## What it is and when to use
A shipping document sequence numbers shipping documents (bill of lading, packing slip, commercial invoice) of deliveries (table WSH_NEW_DELIVERIES). A sequence only takes effect once it is ASSIGNED to a document sequence category. This skill creates a NEW sequence and does NOT assign it, so no document numbering changes.

Use this skill to create a NEW shipping document sequence (not assigned) through the setup task's FSM CSV import (task-level export, then
task-level import of a package that holds only your new rows). It never changes an existing record.

Route: FSM CSV (task-level export and import, FSCR `shared/setup-export/task-level-export` and
`shared/setup-import/task-level-import`). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR repository (pack) root; run every command from there |
| `<GF_SCRIPTS>` | `gaps-filled/inventory-management/scripts` inside `<FSCR_ROOT>` |
| `<RUN_DIR>` | a run folder OUTSIDE the repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new record's code: `<PREFIX>` plus a short upper-case suffix, max 30 characters in total |
| `<TODAY>` | today's date (the server may still show the previous day in its logs; today's date loads fine, VERIFIED) |

## Sign-in
Use FSCR's PKCE login (the person types their own Oracle user name and password in the browser; never type or
print them, and never print tokens or server addresses):
```bash
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If a valid sign-in is already cached (you were told so, or a read-only call works), skip this login and use
`--token-cache auto --no-open-browser` on every command. A sign-in lasts about an hour. On HTTP 401/403 or a call
that hangs, a new sign-in is needed: run the login above if you may, otherwise stop and report "SIGN-IN NEEDED".
On Windows set `PYTHONUTF8=1` first.

Privacy: FSCR starts every export and import file name with the environment name, and the process log names the
submitting user. The export and import scripts also print `Wrote <file path>` lines that contain the environment
name. Never paste file names, folder listings, script output or raw log text into a report; quote only codes,
counts and ProcessIds. FSCR scripts print `StatusCode: (unknown)` or `StatusCode: (no result yet)` even on success; those lines are normal. The
import also prints its ProcessId on screen as `Started setup task CSV import process: <ProcessId>`.

## Prerequisites
None. The record stands alone (VERIFIED: it loaded with no other record created first).

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code WSH_MANAGE_SHIPPING_DOCUMENT_SEQUENCE --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `FND_APP_DOCSEQ.csv` (sequences) and `ORA_FND_APP_DOCSEQ_ASSIGNMENT.csv` (assignments; send none).
Check that `<NAME>` is not in the export: `inspect_export.py "<zip>" --grep <NAME>` still prints each CSV's header
and total row count, plus a final `matching rows for '<NAME>': N` line; there must be no (indented) `row:` line whose key column equals `<NAME>` exactly
(`--grep` matches part of a value, so an older record whose name merely starts the same way can show up; that one
does not block you). If the exact name exists, pick
another `<NAME>`; never reuse or update an existing record.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "FND_APP_DOCSEQ.csv": [
    {
      "Name": "<NAME>",
      "ApplicationId": "665",
      "ModuleId": "<Shipping ModuleId read by REST>",
      "InitialValue": "1",
      "MessageFlag": "N",
      "StartDate": "<TODAY as YYYY/MM/DD>",
      "TableName": "WSH_NEW_DELIVERIES",
      "Type": "G",
      "ValidateTransactionDate": "N"
    }
  ]
}
```
ApplicationId 665, TableName WSH_NEW_DELIVERIES and Type G are taken from the existing legal entity shipping sequences (task Manage Shipping Legal Entity Document Sequences); this task's own export held no sequence before the first test (VERIFIED loaded). MessageFlag N: no message when a number is used.

**ModuleId is required** (VERIFIED: JBO-27014 `Attribute ModuleId in DocumentSequencesEO is required` without it). Read it live from a lookup type of the same Shipping module (VERIFIED: same ModuleId as the existing legal entity shipping sequences, and accepted here):
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/standardLookups?q=LookupType='ORA_WSH_ASN_STATUS'&fields=LookupType,ModuleId&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/module.json"
```
Use the value of `ModuleId` in `items[0]` of module.json, for example:
`python3 -c "import json;print(json.load(open('<RUN_DIR>/module.json'))['items'][0]['ModuleId'])"`
The CSV has CreatedBy and LastUpdatedBy columns: the build command below fills them from the export's metadata (`--audit-from-metadata`); never type a user name.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip" --audit-from-metadata
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code WSH_MANAGE_SHIPPING_DOCUMENT_SEQUENCE --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
  --output-dir "<RUN_DIR>/import" --token-cache auto --no-open-browser
```
Note the ProcessId: the 15-digit number in the written file names, just before `.json` or `_process_log.txt` (for example 100004744433283). It is
the key to the full process log. The "Request ID" inside the log is a different number (the ESS request).
Check the log with the helper; do not print the raw log (it is one line with literal `\r\n` and names the
environment and the submitter):
```bash
python3 <GF_SCRIPTS>/check_import_log.py "<RUN_DIR>/import/<the only *_process_log.txt file in that folder>"
```
It must end with `IMPORT RESULT: OK (0 failed objects)`. Look at the business object line too: an insert error
shows there as `Completed with errors` with a JBO message even when the row count says `0 rows of them failed`.
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4.

## Step 4: Read back
1. Export again into `<RUN_DIR>/export_after` (same command as Step 1, other folder).
2. Compare:
   ```bash
   python3 <GF_SCRIPTS>/compare_fsm_exports.py --before "<RUN_DIR>/export_before/<zip>" \
     --after "<RUN_DIR>/export_after/<zip>" --prefix <PREFIX>
   ```
   It must end with `RESULT: PASS`, and `<NAME>` must appear in the bracketed list after `rows added 1` (that list
   also shows any prefix names your new row only refers to, so it can be longer than the added-row count); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- Never add a row to `ORA_FND_APP_DOCSEQ_ASSIGNMENT.csv`: an assignment would make the sequence number real shipping documents.
- Name must be unique (16- and 17-character names VERIFIED; maximum not known, GUESS: 30).
- No REST resource is used for this object; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Record FSCRT_HF_GF_SDS1. Try 1 without ModuleId was refused (JBO-27014, ProcessId 100004743535561; export confirmed nothing created). Try 2 with the ModuleId read by REST: ProcessId 100004744491854, 0 failed objects. Export before: 0 sequences. Export after: 1, existing changed 0.
