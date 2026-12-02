# Manage Regulatory Authority for Product Recall (ORA_MANAGE_REGULATORY_AUTHORITY_FOR_PRODUCT_RECALL): create a new record by FSM CSV

## What it is and when to use
A regulatory authority is the government body (with address, phone and web site) that a business unit reports product recalls to. Product Recall Management uses it on recall notices.

Use this skill to create a NEW recall regulatory authority through the setup task's FSM CSV import (task-level export, then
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
| `<NAME>` | the new record's code: `<PREFIX>` plus a short upper-case suffix, max 240 characters in total |
| `<TODAY>` | today's date |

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
counts and ProcessIds. FSCR scripts print `StatusCode: (unknown)` even on success; that line is normal.

## Prerequisites
1. An active business unit (existing; it is only referenced, never changed). Read its name by REST as shown in Step 2.

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_MANAGE_REGULATORY_AUTHORITY_FOR_PRODUCT_RECALL --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_RECALL_REGULATORY_AUTHORITY.csv` (one row per authority). It may hold no rows (VERIFIED: 0 before the first test here), so the row is written in full.
Check that `<NAME>` is not in the export: `inspect_export.py "<zip>" --grep <NAME>` still prints each CSV's header
and total row count, but there must be no line starting with `row:` whose key column equals `<NAME>` exactly
(`--grep` matches part of a value, so an older record whose name merely starts the same way can show up; that one
does not block you). If the exact name exists, pick
another `<NAME>`; never reuse or update an existing record.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "ORA_RECALL_REGULATORY_AUTHORITY.csv": [
    {
      "RegAuthorityName": "<NAME>",
      "BusinessUnitShortCode": "<business unit NAME, read by REST, see below>",
      "Country": "<ISO country code, for example US>",
      "City": "<city>",
      "Address": "<street address>",
      "PostalCode": "<postal code>",
      "Phone": "<digits only, for example 5550100>",
      "RegAuthorityUrl": "<https web address>"
    }
  ]
}
```
**BusinessUnitShortCode is required and takes the business unit's NAME** (VERIFIED: left empty, Oracle answers `FND_CMN_INVALID_ATTRB_API_SERV: The value of the attribute BusinessUnitId isn't valid`; the BU name loaded). Read an active business unit name live. If you were given a business unit to use, take that one; otherwise take the management business unit of any inventory organization (the first one returned is fine):
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/inventoryOrganizations?limit=1&fields=OrganizationCode,ManagementBusinessUnitName" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/bu.json"
```
Use its `ManagementBusinessUnitName` value. Linking a new authority to an existing business unit does not change the business unit. Use neutral test address values.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_MANAGE_REGULATORY_AUTHORITY_FOR_PRODUCT_RECALL --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
  --output-dir "<RUN_DIR>/import" --token-cache auto --no-open-browser
```
Note the ProcessId: the long number at the end of the written file names (for example 100004744433283). It is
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
   It must end with `RESULT: PASS` and list `<NAME>` among the added codes; existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. Read it back by REST as well (VERIFIED, resource exists):
   ```bash
   python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
     "/fscmRestApi/resources/11.13.18.05/recallRegulatoryAuthorities?q=RegulatoryAuthorityName='<NAME>'" --token-cache auto --no-open-browser \
     --output "<RUN_DIR>/rest_readback.json"
   ```
   `count` must be 1. REST calls the name RegulatoryAuthorityName and shows the BusinessUnitName (VERIFIED).

## Rules and limits
- RegAuthorityName is the key (a 15-character name was VERIFIED; maximum not known, GUESS: 240).
- A REST resource exists: `recallRegulatoryAuthorities` (VERIFIED, GET by RegulatoryAuthorityName returns the authority).
- Phone must hold digits only (VERIFIED: '555-0100' was refused with SCH_PHONE_NUM_ERROR; '5550100' loaded).
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Record FSCRT_HF_GF_RA1. Export before: 0 rows. Try 1 (ProcessId 100004743467199) failed: BusinessUnitId isn't valid (BusinessUnitShortCode empty), nothing created. Try 2 (ProcessId 100004743467217) with a business unit name succeeded. Export after: 1 row, existing changed 0. In the fresh test a phone with a dash was refused (SCH_PHONE_NUM_ERROR) and digits only loaded.
