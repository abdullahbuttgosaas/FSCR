# Manage Picking Rule Assignments (INV_MANAGE_PICKING_RULE_ASSIGNMENTS): create a new record by FSM CSV

## What it is and when to use
A picking rule assignment tells Oracle in which inventory organization, with which sequence number and for which criteria (item, customer, transaction type, ...) a picking rule applies. This skill assigns YOUR OWN picking rule to an organization, DISABLED, so it can never change how anyone's orders are picked.

Use this skill to create a NEW picking rule assignment (selection criterion) for your own picking rule through the setup task's FSM CSV import (task-level export, then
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
| `<NAME>` | here: the name of YOUR OWN picking rule (it starts with `<PREFIX>` and already exists); the assignment has no name of its own |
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
1. A picking rule of your own (RuleName starting with <PREFIX>) with no assignment yet. Check the Step 1 export: `inspect_export.py "<zip>" --grep <your picking rule>` must show the rule in `ORA_INV_RULE.csv` and no `INV_RULE_SELECTION_CRITERION.csv` row for it. If you have no free rule, create one first with the skill `gaps-filled/inventory-management/picking-rules/SKILL.md` (its own run folder), then re-run Step 1.
2. An existing inventory organization (only referenced).
3. For this task the Step 1 name check is about your rule: the assignment has no name of its own, so `<NAME>` in this skill means your picking rule's name (it must already exist in `ORA_INV_RULE.csv`) and the check is that no `INV_RULE_SELECTION_CRITERION.csv` row carries it yet.

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code INV_MANAGE_PICKING_RULE_ASSIGNMENTS --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_INV_RULE.csv` (picking rules), `ORA_INV_RULE_TRANSLATION.csv` and `INV_RULE_SELECTION_CRITERION.csv` (the assignments, child of the rule).
Name check for this task (see Prerequisites): your picking rule must be in `ORA_INV_RULE.csv`, and no
`INV_RULE_SELECTION_CRITERION.csv` row may carry it yet: `inspect_export.py "<zip>" --grep <your picking rule>` must
show no `row:` line in `INV_RULE_SELECTION_CRITERION.csv` whose `ORA_INV_RULE.RuleName` equals your rule exactly
(`--grep` matches part of a value, so another rule whose name merely starts the same way can show up; that one does
not block you). If your rule already has an assignment, use another rule of your own; never change an existing
assignment.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "INV_RULE_SELECTION_CRITERION.csv": [
    {
      "ORA_INV_RULE.RuleName": "<your picking rule>",
      "SequenceNumber": "<a sequence number no assignment of that organization uses>",
      "FromOrganizationCode": "<inventory organization code>",
      "RuleTypeCode": "2",
      "ReturnTypeCode": "R",
      "EnabledFlag": "N",
      "DateTypeCode": "11"
    }
  ]
}
```
The assignment is a CHILD of the picking rule: Oracle processes it only when the rule's own rows are in the same ZIP. The `--keep-parent` options in the build command below copy your rule's `ORA_INV_RULE.csv` and `ORA_INV_RULE_TRANSLATION.csv` rows from the before-export UNCHANGED (VERIFIED: the after-export shows them changed 0). Never copy someone else's rule.

RuleTypeCode 2 (picking), ReturnTypeCode R and DateTypeCode 11 are the values of every exported assignment (VERIFIED loaded). EnabledFlag `N` keeps the assignment inactive (VERIFIED loaded); keep it N in a shared environment. Choose the organization first: one that already appears in `INV_RULE_SELECTION_CRITERION.csv` rows of your export is a known picking organization (or read one by REST as shown below). Then list every assignment of that organization: `inspect_export.py "<zip>" --grep <org code> --rows 500`, and pick a SequenceNumber that none of its `INV_RULE_SELECTION_CRITERION.csv` rows uses (earlier tests used 901 and 902; take a free number such as one above the highest you see). Leave the other criteria (item, customer, subinventory, ...) empty unless you need them.

Read an organization code live:
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/inventoryOrganizations?limit=5&fields=OrganizationCode,OrganizationName&onlyData=true" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/orgs.json"
```

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip" \
  --keep-parent "ORA_INV_RULE.csv:RuleName=<your picking rule>" \
  --keep-parent "ORA_INV_RULE_TRANSLATION.csv:ORA_INV_RULE.RuleName=<your picking rule>"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code INV_MANAGE_PICKING_RULE_ASSIGNMENTS --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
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
   In the compare, `ORA_INV_RULE.csv` and `ORA_INV_RULE_TRANSLATION.csv` show `rows added 0` because your rule existed before; only `INV_RULE_SELECTION_CRITERION.csv` gains a row.
   It must end with `RESULT: PASS` and show `<NAME>` in the list of prefix values (that list also shows any
   prefix names your new row only refers to, so it can be longer than the added-row count); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- Assign only your own picking rule; never add, change or re-send assignments of other rules.
- Keep EnabledFlag N: an enabled assignment would take part in picking for that organization.
- The import log counts 2 objects (your rule and its assignment); the rule is reported as `already processed` under the assignment. The after-export must show `ORA_INV_RULE.csv` existing changed 0 (VERIFIED).
- No REST resource is used for this object; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Assignment of the test rule FSCRT_HF_GF_PR1 to an existing test organization, sequence 901, disabled. Export before: 18 assignments. Import ProcessId 100004743533439: 0 failed objects (2 processed: rule copied unchanged plus assignment). Export after: 19, rules changed 0.
