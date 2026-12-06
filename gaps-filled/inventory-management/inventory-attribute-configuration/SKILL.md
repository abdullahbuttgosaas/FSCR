# Inventory Attribute Configurations (ORA_INVENTORY_ATTRIBUTE_CONFIGURATION): make an organization-specific inventory attribute apply to an own organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 14 (sitting 7, AB), 2026-12-07. Version 1.0.1. Counts in the examples grow as people add records.

## What it is and when to use
Inventory attribute configurations set up the inventory attributes of lots, serials and plain items (country of origin, project, task, item expiration date, item grade, ...). Each attribute has one setup row (header); an attribute whose `ApplicabilityCode` is `ORA_SPECIFIC_ORGANIZATION` applies only to the organizations listed in its applicability rows (child). Before the first test the test environment had 5 headers and no applicability rows (VERIFIED; counts grow as people add rows).
This skill adds ONE applicability row for YOUR OWN test inventory organization under an existing organization-specific header. The header travels unchanged and the compare proves it. Only your organization is added, and nobody uses it. Never add another organization, never change a header, and never add a new attribute header (the attribute columns are a fixed set).
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows added, headers unchanged) and the REST resource `inventoryAttributeSetups` (child `attributeApplicabilities`). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code; it must contain `<PREFIX>` (Prerequisite 1) |
| `<ATTRIBUTE>` | the `ColumnName` of a header with `ApplicabilityCode` `ORA_SPECIFIC_ORGANIZATION` (e.g. `ITEM_EXPIRATION_DATE`, VERIFIED) |

Use absolute paths. On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, write paths as `E:/...` and `python` for `python3`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses): `cd "<FSCR>"; python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`. Skip it if you were told a sign-in is active. A sign-in lasts about an hour; on HTTP 401/403 sign in again and carry on.
Privacy: FSCR file names start with the environment name and logs name the submitting user: quote only codes, counts and ProcessIds in reports.

