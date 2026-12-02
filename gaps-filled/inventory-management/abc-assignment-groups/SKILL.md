# Manage ABC Assignment Groups (INV_MANAGE_ABC_ASSIGNMENT_GROUPS): create a new record by FSM CSV

## What it is and when to use
An ABC assignment group links one ABC classification set (compile) of an inventory organization with the ABC classes its items can be assigned to, in sequence order. This skill creates a NEW assignment group that uses YOUR OWN classification set and YOUR OWN ABC class; it does not compile or assign items.

Use this skill to create a NEW ABC assignment group (with its class list) through the setup task's FSM CSV import (task-level export, then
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
| `<NAME>` | the new record's code: `<PREFIX>` plus a short upper-case suffix, max 40 characters in total |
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
1. An ABC class of your own (name starting with <PREFIX>) in an inventory organization. Check the Step 1 export for an `INV_ABC_CLASS.csv` row with your prefix. If there is none, create one first with the skill `gaps-filled/inventory-management/abc-classes/SKILL.md` (its own run folder).
2. An ABC classification set of your own (name starting with <PREFIX>) in the SAME organization. Check the Step 1 export for an `INV_ABC_COMPILE_HEADER.csv` row with your prefix. If there is none, create one first with the skill `gaps-filled/inventory-management/abc-classification-sets/SKILL.md` (its own run folder).
3. Re-run Step 1 after creating a prerequisite, so the before-export already holds it.

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code INV_MANAGE_ABC_ASSIGNMENT_GROUPS --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus the ABC package (shared with Manage ABC Classes and Manage ABC Classification Sets): `INV_ABC_ASSIGNMENT_GROUP.csv` (the group), `INV_ABC_ASSIGNMENT_GROUP_CLASS.csv` (its classes), `INV_ABC_CLASS.csv`, `INV_ABC_COMPILE_HEADER.csv`.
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
  "INV_ABC_ASSIGNMENT_GROUP.csv": [
    {
      "AssignmentGroupName": "<NAME>",
      "OrganizationCode": "<organization code of your set and class>",
      "CompileName": "<your classification set name>",
      "ItemScopeType": "1"
    }
  ],
  "INV_ABC_ASSIGNMENT_GROUP_CLASS.csv": [
    {
      "INV_ABC_ASSIGNMENT_GROUP.AssignmentGroupName": "<NAME>",
      "INV_ABC_ASSIGNMENT_GROUP.OrganizationCode": "<organization code of your set and class>",
      "INV_ABC_ASSIGNMENT_GROUP.CompileName": "<your classification set name>",
      "SequenceNumber": "1",
      "AbcClassName": "<your ABC class name>"
    }
  ]
}
```
The child row repeats the three key columns of its group (name, organization, classification set). ItemScopeType 1 = organization scope, the value of the organization-wide groups in the export (VERIFIED loaded with an organization-scope set). Add one class row per class (SequenceNumber 1, 2, ...); one class is enough (VERIFIED). Send no rows for `INV_ABC_CLASS.csv` or `INV_ABC_COMPILE_HEADER.csv`: the class and the set are only referenced.

Find your class and set in the Step 1 export (same package): `inspect_export.py "<zip>" --grep <PREFIX>` lists the `INV_ABC_CLASS.csv` and `INV_ABC_COMPILE_HEADER.csv` rows whose names start with your prefix, with their OrganizationCode. Use a class and a set of the SAME organization. When you have several, any of them will do; prefer a set that no `INV_ABC_ASSIGNMENT_GROUP.csv` row uses yet (`--grep <set name>` shows the groups that use it).

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code INV_MANAGE_ABC_ASSIGNMENT_GROUPS --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
- AssignmentGroupName must be unique within the organization (a 16-character name VERIFIED; maximum not known, GUESS: 40).
- This package is shared with Manage ABC Classes and Manage ABC Classification Sets: run their tests one after the other.
- Reference only your own classification set and classes; never add classes to someone else's group.
- Creating the group does not compile the set or assign items (VERIFIED: existing rows changed 0).
- Import log: the class row is reported under the group business object (`This object was already processed`); 2 objects processed for 1 group with 1 class (VERIFIED).
- No REST resource is used for this object; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Record FSCRT_HF_GF_AAG1 using set FSCRT_HF_GF_ACS1 and class FSCRT_HF_GF_ABC1 in an existing test organization. Export before: 48 groups, 124 group classes. Import ProcessId 100004744491673: 0 failed objects. Export after: 49 and 125, existing changed 0.
