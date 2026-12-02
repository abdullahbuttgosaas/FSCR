# Manage Maintenance Descriptive Flexfields (ORA_MNT_MANAGE_MAINTENANCE_DESCRIPTIVE_FLEXFIELDS): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance module, 2026-12-02. Version 1.0.2. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
Descriptive flexfields (DFFs) add extra attributes to maintenance records. The task's export scope is the Maintenance application (module key `MNT`, VERIFIED from the export metadata), but on the tested environment no MNT flexfield is visible (REST `descriptiveFlexfields` lists none; the export is empty), while the asset-tracking flexfields that Maintenance pages use are (`CSE_ASSETS`, `CSE_FAILURE_EVENTS`, `CSE_FAILURE_INSTANCES`, `CSE_FAILURE_ROOT_CAUSES`, `CSE_ASSET_QUALIFICATIONS`). This task's import accepted a new context on `CSE_FAILURE_EVENTS` (VERIFIED). This skill adds ONE new DISABLED context with one segment; the flexfield stays deployed as it was and nobody sees the disabled context.

Use this skill to create a NEW disabled flexfield context through the setup task's FSM CSV import (task-level export, then a task-level
import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare (empty: the export does not list the asset-tracking flexfields) and REST `descriptiveFlexfields` with its contexts. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/maintenance/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | in this skill: your context code `<CTX>` (used by the `--grep` check in Step 1) |
| `<DFF>` | the flexfield code, `CSE_FAILURE_EVENTS` (VERIFIED) unless the person names another (Prerequisite 1) |
| `<CTX>`, `<SEG>` | your new context and segment codes (`<PREFIX>` + suffix, at most 30 characters) |
| `<COL>` | a free column, `ATTRIBUTE_CHAR1` (VERIFIED; see Prerequisite 1) |
| `<VS>` | YOUR OWN character value set (Prerequisite 2) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (the person signs in in the browser with their own Oracle account; never type or print user
names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. The FSCR export and import commands below already carry
`--token-cache auto --no-open-browser`; `rest_read.py` adds them itself, and the other helpers work offline. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report
"SIGN-IN NEEDED" if you may not).

Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user.
Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
1. Read the flexfield (parent row for the package), its contexts and its global segments:
```bash
cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/descriptiveFlexfields" \
  --query "q=DescriptiveFlexfieldCode='<DFF>'" --query onlyData=true --output "<RUN>/dff_before.json" \
  --token-cache auto --no-open-browser
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/descriptiveFlexfields" \
  --query "q=DescriptiveFlexfieldCode='<DFF>'" --query "expand=contexts,globalSegments" --query onlyData=true \
  --output "<RUN>/dff_detail_before.json" --token-cache auto --no-open-browser
python3 -c "import json,sys; d=json.load(open(sys.argv[1])); i=d['items'][0]; print(d['count'], i['DeploymentStatus']); print('contexts', [c['ContextCode'] for c in i.get('contexts',[])]); print('global columns', [g.get('ColumnName') for g in i.get('globalSegments',[])])" "<RUN>/dff_detail_before.json"
```
Expected (VERIFIED): `1 DEPLOYED`, the contexts list (your `<CTX>` must not be in it) and the global columns
(`<COL>` must not be in it). Other contexts may use the same column (each context has its own segments); that is
allowed. Write the deployment status down; Step 4 proves it did not change.
Column names: asset-tracking flexfields use `ATTRIBUTE_CHAR1`..., not `ATTRIBUTE1`... (VERIFIED: `ATTRIBUTE15` was
refused with FND-2637 "The column ATTRIBUTE15 is not a registered column"; `ATTRIBUTE_CHAR1` loaded).
2. Your own character value set for the segment: run the gap skill `manage-maintenance-value-sets` (same folder) with
   a NEW `<PREFIX>` code of your own, or use one you created and noted yourself. Check it:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" valueSets "q=ValueSetCode='<VS>'" --fields ValueSetCode,ValueDataType
