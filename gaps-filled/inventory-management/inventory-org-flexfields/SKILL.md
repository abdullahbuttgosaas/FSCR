# Manage Inventory Organizations Descriptive Flexfields (ORA_RCS_MANAGE_INV_ORG_FLEXFIELDS): add a new disabled flexfield context by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 10 (sitting 6, AB), 2026-12-06. Version 1.0.6. Counts in the worked example grow as people add records.

## What it is and when to use
Descriptive flexfields (DFFs) add extra attributes to records. The inventory organization flexfield is `INV_ORG_PARAMETERS` (Organization parameters, Inventory application 401, VERIFIED by REST). This task's export scope is a different application (the SCM common application 10108; its export lists the unit of measure flexfields `INV_UNITS_OF_MEASURE` and `RCS_UNITS_OF_MEASURE`, VERIFIED), yet its import accepted a new context on `INV_ORG_PARAMETERS` with the parent row read by REST (VERIFIED). The new context then shows in the export of `INV_MANAGE_INVENTORY_DESCRIPTIVE_FLEXFIELDS`, not in this task's export (VERIFIED).
This skill adds ONE new DISABLED context with one segment to the flexfield `INV_ORG_PARAMETERS` (or another flexfield you are told to use, see Prerequisite 1). The flexfield is not redeployed and stays as it was; nobody sees a disabled context. It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: REST `descriptiveFlexfields` with its contexts and segments (the real proof), plus the export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<DFF>` | the flexfield code, `INV_ORG_PARAMETERS` (VERIFIED) unless you are told another |
| `<CTX>`, `<SEG>` | your new context and segment codes (`<PREFIX>` + a short suffix, at most 30 characters) |
| `<COL>` | a free column, `ATTRIBUTE3` on `INV_ORG_PARAMETERS` (VERIFIED; see Prerequisite 1) |
| `<VS>` | YOUR OWN character value set (Prerequisite 2) |

Use absolute paths for the scripts; the short names `unz`, `pay` and `dff_before.json` are files inside `<RUN>`, so run those commands after `cd "<RUN>"` as shown. On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` first, write paths as `E:/...` and `python` for `python3`.
Set this shell variable first, in the same shell where you run the commands below (they use `$API`): `API=/fscmRestApi/resources/11.13.18.05`. If your tool starts a new shell for every command, put this line (and the Windows `export` line) at the start of every block that uses `$API`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser with their own Oracle account; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. Every command below that calls the environment carries `--token-cache auto --no-open-browser` (`rest_read.py` adds them itself; the `rest_call.py` lines below pass them); `inspect_export.py`, `check_import_log.py`, `compare_fsm_exports.py` and the unzip line work offline. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED" if you may not).
Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user. Never paste file names, folder listings or raw log or compare text into a report (to check for one ZIP without showing its name, `ls "<RUN>/export_before/"*.zip | wc -l` must print `1`); quote only codes, counts and ProcessIds.

