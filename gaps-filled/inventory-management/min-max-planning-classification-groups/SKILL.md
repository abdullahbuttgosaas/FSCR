# Manage Min-Max Planning Classification Groups (ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS): create a new record by FSM CSV

## What it is and when to use
Min-max planning classifications group items or item categories with similar attributes so a policy profile can be assigned to them. Classifications live under a classification group (Oracle's seeded group is Default) and have a criterion (for example item category equals X). This skill creates a NEW classification under the existing Default group; the group itself is sent unchanged.

Use this skill to create a NEW min-max planning classification (under the Default classification group) through the setup task's FSM CSV import (task-level export, then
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
1. The seeded classification group Default (exists in every environment, VERIFIED here; only copied unchanged).
2. An item category of the inventory catalog for the criterion (existing; only referenced).

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus the min-max planning package (shared with policy profiles and profile assignments): `ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.csv` (+ _TRANSLATION), `ORA_MIN_MAX_PLANNING_CLASSIFICATION.csv` (+ _TRANSLATION), `ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA.csv`, `ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv` and the profile and assignment CSVs (send no rows for them).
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
  "ORA_MIN_MAX_PLANNING_CLASSIFICATION.csv": [
    {
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.GroupCode": "Default",
      "ClassificationCode": "<NAME>",
      "ClassificationName": "<NAME>",
      "ClassificationDesc": "<NAME> test classification"
    }
  ],
  "ORA_MIN_MAX_PLANNING_CLASSIFICATION_TRANSLATION.csv": [
    {
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.GroupCode": "Default",
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION.ClassificationCode": "<NAME>",
      "ClassificationName": "<NAME>",
      "ClassificationDesc": "<NAME> test classification",
      "Language": "US",
      "SourceLang": "US"
    }
  ],
  "ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA.csv": [
    {
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.GroupCode": "Default",
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION.ClassificationCode": "<NAME>",
      "ClassificationCode": "<NAME>",
      "CriteriaEntity": "1",
      "CriteriaOperator": "1"
    }
  ],
  "ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv": [
    {
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.GroupCode": "Default",
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION.ClassificationCode": "<NAME>",
      "ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA.ClassificationCode": "<NAME>",
      "ClassificationCode": "<NAME>",
      "CriteriaValue": "<category code>",
      "CategoryName": "<category name>"
    }
  ]
}
```
**The parent group row must travel in the same package, unchanged** (hierarchical package: a child row is processed only when its parent is in the ZIP). The builder copies it from your export with `--keep-parent`; add these two options to the Step 2 build command:
```bash
  --keep-parent ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.csv:GroupCode=Default \
  --keep-parent "ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP_TRANSLATION.csv:ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.GroupCode=Default"
```
(VERIFIED: loaded with the Default group copied unchanged; after-export shows the group changed 0.) CriteriaEntity 1 with CriteriaOperator 1 is the criterion of a working classification (item category equals, VERIFIED loaded). CriteriaValue and CategoryName take an item category of the inventory catalog: copy them from an existing classification in your own export, or read a category live (GUESS: REST `itemCatalogs` / categories; not tested). Instead of typing the rows you can copy a working classification of your export with `template_row.py` (key columns: ClassificationCode in the classification and criteria CSVs, `ORA_MIN_MAX_PLANNING_CLASSIFICATION.ClassificationCode` in the translation CSV).

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
     --after "<RUN_DIR>/export_after/<zip>" --prefix <PREFIX> \
     --ignore-col ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv:CategoryName
   ```
   This package's export shows the category NAME of id-based criteria rows in
   `ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv` differently from one export to the next (VERIFIED: two
   exports with no import in between differed; the stored CriteriaValue stays the same), so the compare leaves out
   that one column.
   It must end with `RESULT: PASS` and list `<NAME>` among the added codes; existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- ClassificationCode must be unique within the group (a 16-character code VERIFIED; maximum not known, GUESS: 80).
- Never change the Default group or other people's classifications.
- This package is shared with Manage Min-Max Planning Policy Profiles and Policy Profile Assignments: run their tests one after the other.
- Normal in the log: a detail line MscPolicyAssocEnt2 with 0 rows processed.
- No REST resource for classifications was checked; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Record FSCRT_HF_GF_MMC1 under group Default. Export before: 4 classifications. Import ProcessId 100004743518951: 0 failed objects. Export after: 5 classifications (criteria, values and translations 5 each), Default group changed 0.
