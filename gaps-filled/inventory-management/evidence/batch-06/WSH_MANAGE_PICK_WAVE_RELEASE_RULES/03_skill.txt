# Manage Pick Wave Release Rules (WSH_MANAGE_PICK_WAVE_RELEASE_RULES): create a new record by FSM CSV

## What it is and when to use
A pick wave release rule holds the default criteria and processing options for releasing sales order lines to the warehouse: organization, staging subinventory, release sequence rule, pick slip grouping rule, optional ship confirm rule and flags such as auto-create deliveries. This skill creates a NEW rule; existing rules (for example each organization's '<org>: Release all orders') are only read.

Use this skill to create a NEW pick wave release rule through the setup task's FSM CSV import (task-level export, then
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
1. An existing inventory organization that has a staging subinventory (only referenced; see Step 2).
2. A release sequence rule and a pick slip grouping rule (only referenced): your own (see `gaps-filled/inventory-management/release-sequence-rules` and `pick-slip-grouping-rules`) or existing ones. A ship confirm rule is optional (`gaps-filled/inventory-management/ship-confirm-rules`).

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code WSH_MANAGE_PICK_WAVE_RELEASE_RULES --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `WSH_PICKING_RULE.csv` (one row per rule).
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
  "WSH_PICKING_RULE.csv": [
    {
      "PickingRuleName": "<NAME>",
      "OrganizationCode": "<inventory organization code>",
      "DefaultStageSubinventory": "<staging subinventory of that organization>",
      "BackordersOnlyFlag": "I",
      "AutoPickConfirmFlag": "N",
      "AutocreateDeliveryFlag": "Y",
      "AcDeliveryCriteria": "Y",
      "DestinationTypeCode": "S",
      "ScheduleDateFromQualifier": "ON",
      "ScheduleDateToQualifier": "ON",
      "RequestedDateFromQualifier": "ON",
      "RequestedDateToQualifier": "ON",
      "StartDateActive": "<TODAY as YYYY/MM/DD> 00:00:00.0",
      "PickSequenceRuleName": "<release sequence rule name>",
      "PickGroupingRuleName": "<pick slip grouping rule name>",
      "ShipConfirmRuleName": "<ship confirm rule name, or leave empty>",
      "FormattedAddress": " - ,, , ,"
    }
  ]
}
```
The flag values are those of Oracle's predefined '<org>: Release all orders' rules in the export (VERIFIED loaded): BackordersOnlyFlag I = include backorders, DestinationTypeCode S, the four date qualifiers ON. FormattedAddress ` - ,, , ,` (a space, a hyphen, two commas, a space, a comma, a space, a comma) is the value every exported rule carries; copy it as shown (VERIFIED loaded).

Choose an inventory organization that has a predefined '<org>: Release all orders' rule in your Step 1 export (`inspect_export.py "<zip>" --grep "Release all orders" --rows 200` lists them with their OrganizationCode), and take the staging subinventory from that row (column DefaultStageSubinventory; `STAGE` in the worked example). Skip an organization whose rule has an empty DefaultStageSubinventory (seen in the export): choose one where it is filled.

The three rule names are only referenced. Use your own test rules (names starting with <PREFIX>) when you have them, otherwise existing ones from the export rows (for example `Default: Scheduled Ship Date` and `Order Number`, seen in the export). ShipConfirmRuleName may stay empty (most exported rules have none). Take your own rule names from the skills that created them, or from the exports of their tasks (WSH_MANAGE_RELEASE_SEQUENCE_RULES, INV_MANAGE_PICK_SLIP_GROUPING_RULES, WSH_MANAGE_SHIP_CONFIRM_RULES, each with `--grep <PREFIX>`); in this export `--grep <PREFIX>` only shows them when an earlier pick wave rule already uses them. Check the organization code live; the command must return `count` 1:
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/inventoryOrganizations?q=OrganizationCode='<org code>'&fields=OrganizationCode,OrganizationName&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/org.json"
```
For the release sequence, pick slip grouping and ship confirm rules no REST check was used: take their names from the export rows or from the skills that created them; a wrong name makes the import fail, so nothing is created.

StartDateActive: use today's date. The server may still be on the previous day (its log can show yesterday's date); a start date of today loaded without problems (VERIFIED). After the import the export also shows `AutodetailPrFlag` `Y`: Oracle fills that default.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code WSH_MANAGE_PICK_WAVE_RELEASE_RULES --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
   It must end with `RESULT: PASS` and show `<NAME>` in the list of prefix values (that list also shows any
   prefix names your new row only refers to, so it can be longer than the added-row count); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- PickingRuleName must be unique (names of 16 and 17 characters VERIFIED; maximum not known, GUESS: 30).
- Never change an organization's existing rule (for example '<org>: Release all orders'); create your own.
- A new rule changes nothing until someone selects it for a pick release (VERIFIED: existing rows changed 0).
- No REST resource is used for this object; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Record FSCRT_HF_GF_PWR1 in an existing test organization, staging subinventory STAGE, referencing the test rules FSCRT_HF_GF_RSR1 (release sequence), FSCRT_HF_GF_PSG1 (pick slip grouping) and FSCRT_HF_GF_SCR1 (ship confirm). Export before: 27 rules. Import ProcessId 100004743535106: 0 failed objects. Export after: 28, existing changed 0.
