---
task_code: CST_MANAGE_COST_ORGANIZATIONS
---
# Manage Cost Organizations (CST_MANAGE_COST_ORGANIZATIONS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.1. v1.0.1: the code limit is 18 characters, not 30 (fresh test: a 19-character code was refused with a misleading error). ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A cost organization groups inventory organizations for costing; it belongs to one legal entity. Cost books, inventory organizations and data access are attached to it in other tasks (Manage Cost Organization Relationships, Manage Cost Organization Data Access for Users). This skill creates one new cost organization on a legal entity of your own; nothing is attached to it.

Use this skill to create a NEW cost organization through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare and REST `costOrganizations`. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your new cost organization's name and code: `<PREFIX>` plus a short upper-case suffix (letters, digits, `_`), at most 18 characters (VERIFIED limit of the cost organization code) |
| `<LE>` | the `LegalEntityIdentifier` of a legal entity of your own (Prerequisite 1) |
| `<START>` | the start date `YYYY/MM/DD` (today or earlier) |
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
1. A legal entity of your own. Use the skill `gaps-filled/common-features/test-legal-entity` (if your test legal entity already exists, do not create it again). Read its identifier live:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" legalEntitiesLOV "q=Name LIKE '<PREFIX>%'" limit=20 --fields Name,LegalEntityIdentifier
```
`<LE>` = its `LegalEntityIdentifier` (VERIFIED: for our own test legal entity it equals the name). Never use a real company's legal entity for a test (the cost organization would show in its lists).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CST_MANAGE_COST_ORGANIZATIONS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `CST_COST_ORGANIZATION.csv` (every cost organization: 14 rows when this skill was written; counts grow; 15 columns from `ClassificationCode` to `RangeEndDate`). `OrganizationCode` on existing rows is a long generated key (id and time stamp); your new row can carry your own code (VERIFIED).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "CST_COST_ORGANIZATION.csv": [
    {"ClassificationCode": "CST", "Name": "<NAME>", "EffectiveStartDate": "<START>", "EffectiveEndDate": "4712/12/31",
     "OrganizationCode": "<NAME>", "InternalExternalFlag": "INT", "Status": "A", "OrgInformation2": "<NAME>",
     "EffectiveStartDate1": "<START>", "EffectiveEndDate1": "4712/12/31", "ClassificationCode1": "CST",
     "LegalEntityIdentifier": "<LE>"}
  ]
}
```
`OrgInformation2` is the cost organization code that pages and REST show (`CostOrganizationCode`); `OrganizationCode` is the import key (VERIFIED: both set to `<NAME>`). The other values copy the existing rows (VERIFIED). Leave `InternalAddressLine`, `RangeStartDate` and `RangeEndDate` empty.

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len Name=30 --max-len OrganizationCode=18 --max-len OrgInformation2=18
```
It must print `wrote ... load.zip` with 1 row in `CST_COST_ORGANIZATION.csv` and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CST_MANAGE_COST_ORGANIZATIONS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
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
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in `CST_COST_ORGANIZATION.csv` (`rows added 1`; the list also prints `<LE>` when it has your prefix). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. REST (read only; VERIFIED resource):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" costOrganizations "q=CostOrganizationName='<NAME>'" --fields CostOrganizationCode,CostOrganizationName,LegalEntityName
```
Expected (VERIFIED): `count 1`, code and name `<NAME>`, `LegalEntityName` = your legal entity.

## Rules and limits
- Create a NEW cost organization only, on your own legal entity; never change an existing one (inventory organizations and costs hang off it).
- Do not attach inventory organizations or cost books to the test cost organization (task Manage Cost Organization Relationships).
- `OrgInformation2` (the cost organization code) takes at most 18 characters (VERIFIED: 18 accepted; 19 refused). A longer code is refused with `FND_CMN_REQ_ATTRIB_API_SERV` "You must provide a value for the Cost Organization Code attribute" although the value is in the file; the build's `--max-len OrgInformation2=18` stops it before the import.
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_CM4_CO1` on own test legal entity `GAPFILL_AB_B14_LE1`, ProcessId 100004744527018: cost organizations 14 -> 15, existing changed 0; REST `costOrganizations` count 1. Fresh test v1.0.0 with a 19-character name: refused twice (ProcessIds 100004744525432, 100004743560456, nothing created); an 18-character code passed (ProcessId 100004744526580).