## Prerequisites
1. **Your own test inventory organization `<ORG>`** (its code contains `<PREFIX>`; nobody else uses it).
```bash
mkdir -p "<RUN>" && cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<ORG>'" --fields OrganizationId,OrganizationCode
```
Want the line `count 1 hasMore False` (VERIFIED output form). If you have none, create one with Prerequisite 1 of the gap skill `../subinventories-and-locators/SKILL.md` (same folder level as this skill; `plant_row.py` + the inventory organization CSV, VERIFIED). Run it in its own run folder.
2. **An organization-specific header `<ATTRIBUTE>` exists** (Step 1 shows it) and `<ORG>` is not yet among its applicability rows (Step 1 checks it).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_INVENTORY_ATTRIBUTE_CONFIGURATION --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep ORA_SPECIFIC_ORGANIZATION
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the first line (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name.
Expected package (VERIFIED): `ORA_INVENTORY_ATTRIBUTE_SETUP_HEADERS.csv` (one row per attribute: `ApplicabilityCode,ColumnName,EnabledFlag,...,ItemType,Status,...,AttributeName,ValueSet`), `ORA_INVENTORY_ATTRIBUTE_APPLICABILITIES.csv` (child: `ORA_INVENTORY_ATTRIBUTE_SETUP_HEADERS.ApplicabilityCode,OrganizationCode,...,OrganizationName,...`) and `ORA_INVENTORY_ATTRIBUTE_MAPPINGS.csv` (child; not used here). Pick `<ATTRIBUTE>` from a header row with `ORA_SPECIFIC_ORGANIZATION`. Then `python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <ORG>` must end with `matching rows for '<ORG>': 0`.
Important (VERIFIED): the child row names its header only by `ApplicabilityCode`, and Oracle treats `ApplicabilityCode` as the header key inside one file: when two headers with `ORA_SPECIFIC_ORGANIZATION` were sent, Oracle kept the first, skipped the second (`Duplicate key data was found in file ORA_INVENTORY_ATTRIBUTE_SETUP_HEADERS.csv row 2. Row will be skipped.`, a warning) and attached the applicability to the first. So send ONLY the header of `<ATTRIBUTE>` (Step 2).

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new child row (replace every `<...>`):
```json
{"ORA_INVENTORY_ATTRIBUTE_APPLICABILITIES.csv": [{"ORA_INVENTORY_ATTRIBUTE_SETUP_HEADERS.ApplicabilityCode": "ORA_SPECIFIC_ORGANIZATION", "OrganizationCode": "<ORG>", "OrganizationName": "<ORG>"}]}
```
(`OrganizationName` is the organization's name; for an own test organization made with the subinventory skill it equals the code, VERIFIED. If yours differs, use its name from Prerequisite 1's REST read with `--fields OrganizationCode,OrganizationName`.)
```bash
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip" --keep-parent "ORA_INVENTORY_ATTRIBUTE_SETUP_HEADERS.csv:ColumnName=<ATTRIBUTE>"
```
Expected: `wrote .../load.zip | ORA_INVENTORY_ATTRIBUTE_APPLICABILITIES.csv: 1 row(s) | parents copied unchanged: ORA_INVENTORY_ATTRIBUTE_SETUP_HEADERS.csv:ColumnName=<ATTRIBUTE> | other CSVs header only` (VERIFIED in the fresh test: `Completed successfully`, no warning. The earlier own test, which sent both organization-specific headers, is the reason for this step; see Step 1.)

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_INVENTORY_ATTRIBUTE_CONFIGURATION \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last line is `IMPORT RESULT: OK (0 failed objects)`, just after a line with `Status: Completed successfully`. If FSCR stopped waiting or the connection dropped after a ProcessId was printed, do NOT import again: wait 2 minutes, then fetch the result by ProcessId:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_INVENTORY_ATTRIBUTE_CONFIGURATION --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
Step 4's compare is the final proof either way. A refusal (`Completed with errors`, `IMPORT RESULT: NOT OK`) creates nothing: read the Oracle error lines printed above it, fix one thing, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`) and import again (at most 3 tries).
Unusual counts (VERIFIED on the own test): the log may say `Total Objects Processed: 0` and `Status: Completed with warnings` even when the row was created (`Detail Object: InvAttributeSetups ... A total of 1 rows were processed. 0 rows of them failed`); `check_import_log.py` then still prints `IMPORT RESULT: OK (0 failed objects)`. Step 4 is the proof.

## Step 4: Read back
Export again (the Step 1 export with `export_after` in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_INVENTORY_ATTRIBUTE_CONFIGURATION --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `1`, then `RESULT: PASS (only prefix rows added, existing changed 0)`. `ORA_INVENTORY_ATTRIBUTE_APPLICABILITIES.csv` shows `<ORG>` among the added rows and `ORA_INVENTORY_ATTRIBUTE_SETUP_HEADERS.csv` `existing changed or missing 0` (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS.
Then read it by REST (the header with its applicability rows):
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryAttributeSetups "q=ApplicabilityCode='ORA_SPECIFIC_ORGANIZATION'" expand=attributeApplicabilities --fields AttributeCode,attributeApplicabilities
```
Each header prints as one long line; look in the line of `<ATTRIBUTE>` for `'OrganizationCode': '<ORG>'`. It must show `<ATTRIBUTE>` with `<ORG>` inside its `attributeApplicabilities` (VERIFIED with `expand=all`: `ITEM_EXPIRATION_DATE` listed `GAPFILL_AB_IN6_O1`).

## Rules and limits
- Only for your own test organization and an existing organization-specific header. Adding a real organization would change the attributes its users must enter; that is not covered by this skill.
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1` under `ITEM_EXPIRATION_DATE` (organization-specific, draft): ProcessId 100004743590500, `Completed with warnings` (the second header copy was skipped as a duplicate key), row created. Export compare: headers 5 -> 5 (changed 0), applicabilities 0 -> 1 (`GAPFILL_AB_IN6_O1`), PASS. REST `inventoryAttributeSetups` (expand): `ITEM_EXPIRATION_DATE` lists `GAPFILL_AB_IN6_O1`.
