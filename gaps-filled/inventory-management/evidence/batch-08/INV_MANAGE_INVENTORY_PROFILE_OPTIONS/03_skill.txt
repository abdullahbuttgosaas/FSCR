# Manage Inventory Profile Options (INV_MANAGE_INVENTORY_PROFILE_OPTIONS): create a new record by FSM CSV

## What it is and when to use
Profile options are named settings of the Inventory Management product, set at site, product or user level. This task's export holds the Inventory Management product's profile options. This skill creates a NEW profile option of your own (definition, its levels, and a site value) that no program reads, so no existing setting changes. Use it to prove the CSV route and as a pattern for real profile options; to CHANGE an existing option's value, use test-and-restore instead (not covered here).

Use this skill to create a NEW profile option (definition, levels and a site value) of your own through the setup task's FSM CSV import (task-level export, then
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
| `<NAME>` | the new record's code: `<PREFIX>` plus a short upper-case suffix, max 80 characters in total |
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
  --task-code INV_MANAGE_INVENTORY_PROFILE_OPTIONS --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `FND_APP_PROFILE_OPTION.csv` (definitions), `ORA_FND_APP_PROFILE_OPTION_LEVEL.csv` (one row per level: SITE, PRODUCT, USER) and `FND_APP_PROFILE_VALUE.csv` (values); the level and value rows are children of the definition.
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
  "FND_APP_PROFILE_OPTION.csv": [
    {
      "ProfileOptionName": "<NAME>",
      "ApplicationId": "401",
      "ModuleId": "<ModuleId read by REST>",
      "Description": "<NAME> test profile option",
      "StartDateActive": "<TODAY as YYYY/MM/DD>",
      "UserProfileOptionName": "<NAME>"
    }
  ],
  "ORA_FND_APP_PROFILE_OPTION_LEVEL.csv": [
    {
      "FND_APP_PROFILE_OPTION.ProfileOptionName": "<NAME>",
      "FND_APP_PROFILE_OPTION.ApplicationId": "401",
      "LevelName": "SITE",
      "UpdateableFlag": "Y",
      "EnabledFlag": "Y"
    },
    {
      "FND_APP_PROFILE_OPTION.ProfileOptionName": "<NAME>",
      "FND_APP_PROFILE_OPTION.ApplicationId": "401",
      "LevelName": "PRODUCT",
      "UpdateableFlag": "N",
      "EnabledFlag": "N"
    },
    {
      "FND_APP_PROFILE_OPTION.ProfileOptionName": "<NAME>",
      "FND_APP_PROFILE_OPTION.ApplicationId": "401",
      "LevelName": "USER",
      "UpdateableFlag": "N",
      "EnabledFlag": "N"
    }
  ],
  "FND_APP_PROFILE_VALUE.csv": [
    {
      "FND_APP_PROFILE_OPTION.ProfileOptionName": "<NAME>",
      "FND_APP_PROFILE_OPTION.ApplicationId": "401",
      "LevelName": "SITE",
      "LevelValue": "SITE",
      "ProfileOptionValue": "<NAME>"
    }
  ]
}
```
ApplicationId 401 is the Inventory Management product's fixed application id: every profile option in this task's export carries it (VERIFIED). The three level rows copy the pattern of the existing options (SITE enabled and updatable, PRODUCT and USER disabled; VERIFIED loaded). SqlValidation is left empty, so the value is free text.

**ModuleId**: the Inventory Management module's id, read live from a lookup type of the same module (VERIFIED: same ModuleId as most profile options in this export, and accepted):
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/standardLookups?q=LookupType='INV_LPN_CONTEXT'&fields=LookupType,ModuleId&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/module.json"
python3 -c "import json;print(json.load(open('<RUN_DIR>/module.json'))['items'][0]['ModuleId'])"
```
All three CSVs have CreatedBy and LastUpdatedBy columns: the build command below fills them from the export's metadata (`--audit-from-metadata`); never type a user name.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip" --audit-from-metadata
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code INV_MANAGE_INVENTORY_PROFILE_OPTIONS --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
   It must end with `RESULT: PASS`, and `<NAME>` must appear in the bracketed list after `<PREFIX> rows added N` on the
   line of each CSV you sent rows for (N is the number of your rows in that CSV; the list also shows any prefix names
   your rows only refer to, so it can be longer than N); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- ProfileOptionName must be unique across all products (names of 16 and 17 characters VERIFIED; GUESS: up to 80).
- Never send a row for an existing profile option or value: that would change a setting other people use.
- The definition, its levels and its value go in ONE package (the children are processed only with their parent row in the same ZIP).
- The import log counts 1 object for the whole profile option (VERIFIED; its business object line may be named after the profile values); the export compare shows 1 + 3 + 1 rows added.
- No REST resource is used for this object; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Profile option FSCRT_HF_GF_IPO1 with a site value. Export before: 46 options. Import ProcessId 100004743573072: 0 failed objects. Export after: 47 options (+3 level rows, +1 value), existing changed 0.
