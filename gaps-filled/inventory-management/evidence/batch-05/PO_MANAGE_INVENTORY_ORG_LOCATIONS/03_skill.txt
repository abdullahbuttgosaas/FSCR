# Manage Inventory Organization Locations (PO_MANAGE_INVENTORY_ORG_LOCATIONS): create a new record by FSM CSV

## What it is and when to use
Locations are the physical addresses that inventory organizations, ship-to and receiving sites use. This task maintains the same location records as the HCM location page. This skill creates a NEW location with your own code; it never changes an existing location.

Use this skill to create a NEW location (address) for inventory organizations through the setup task's FSM CSV import (task-level export, then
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
| `<NAME>` | the new record's code: `<PREFIX>` plus a short upper-case suffix, max 60 characters in total |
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
1. An existing location in the COMMON location set to use as template (only read from the export).

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PO_MANAGE_INVENTORY_ORG_LOCATIONS --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `PO_INVENTORY_ORG_LOCATION.csv` (location header), `ORA_PO_INVENTORY_ORGANIZATION_LOCATION_DETAIL.csv` (dated details: name, site flags), `ORA_PO_INVENTORY_ORGANIZATION_LOCATION_DETAIL_TRANSLATION.csv` and `ORA_PO_INVENTORY_ORGANIZATION_LOCATION_ADDRESS_USAGE.csv` (address).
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
  "PO_INVENTORY_ORG_LOCATION.csv": [
    {
      "InternalLocationCode": "<NAME>",
      "SetCode": "COMMON",
      "GroupingKey": "<NAME>,COMMON",
      "...": "other columns as copied by template_row.py"
    }
  ],
  "...": "three more CSVs, built by template_row.py as below"
}
```
The four CSVs carry the location code in many columns, including composite keys such as `GroupingKey` (`<code>,COMMON` and `<code>,COMMON,MAIN,<code>,COMMON,MAIN`), plus internal ids that a new record must not carry. Copy an existing location of your export under your new code with `template_row.py`, replacing the code also inside composite values (`--substr`) and dropping the internal ids:
```bash
python3 <GF_SCRIPTS>/template_row.py --export "<RUN_DIR>/export_before/<export zip>" \
  --key-col PO_INVENTORY_ORG_LOCATION.csv:InternalLocationCode \
  --key-col ORA_PO_INVENTORY_ORGANIZATION_LOCATION_DETAIL.csv:PO_INVENTORY_ORG_LOCATION.InternalLocationCode \
  --key-col ORA_PO_INVENTORY_ORGANIZATION_LOCATION_DETAIL_TRANSLATION.csv:PO_INVENTORY_ORG_LOCATION.InternalLocationCode \
  --key-col ORA_PO_INVENTORY_ORGANIZATION_LOCATION_ADDRESS_USAGE.csv:PO_INVENTORY_ORG_LOCATION.InternalLocationCode \
  --template "<an existing location code with an address, in the COMMON set>" --new <NAME> --substr \
  --drop LocationId --drop SetId --drop LocationSetId --drop LocationDetailsId --drop LocAddressUsageId \
  --set "ORA_PO_INVENTORY_ORGANIZATION_LOCATION_DETAIL.csv:LocationName=<NAME> test location" \
  --set "ORA_PO_INVENTORY_ORGANIZATION_LOCATION_DETAIL.csv:LocationCode1=<NAME>" \
  --set "ORA_PO_INVENTORY_ORGANIZATION_LOCATION_DETAIL_TRANSLATION.csv:LocationName=<NAME> test location" \
  --set "ORA_PO_INVENTORY_ORGANIZATION_LOCATION_DETAIL_TRANSLATION.csv:LocationCode=<NAME>" \
  --set "ORA_PO_INVENTORY_ORGANIZATION_LOCATION_ADDRESS_USAGE.csv:AddressLine1=1 Test Street" \
  --out "<RUN_DIR>/rows.json"
```
Pick a template whose code is not a substring of other values in its rows (a short code such as a number can also appear in addresses; check rows.json). Keep the template's dates (VERIFIED: loaded with them). Values such as `#null` in id columns are copied as they are (VERIFIED). Then run the `build_fsm_package.py` command shown just below.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PO_MANAGE_INVENTORY_ORG_LOCATIONS --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- The location code must be unique in its set (a 16-character code VERIFIED; maximum 60, GUESS).
- Never send rows of an existing location: an FSM import would update it.
- No REST resource was checked; the export compare is the proof (all four CSVs must show your row added).
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Record FSCRT_HF_GF_LOC1 (set COMMON). Export before: 133 locations. Import ProcessId 100004743519257: 0 failed objects. Export after: 134 locations, one new row in each of the 4 CSVs, existing changed 0.