## Prerequisites
1. Read the flexfield (its parent row goes in the package), its contexts and its global segments:
```bash
mkdir -p "<RUN>" && cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "$API/descriptiveFlexfields" --query "q=DescriptiveFlexfieldCode='<DFF>'" \
  --query onlyData=true --output "<RUN>/dff_before.json" --token-cache auto --no-open-browser
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "$API/descriptiveFlexfields" --query "q=DescriptiveFlexfieldCode='<DFF>'" \
  --query "expand=contexts,globalSegments" --query onlyData=true --output "<RUN>/dff_detail_before.json" --token-cache auto --no-open-browser
python3 -c "import json,sys; d=json.load(open(sys.argv[1])); i=d['items'][0]; print(d['count'], i['DeploymentStatus']); print('contexts', [c['ContextCode'] for c in i.get('contexts',[])]); print('global columns', [g.get('ColumnName') for g in i.get('globalSegments',[])])" "<RUN>/dff_detail_before.json"
```
Expected: `1 DEPLOYED` (VERIFIED), the contexts list (other contexts, also other testers' `<PREFIX>` contexts, are normal; your `<CTX>` must not be in it) and the global columns (`<COL>` must not be in it: pick the lowest free `ATTRIBUTEn` if it is). On `INV_ORG_PARAMETERS` the global segments use `ATTRIBUTE1` and `ATTRIBUTE2` on the tested environment, so `ATTRIBUTE3` was used (VERIFIED). Other contexts may use the same column (each context has its own segments). Write the deployment status down; Step 4 proves it did not change.
2. Your own character value set for the segment. Check it:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" valueSets "q=ValueSetCode='<VS>'" --fields ValueSetCode,ValueDataType
```
Want `count 1` and `ValueDataType` VARCHAR2. If you have none, create one with the gap skill `inventory-value-sets` (same folder as this skill, `../inventory-value-sets/SKILL.md`) under a new `<PREFIX>` code; if your prefix starts with `GAPFILL_`, use `build_fsm_package_ab.py` in place of `build_fsm_package.py` in its Step 2 (same arguments; the original accepts only `FSCRT_`, VERIFIED). A seeded value set, or another person's, may change later: do not use it.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_MANAGE_INV_ORG_FLEXFIELDS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
```
Go on only if it prints `1`. If it prints `0`, `<RUN>/export_before.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the FIRST line, because error and normal output are written in a different order (an HTTP 500, a time-out or a network error is usually temporary); then delete the folders `<RUN>/export_before` and `<RUN>/unz` if they exist and run the same export command again, with the same folder name, so every later command stays exactly as written. Then unzip and inspect:
```bash
cd "<RUN>" && mkdir -p unz && python3 -c "import zipfile,glob,sys; zipfile.ZipFile(glob.glob(sys.argv[1]+'/*.zip')[0]).extractall(sys.argv[2])" "<RUN>/export_before" "<RUN>/unz"
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <CTX>
```
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` and the flexfield CSVs. `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` lists only flexfields of the SCM common application that already have a user context (for example `INV_UNITS_OF_MEASURE`, `RCS_UNITS_OF_MEASURE`, later also `INV_UOM_CLASSES`; the count grows as people add contexts). It never lists `INV_ORG_PARAMETERS` (another application); so the builder takes the parent row from `dff_before.json`.
The script prints every file with its row count and columns even when nothing matches; a match adds a `row:` line, and the last line counts the matches: `matching rows for '<CTX>': 0` means your `<CTX>` is free (VERIFIED). If it is not 0, the code is taken: pick another. The match is by substring, so a longer code that contains yours (for example `..._C4R2` for `..._C4R`) also counts; only a `row:` line with exactly your code means it is taken. `<SEG>` only has to be new inside your new context, so no check is needed; give it the same ending as your `<CTX>` (for example `..._C1R4` and `..._S1R4`) so testers' codes stay apart. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the package
```bash
cd "<RUN>"
python3 -I "<GF_SCRIPTS>/dff_context_package.py" --export-dir unz --dff <DFF> --parent-json dff_before.json \
  --prefix <PREFIX> --context <CTX> --segment <SEG> --column <COL> --value-set <VS> --enabled N --out-dir pay --zip-name dff.zip
```
Expected output lines (VERIFIED): `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv: 1 rows`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv: 1 rows`, `wrote pay/dff.zip` (on Windows `pay\dff.zip`). When the export does not list `<DFF>`, one more line comes first: `parent row of <DFF> taken from dff_before.json (REST read)`; when the export lists it, the parent row is copied from the export and that line is not printed (both VERIFIED). The parent row goes in unchanged (a context is processed only when its flexfield row is in the same ZIP); the builder takes it from the export when the export lists `<DFF>`, otherwise from `dff_before.json`. It refuses codes without `<PREFIX>`, an existing context and a column used by a global segment.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_RCS_MANAGE_INV_ORG_FLEXFIELDS \
  --zip-file "<RUN>/pay/dff.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; it is the only key to the full process log; if the grep prints nothing, it is the 15-digit number in the file names under `<RUN>/import`). Success (VERIFIED): `Status: Completed successfully` and the last line `IMPORT RESULT: OK (0 failed objects)`.
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4 (the context may already exist). A refusal shows `Completed with errors` with an `FND-` or `JBO-` message (for example FND-2637 for an unregistered column); nothing is created. Fix one thing and try again with the same codes (at most 3 tries).

## Step 4: Read back
1. REST (the real read-back):
```bash
cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "$API/descriptiveFlexfields" --query "q=DescriptiveFlexfieldCode='<DFF>'" \
  --query "expand=contexts.segments" --query onlyData=true --output "<RUN>/dff_segments_after.json" --token-cache auto --no-open-browser
python3 -c "import json,sys; i=json.load(open(sys.argv[1]))['items'][0]; print(i['DeploymentStatus'], [(c['ContextCode'], c['EnabledFlag'], [(s['SegmentCode'], s['ColumnName'], s['ValueSetCode']) for s in c.get('segments',[])]) for c in i.get('contexts',[]) if c['ContextCode']==sys.argv[2]])" "<RUN>/dff_segments_after.json" <CTX>
```
prints `DEPLOYED [('<CTX>', 'N', [('<SEG>', '<COL>', '<VS>')])]` (VERIFIED): the deployment status is the same as before and your context is there, disabled, with its segment.
2. Export again and compare. Run this block as it is (it is the Step 1 export with `export_after` already written in both places, the folder and the `.out` file):
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_RCS_MANAGE_INV_ORG_FLEXFIELDS --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
```
Want `1`. If `0`, `<RUN>/export_after.out` says why: look for a line with `Error` or `error:` in it (`grep -i error <file>`); it can be the FIRST line, because error and normal output are written in a different order (`error:` with unrecognized arguments means a mistyped command; an HTTP or network error is usually temporary); delete `<RUN>/export_after` and run the block again. Then:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
`RESULT: PASS (only prefix rows added, existing changed 0)` (VERIFIED). This export does not show your context (it is on a flexfield outside the export scope), so the compare only proves that nothing listed changed; another person's new `<PREFIX>` context on a common flexfield may show up as added, still a PASS. The REST read in Step 4.1 is the proof. The list after `rows added N` holds every `<PREFIX>` code found in the added rows (context, segment and value set codes), so it can be longer than N.

## Rules and limits
- The package carries the flexfield's EXISTING parent row, unchanged: it is the only existing row you send, because the import processes a child row only with its parent in the same ZIP. Never change a value in it.
- Load a NEW context, DISABLED (`--enabled N`); never change or enable an existing context or segment, and never deploy the flexfield (a disabled context needs no deployment; the status stays as it was, VERIFIED).
- Use your own value set.
- New records only. Never edit or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The builder writes only the parent row and your new rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the message from `check_import_log.py`, fix one thing, and confirm with a REST read before the next try (at most 3 tries).

## Worked example (VERIFIED, 2026-12-06; do not reuse the codes)
Own test: context `GAPFILL_AB_IN6_CTX2` with segment `GAPFILL_AB_IN6_SEG2` on `INV_ORG_PARAMETERS`, column `ATTRIBUTE3`, value set `GAPFILL_AB_IN6_VS1`: ProcessId 100004744550316, first try OK. REST: `DEPLOYED [('GAPFILL_AB_IN6_CTX2', 'N', [('GAPFILL_AB_IN6_SEG2', 'ATTRIBUTE3', 'GAPFILL_AB_IN6_VS1')])]`; deployment status DEPLOYED before and after; this task's export compare PASS (no existing row changed).
