---
task_code: CST_MANAGE_OVERHEAD_COST_ELEMENT_GROUPS
---
# Manage Overhead Cost Element Groups (CST_MANAGE_OVERHEAD_COST_ELEMENT_GROUPS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.1. 1.0.1: Prerequisite 2 checks the element in the cost elements export (a fresh tester found that this task's own export does not list a new element). ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
An overhead cost element group is a named list of cost elements, kept for one cost organization, that overhead rules use as their base (for example overhead as a percentage of material costs). This skill creates one new group with one cost element in a cost organization you may use; no overhead rule uses it.

Use this skill to create a NEW overhead cost element group with one cost element through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new record's code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 30 characters |
| `<COST_ORG>` | the NAME of a cost organization the signed-in account has a data grant on (Prerequisite 1) |
| `<ELEMENT>`, `<ELEMENT_SET>` | an OVERHEAD cost element code and its set (Prerequisite 2) |
| `<TODAY>` | today's date as `YYYY/MM/DD` (only where a row asks for it) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (the person signs in in the browser with their own Oracle account; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. The FSCR export and import commands below already carry `--token-cache auto --no-open-browser`; `rest_read.py` adds them itself, and the other helpers work offline. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED" if you may not).

Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user. Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
1. Find a cost organization the signed-in account may use. Rows for any other cost organization are refused with `FND_CMN_INVALID_ATTRB_API_SERV` "The value of the attribute CostOrganizationId isn't valid" (VERIFIED). Run Step 1's export first, then:
```bash
python3 "<GF_SCRIPTS>/cost_org_access.py" "<FSCR>" "<RUN>/export_before/"*.zip
```
It prints the cost organization names of the account's data grants (it reads the signed-in user from the export metadata and never prints it). Take one printed name as `<COST_ORG>`. If it prints 0 grants, stop: the account needs a Cost Accountant data grant on a cost organization (task Manage Cost Organization Data Access for Users); do not grant it yourself unless you were told to.
2. An OVERHEAD cost element to put in the group. Use your own, made with the skill `manage-cost-elements` (same `gaps-filled/cost-management` folder); if it already exists, do not create it again. Check it in a read-only export of the cost elements task (this task's own export lists only elements already used in a group, so a new element is not there; cost elements have no REST resource):
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code CST_MANAGE_COST_ELEMENTS --data --wait-seconds 600 --poll-interval 15   --output-dir "<RUN>/elements" --token-cache auto --no-open-browser > "<RUN>/elements.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/elements/"*.zip --grep <ELEMENT>
```
There must be a `row:` line in `CST_COST_ELEMENT.csv` whose `CostElementCode` equals `<ELEMENT>` and whose `CostElementType` is `OVERHEAD`; its `SetCode` is `<ELEMENT_SET>` (VERIFIED with an own OVERHEAD element in `COMMON`). If the export gives no zip (a read timeout was seen), run it once more into a new folder (`<RUN>/elements2`); if that fails too, stop and report it: do not guess.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CST_MANAGE_OVERHEAD_COST_ELEMENT_GROUPS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `CST_COST_ELEMENT_GROUP.csv` (columns `GroupCode, EffectiveStartDate, Name, GroupDesc, InactiveFlag, IsSeed`; `Name` is the COST ORGANIZATION name; 18 rows in our test) and `ORA_COST_ELEMENT_GROUP_DETAIL.csv` (columns `CST_COST_ELEMENT_GROUP.GroupCode, CST_COST_ELEMENT_GROUP.EffectiveStartDate, CST_COST_ELEMENT_GROUP.Name, ElementType, CostElementCode, SetCode`; 19 rows in our test).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "CST_COST_ELEMENT_GROUP.csv": [
    {"GroupCode": "<NAME>", "EffectiveStartDate": "0001/01/01", "Name": "<COST_ORG>",
     "GroupDesc": "<NAME> test overhead cost element group", "InactiveFlag": "N"}
  ],
  "ORA_COST_ELEMENT_GROUP_DETAIL.csv": [
    {"CST_COST_ELEMENT_GROUP.GroupCode": "<NAME>", "CST_COST_ELEMENT_GROUP.EffectiveStartDate": "0001/01/01",
     "CST_COST_ELEMENT_GROUP.Name": "<COST_ORG>", "ElementType": "OVERHEAD", "CostElementCode": "<ELEMENT>",
     "SetCode": "<ELEMENT_SET>"}
  ]
}
```
`EffectiveStartDate` `0001/01/01` as on every exported row (VERIFIED). `ElementType` is the cost element's type (`OVERHEAD` for an overhead element; VERIFIED). The detail row points to its group through the three `CST_COST_ELEMENT_GROUP.` columns; send group and detail in the same package (VERIFIED). Leave `IsSeed` empty.

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len GroupCode=30
```
It must print `wrote ... load.zip` with 1 row in each of the two CSVs and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CST_MANAGE_OVERHEAD_COST_ELEMENT_GROUPS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; it is the only key to the full process log; if the grep prints nothing, the ProcessId is the 15-digit number in the file names under `<RUN>/import`).
Success (VERIFIED): `Status: Completed successfully` and the last line `IMPORT RESULT: OK (0 failed objects)`. `StatusCode: (unknown)` in FSCR's own output is normal. If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4 (the record may already exist).

## Step 4: Read back
1. Export again (same command as Step 1, output folder `<RUN>/export_after`; again exactly one `*.zip`), then compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in `CST_COST_ELEMENT_GROUP.csv` and in `ORA_COST_ELEMENT_GROUP_DETAIL.csv` (ONE new row each; the detail line also prints `<ELEMENT>` when it has your prefix). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. There is no REST resource for this object (VERIFIED: GET returns HTTP 404 for the names tried: `costElementGroups`, `overheadCostElementGroups`). The export compare in step 1 is the proof.

## Rules and limits
- Create a NEW group only; adding elements to an existing group changes the base of live overhead rules.
- The group belongs to the cost organization in `Name`; it only references that cost organization and does not change it.
- The import log counts the detail row under the group ("This object was already processed"); the export compare is the proof for the detail row.
- `GroupCode` maximum 30 is a GUESS (an 18-character code was VERIFIED).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_CM2_OG1` with own element `GAPFILL_AB_CM1_CE1`, ProcessId 100004743560139: groups 18 -> 19, details 19 -> 20, existing changed 0. First try on a cost organization the account had no grant on (ProcessId 100004744524864) was refused with `CostOrganizationId isn't valid`; nothing was created.