```
`count 1`, `ValueDataType` VARCHAR2.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_MNT_MANAGE_MAINTENANCE_DESCRIPTIVE_FLEXFIELDS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new
folder; an HTTP 500 or a network error such as a failed name lookup is usually temporary; the same applies to the
after-export in Step 4). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` and 13 flexfield CSVs (`FND_APP_DESCRIPTIVE_FLEXFIELD.csv`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv`, `..._SEGMENT.csv`, ...), all with 0 rows on the tested environment, before and after a load (VERIFIED).
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for
rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines
with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another
`<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` (Steps 2 and 4, `rest_read.py`) take absolute paths and run from any folder;
only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the package
```bash
cd "<RUN>"
mkdir -p unz && python3 -c "import zipfile,glob,sys; zipfile.ZipFile(glob.glob(sys.argv[1]+'/*.zip')[0]).extractall(sys.argv[2])" "<RUN>/export_before" "<RUN>/unz"
python3 -I "<GF_SCRIPTS>/dff_context_package.py" --export-dir unz --dff <DFF> --parent-json dff_before.json \
  --prefix <PREFIX> --context <CTX> --segment <SEG> --column <COL> --value-set <VS> --enabled N \
  --out-dir pay --zip-name dff.zip
```
Expected (VERIFIED): `parent row of <DFF> taken from dff_before.json (REST read)`, `FND_APP_DESCRIPTIVE_FLEXFIELD.csv:
1 rows (parent, unchanged)`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv: 1 rows`,
`ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv: 1 rows`, `wrote pay/dff.zip`. The parent row goes in unchanged (a
context is processed only when its flexfield row is in the same ZIP). The builder refuses codes without `<PREFIX>`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_MNT_MANAGE_MAINTENANCE_DESCRIPTIVE_FLEXFIELDS --zip-file "<RUN>/pay/dff.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; it is the only key to the full process log; if the grep
prints nothing, the ProcessId is the 15-digit number in the file names under `<RUN>/import`).
Success (VERIFIED): `Status: Completed successfully` and the last line `IMPORT RESULT: OK (0 failed objects)`.
`StatusCode: (unknown)` in FSCR's own output is normal. If the connection drops after the import started, do NOT
import again: wait 2 minutes and go to Step 4 (the record may already exist).

If the connection dropped and no `*process_log.txt` was written, do NOT import again. Get the result later by
ProcessId (`--output` must be a FILE path, not a folder; VERIFIED):
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py \
  --task-code ORA_MNT_MANAGE_MAINTENANCE_DESCRIPTIVE_FLEXFIELDS --process-id <ProcessId> --wait-seconds 300 \
  --output "<RUN>/import/recovered_process_log.txt" --token-cache auto --no-open-browser
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/recovered_process_log.txt"
```
A refusal shows `Completed with errors` with an `FND-` message (for example FND-2637 for an unregistered column);
nothing is created. Fix one thing and try again with the same codes (they were not created).

## Step 4: Read back
1. Export again into `<RUN>/export_after` (Step 1 command) and compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
`RESULT: PASS` (VERIFIED; all files stay at 0 rows, so this only proves nothing listed changed).
2. REST (the real read-back): run the second command and the `python3 -c` line of Prerequisite 1 again, changing
both its `--output` path and the `python3 -c` input path to `<RUN>/dff_detail_after.json`. Expected (VERIFIED): the same deployment status as before (`DEPLOYED`) and the contexts
list now also holds `<CTX>`. Then read the context with its segment:
```bash
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/descriptiveFlexfields" \
  --query "q=DescriptiveFlexfieldCode='<DFF>'" --query "expand=contexts.segments" --query onlyData=true \
  --output "<RUN>/dff_segments_after.json" --token-cache auto --no-open-browser
python3 -c "import json,sys; i=json.load(open(sys.argv[1]))['items'][0]; print([(c['ContextCode'], c['EnabledFlag'], [(s['SegmentCode'], s['ColumnName'], s['ValueSetCode']) for s in c.get('segments',[])]) for c in i.get('contexts',[]) if c['ContextCode']==sys.argv[2]])" "<RUN>/dff_segments_after.json" <CTX>
```
prints `[('<CTX>', 'N', [('<SEG>', '<COL>', '<VS>')])]` (VERIFIED; `expand=contexts.contextSegments` gives HTTP 400).

## Rules and limits
- The package carries the flexfield's EXISTING parent row, unchanged (as read by REST in Prerequisite 1): it is the
  only existing row you send, because the import processes a child row only with its parent in the same ZIP. Never
  change a value in it. Apart from it, the rule below holds.
- Load a NEW context, DISABLED (`--enabled N`); never change or enable an existing context or segment, and never
  deploy the flexfield (no deployment is needed for a disabled context; the status stays as it was, VERIFIED).
- Use your own value set; a seeded or another person's value set may change later.
- Whether this task's import also accepts other modules' flexfields is not tested (GUESS: the import is not limited
  by the export scope).
- New records only. Never edit or delete an existing record, and send no existing row except the unchanged parent
  flexfield row described above; never import the full export (an FSM import merges by key and would re-send every
  existing row). The build script in Step 2 writes only that parent row and your new rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` or `FND-` message from `check_import_log.py`, fix one thing, and confirm with
  a new export before the next try (at most 3 tries).

## Worked example (VERIFIED)
Own test context `GAPFILL_AB_M1_CTX1` with segment `GAPFILL_AB_M1_SEG1` on `CSE_FAILURE_EVENTS`, value set
`GAPFILL_AB_M1_VS1`: try 1 (`ATTRIBUTE15`, ProcessId 100004744495438) refused FND-2637, nothing created; try 2
(`ATTRIBUTE_CHAR1`, ProcessId 100004744495455) OK. Export 0 rows before and after, compare PASS; REST context listed,
`EnabledFlag` N, deployment status DEPLOYED before and after.
