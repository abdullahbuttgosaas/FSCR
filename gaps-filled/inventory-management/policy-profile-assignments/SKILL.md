# Policy Profile Assignments (ORA_INV_POLICY_PROFILE_ASSIGNMENTS): create a new record by FSM CSV

## What it is and when to use
Policy Profile Assignments is the feature task behind Manage Min-Max Planning Policy Profile Assignments: it exports and imports the same min-max package. An assignment links a policy profile to a min-max classification for an inventory organization and subinventory. This skill assigns YOUR OWN profile to YOUR OWN classification; no existing assignment changes.

Use this skill to create a NEW assignment of your own min-max policy profile to your own classification through the setup task's FSM CSV import (task-level export, then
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
| `<NAME>` | here: the code of YOUR OWN min-max classification (it starts with `<PREFIX>` and already exists); the assignment has no name of its own |
| `<org code>` | an inventory organization code, read by REST (see Step 2) |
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
1. A min-max classification of your own (code starting with <PREFIX>) and a min-max policy profile of your own (code starting with <PREFIX>). Find them in the Step 1 export (`--grep <PREFIX>`: rows of `ORA_MIN_MAX_PLANNING_CLASSIFICATION.csv` and `ORA_MIN_MAX_PLANNING_POLICY_PROFILE.csv`). If one is missing, or every profile of your own is already paired with your classification (prerequisite 2), create a new one first with `gaps-filled/inventory-management/min-max-planning-classification-groups/SKILL.md` or `min-max-planning-policy-profiles/SKILL.md`, in its own subfolder of `<RUN_DIR>` (for example `<RUN_DIR>/prereq`). Then rename `<RUN_DIR>/export_before` (for example to `export_before_old`) and run Step 1 again, so that folder holds only the new export.
2. The pair (classification, profile) must not be assigned yet: no `ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT.csv` row in the Step 1 export with both your ClassificationCode and your PolicyCode. A classification may carry several profiles (VERIFIED: existing rows do), so a new pair is enough. If your classification already has one of your profiles, pair it with another of your own profiles.
3. An existing inventory organization and one of its subinventories (only referenced).
4. For this task the Step 1 name check is about the pair: the assignment has no name of its own, so `<NAME>` in this skill means your classification code, and the check is prerequisite 2.

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_INV_POLICY_PROFILE_ASSIGNMENTS --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus the same min-max package as Manage Min-Max Planning Policy Profile Assignments (VERIFIED: same CSV files): `ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT.csv`, `ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT_ORG.csv`, plus the classification group, classification, classification criteria, criteria value and policy profile CSVs and their translation CSVs.
Name check for this task (see Prerequisites): your classification and your profile must both be in the export, and
no `ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT.csv` row may have both your ClassificationCode and your PolicyCode:
`inspect_export.py "<zip>" --grep <your classification code>` must show no `row:` line in that CSV with exactly
that pair (`--grep` matches part of a value, so another classification whose code merely starts the same way can
show up; that one does not block you). If the pair is already assigned, use another profile or classification of
your own; never change an existing assignment.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT.csv": [
    {
      "ClassificationCode": "<your classification code>",
      "PolicyCode": "<your policy profile code>",
      "IncludeInCal": "1",
      "GroupCode": "<classification group code, e.g. Default>"
    }
  ],
  "ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT_ORG.csv": [
    {
      "ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT.ClassificationCode": "<your classification code>",
      "ORA_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENT.PolicyCode": "<your policy profile code>",
      "OrganizationId": "<organization id, read by REST>",
      "SubinventoryId": "<subinventory id of that organization, read by REST>"
    }
  ]
}
```
IncludeInCal 1 is the value of every exported assignment (VERIFIED loaded). GroupCode is the classification group your classification belongs to (column `ORA_MIN_MAX_PLANNING_CLASSIFICATION_GROUP.GroupCode` of its row in `ORA_MIN_MAX_PLANNING_CLASSIFICATION.csv`; `Default` in the worked example). Send no rows for the classification, group or profile CSVs: they are only referenced.

Pick any of your own classifications and profiles whose pair is not assigned yet (prerequisite 2). For the organization, any inventory organization will do; list some and use one OrganizationCode as `<org code>`:
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/inventoryOrganizations?limit=5&fields=OrganizationCode,OrganizationName&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/orgs.json"
```

The organization row takes internal ids; never copy them from an export, read them live:
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/inventoryOrganizations?q=OrganizationCode='<org code>'&fields=OrganizationId,OrganizationCode&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/org.json"
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/subinventories?q=OrganizationCode='<org code>'&fields=SecondaryInventoryName,SubinventoryId&onlyData=true&limit=5" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/sub.json"
```
Use OrganizationId from org.json and the SubinventoryId of one subinventory from sub.json (VERIFIED loaded with both ids; an assignment with SubinventoryId left empty was not tried, GUESS).

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_INV_POLICY_PROFILE_ASSIGNMENTS --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
   It must end with `RESULT: PASS` and show `<NAME>` in the list of prefix values (that list also shows any
   prefix names your new row only refers to, so it can be longer than the added-row count); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- Assign only your own profiles to your own classifications; never change or re-send other assignments.
- This package is shared with Manage Min-Max Planning Policy Profile Assignments (ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENTS), Manage Min-Max Classification Groups and Manage Min-Max Planning Policy Profiles: run their tests one after the other.
- The import log counts 2 objects for 1 assignment (the organization row is reported as `already processed`) (VERIFIED).
- Export noise (VERIFIED): `ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv` shows the category NAME of id-based criteria differently from one export to the next (two exports with no import in between differed), while the stored CriteriaValue stays the same. That is why the compare in Step 4 leaves out that one column.
- No REST resource is used for this object; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Assignment of profile FSCRT_HF_GF_MMP1 to classification FSCRT_HF_GF_MMC1R (group Default) for an existing test organization and subinventory. Export before: 3 assignments. Import ProcessId 100004743535116: 0 failed objects. Export after: 5 (this one and the one of the sibling task Manage Min-Max Planning Policy Profile Assignments (ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENTS), loaded just before), existing changed 0.
