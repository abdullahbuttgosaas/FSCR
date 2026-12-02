# Manage Ship Confirm Rules (WSH_MANAGE_SHIP_CONFIRM_RULES): create a new record by FSM CSV

## What it is and when to use
A ship confirm rule decides how shipments are confirmed: which actions run with the confirmation (create shipments for remaining staged quantity, bill of lading and packing slip, close the shipment, defer inventory updates), what happens to lines whose shipped quantity was not entered, and which document job set prints. Pick wave release rules refer to it.

Use this skill to create a NEW ship confirm rule through the setup task's FSM CSV import (task-level export, then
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
None. The record stands alone (VERIFIED: it loaded with no other record created first).

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code WSH_MANAGE_SHIP_CONFIRM_RULES --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `WSH_SHIP_CONFIRM_RULE.csv` (one row per rule).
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
  "WSH_SHIP_CONFIRM_RULE.csv": [
    {
      "ShipConfirmRuleName": "<NAME>",
      "EffectiveStartDate": "<TODAY as YYYY/MM/DD> 00:00:00.0",
      "Description": "<NAME> test ship confirm rule",
      "ActionFlag": "S",
      "ShipWithUi": "S",
      "ShipQuantityNotSpecifiedUi": "S",
      "ShipWithUIMeaning": "Ship quantities",
      "ShipQuantityNotSpecifiedUiMeaning": "Ship requested quantities",
      "StageDelFlag": "Y",
      "AcCloseDeliveryFlag": "N",
      "AcDeferInterfaceFlag": "N",
      "PackingSlipStatus": "F",
      "JobSetName": "WshShipConfirmDocumentJobSet",
      "JobSetPackageName": "/oracle/apps/ess/scm/shipping/shipConfirm/deliveries/"
    }
  ]
}
```
These are the values of a working rule (VERIFIED). The codes and their Meaning columns must agree (S = Ship quantities / Ship requested quantities). JobSetName and JobSetPackageName name Oracle's predefined ship-confirm document job set (VERIFIED: existing rules use it). Leave the bill of lading and packing slip option off unless document sequences for Shipping (categories BOL and PKSLP) exist: Oracle's ship confirm rules page says those sequences are needed for it (GUESS: not tested). Instead of typing the row you can copy a working rule of your own export with `template_row.py` (key column `WSH_SHIP_CONFIRM_RULE.csv:ShipConfirmRuleName`), then set EffectiveStartDate and Description.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code WSH_MANAGE_SHIP_CONFIRM_RULES --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
     "/fscmRestApi/resources/11.13.18.05/shipConfirmRules?q=ShipConfirmRuleName='<NAME>'" --token-cache auto --no-open-browser \
     --output "<RUN_DIR>/rest_readback.json"
   ```
   `count` must be 1.

## Rules and limits
- ShipConfirmRuleName is the key and must be unique (a 16-character name was VERIFIED; maximum not known, GUESS: 30).
- A REST resource exists: `shipConfirmRules` (VERIFIED, GET by ShipConfirmRuleName returns the rule).
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Record FSCRT_HF_GF_SCR1. Export before: 7 rules. Import ProcessId 100004743468045: 0 failed objects. Export after: 8 rules, existing changed 0. REST count 1.
