# Manage Inventory Document Output Preferences (ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES): add a document output line for an own organization by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 14 (sitting 7, AB), 2026-12-07. Version 1.0.0. Counts in the examples grow as people add records.

## What it is and when to use
Document output preferences say how a document job (for example the movement request pick slip, job `InvMoPickSlipReport`) is delivered: per job (header) and, below it, per inventory organization (and optionally subinventory, user or role) a line with the printer, e-mail or fax details and print options. The header rows exist already (VERIFIED: 1 inventory header and 4 shipping headers in the test environment); a new organization has no line until one is loaded (VERIFIED).
This skill loads ONE new line for YOUR OWN test inventory organization under an existing header. The header travels in the package unchanged (a child row is processed only with its parent in the same ZIP) and the compare proves it stays unchanged. Only documents printed for your organization are affected, and nobody uses it. Never load a line for another organization, and never change a header (its dates and layout are used by everyone).
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: the export compare (only `<PREFIX>` rows added, the header and every existing row unchanged). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, e.g. `GAPFILL_AB_` (the builder accepts `FSCRT_` and `GAPFILL_` prefixes) |
| `<ORG>` | YOUR OWN test inventory organization code; it must contain `<PREFIX>` (Prerequisite 1) |
| `<JOB_NAME>` | the `JobName` of a header that has exactly ONE header row and no end date (Step 2 lists them) |
| `<PRINTER>` | a printer name already used in the `PrinterName` column of the export lines |
| `<SUBINV>` | a subinventory of `<ORG>` (Prerequisite 2), e.g. a short code like `GFAB1` |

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
2. **A subinventory `<SUBINV>` in `<ORG>`.**
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" subinventories "q=OrganizationCode='<ORG>'" --fields OrganizationCode,SecondaryInventoryName
```
Pick one `SecondaryInventoryName` (VERIFIED read). If there is none, make one with that skill.
3. **`<ORG>` has no line for `<JOB_NAME>` yet.** The helper in Step 2 checks it and stops if it has.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep PrinterName
```
The `ls ... | wc -l` count must be `1` (it counts without showing the file name, which starts with the environment name). If it is `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the first line (an HTTP 500 or a network error is usually temporary), and the `inspect_export.py` line stops with `FileNotFoundError` (expected: there is no ZIP): delete `<RUN>/export_before` and run the same export again with the same folder name.
Expected package (VERIFIED): `ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_HEADER.csv` (job rows: `JobLayout,JobName,JobPackageName,JobSetName,JobSetPackageName,StartDateActive,EndDateActive,...,ProductCode`; 1 in the test environment) and `ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_LINE.csv` (the six header key columns, then `PrinterName,SubinventoryCode,OrganizationCode,RoleDisplayName,...,PrintNumberOfCopies,PrintOrientation,PrintSide`). The `--grep PrinterName` only prints the files and columns (the word is a column name, so it usually matches no row); to see the printer names in use, run `python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 10` and read the `PrinterName` values of the line rows. Do not copy e-mail addresses or fax numbers from other lines.

## Step 2: Build the rows
List the jobs, then write the line with the helper:
```bash
python3 -I "<GF_SCRIPTS>/doc_pref_rows.py" "<RUN>/export_before/"*.zip
python3 -I "<GF_SCRIPTS>/doc_pref_rows.py" "<RUN>/export_before/"*.zip <JOB_NAME> <ORG> <PRINTER> "<RUN>/rows.json" --subinventory <SUBINV>
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip" --keep-parent "ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_HEADER.csv:JobName=<JOB_NAME>"
```
The first line prints each job with its number of header rows and end dates (e.g. `job WshPackingListBIPJob: headers 1, end dates ['none']`, VERIFIED); choose a job with `headers 1` and `none`. Expected then (VERIFIED): `wrote .../rows.json: 1 line for <ORG> under job <JOB_NAME>...` and `wrote .../load.zip | ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_LINE.csv: 1 row(s) | parents copied unchanged: ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_HEADER.csv:JobName=<JOB_NAME> | other CSVs header only`. The line prints one portrait, single-sided copy on `<PRINTER>`.

## Step 3: Import
The person must have approved creating this test record.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): the last line is `IMPORT RESULT: OK (0 failed objects)`, just after a line with `Status: Completed successfully`. If FSCR stopped waiting or the connection dropped after a ProcessId was printed, do NOT import again: wait 2 minutes, then fetch the result by ProcessId:
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES --process-id <ProcessId> \
  --wait-seconds 240 --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
Step 4's compare is the final proof either way. A refusal (`Completed with errors`, `IMPORT RESULT: NOT OK`) creates nothing: read the Oracle error lines printed above it, fix one thing, rename `<RUN>/import` to `import_try1` (and `import.out` to `import_try1.out`) and import again (at most 3 tries).
The log names two business objects, `Shipping Document Output Preference Header` and `... Line` (`Total Objects Succeeded: 2`, VERIFIED; the line object says `This object was already processed`: normal). The header is sent unchanged; Step 4 proves it.

## Step 4: Read back
Export again (the Step 1 export with `export_after` in both places, the folder and the `.out` file) and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `1`, then `RESULT: PASS (only prefix rows added, existing changed 0)`. `ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_HEADER.csv` shows `rows added 0 ... existing changed or missing 0` and `ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_LINE.csv` shows `<ORG>` among the added rows (VERIFIED). Another tester's new `<PREFIX>` row may show up too; that is still a PASS.

## Rules and limits
- Only for your own test organization. A line for a real organization would send its documents to another printer; changing a header changes the job for everyone. Neither is covered by this skill.
- Send the header only with `--keep-parent` (unchanged); never edit header values.
- New records only; never edit or delete an existing record. Load each row once: a second load of the same key would update your row, not add one.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own organization `GAPFILL_AB_IN6_O1`, subinventory of that organization, under the movement request pick slip job: ProcessId 100004744562473 (FSCR stopped waiting with a network time-out; result fetched by ProcessId: OK, 2 objects; not imported twice). Export compare: header 1 -> 1 (changed 0), lines 3 -> 4, added line of `GAPFILL_AB_IN6_O1`, PASS.
