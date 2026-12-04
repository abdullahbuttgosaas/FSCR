# Default Classification Group (ORA_INV_DEFAULT_CLASSIFICATION_GROUP): create a new record by FSM CSV

## What it is and when to use
Default Classification Group is the feature task for min-max classification groups: it exports and imports the min-max planning package (classification groups, classifications, policy profiles, assignments). A classification group holds min-max classifications for one item catalog. This skill creates a NEW classification group of your own; it does not change which group is the default and adds nothing to existing groups.

Use this skill to create a NEW min-max classification group through the setup task's FSM CSV import (task-level export, then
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
  --task-code ORA_INV_DEFAULT_CLASSIFICATION_GROUP --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus the min-max planning package (VERIFIED, same CSVs as Manage Min-Max Classification Groups): `ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.csv` (+ _TRANSLATION) plus `ORA_MIN_MAX_PLANNING_CLASSIFICATION.csv` (+ _TRANSLATION), `..._CLASSIFICATION_CRITERIA.csv`, `..._CLASSIFICATION_CRITERIA_VALUE.csv`, `ORA_MIN_MAX_PLANNING_POLICY_PROFILE.csv` (+ _TRANSLATION), `ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT.csv` and `..._ASSIGNMENT_ORG.csv` (send no rows for them).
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
  "ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.csv": [
    {
      "GroupCode": "<NAME>",
      "Description": "<NAME> test classification group",
      "GroupName": "<NAME>",
      "CatalogCode": "<item catalog code, e.g. the one of the existing Default group>"
    }
  ],
  "ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP_TRANSLATION.csv": [
    {
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.GroupCode": "<NAME>",
      "GroupName": "<NAME>",
      "Description": "<NAME> test classification group",
      "Language": "US",
      "SourceLang": "US"
    }
  ]
}
```
CatalogCode: use the CatalogCode of the row with GroupCode `Default` in `ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.csv` of your Step 1 export (`Material` in the worked example, VERIFIED loaded); it is only referenced.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_INV_DEFAULT_CLASSIFICATION_GROUP --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
     --after "<RUN_DIR>/export_after/<zip>" --prefix <PREFIX> \
     --ignore-col ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv:CategoryName
   ```
   It must end with `RESULT: PASS`, and `<NAME>` must appear in the bracketed list after `<PREFIX> rows added N` on the
   line of each CSV you sent rows for (N is the number of your rows in that CSV; the list also shows any prefix names
   your rows only refer to, so it can be longer than N); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- GroupCode must be unique (a 15-character code VERIFIED; maximum not known, GUESS: 30).
- Never re-send the seeded Default group or change which group is the default.
- This package is shared with the other min-max tasks (classification groups, policy profiles, policy profile assignments): run their tests one after the other.
- Export noise (VERIFIED): `ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv` shows the category NAME of id-based criteria differently from one export to the next, so the compare leaves out that one column.
- Import log (VERIFIED): it counts 4 objects for one group, the group is reported as `already processed` under the classification object, and the only row-count line may say `0 rows were processed`; that is normal for this package. The export compare is the proof.
- No REST resource is used for this object; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Group FSCRT_HF_GF_CG1 for catalog Material. Export before: 1 group. Import ProcessId 100004743570856: 0 failed objects. Export after: 2 groups, existing changed 0.
