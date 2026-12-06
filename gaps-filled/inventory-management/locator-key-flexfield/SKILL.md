# Manage Inventory Locator Key Flexfield (INV_MANAGE_INVENTORY_LOCATOR_KEY_FLEXFIELD): add a new disabled key flexfield structure by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management batch 15 (sitting 8, AB), 2026-12-07. Version 1.0.1. Counts in the worked example grow as people add records.

## What it is and when to use
The inventory locator key flexfield (code `MTLL`, application id 401, VERIFIED) defines the segments of stock locator names (for example row, rack, bin). A key flexfield holds structures (segment layouts) and structure instances; existing structures and instances are used by everyone, so this skill never touches them.
This skill adds ONE new DISABLED structure with ONE disabled segment, named with your prefix. Nobody uses a disabled structure with no instance, and the flexfield is NOT redeployed (its deployment status stays as it was, VERIFIED). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`), VERIFIED.
Read-back: REST `keyFlexfields` with `expand=structures` (structure and deployment status) plus the export compare (the segment row), VERIFIED.
Same steps, other flexfield: `../account-alias-key-flexfield/SKILL.md` (code `MDSP`).

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/inventory-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<KFF>` | `MTLL` (VERIFIED) |
| `<TASK>` | `INV_MANAGE_INVENTORY_LOCATOR_KEY_FLEXFIELD` |
| `<STR>` | your new structure code: `<PREFIX>` + a short suffix, at most 30 characters (for example `GAPFILL_AB_LKS1`) |
| `<SEG>` | your new segment code: `<PREFIX>` + a short suffix (for example `GAPFILL_AB_LKG1`) |
| `<SEGID>` | the segment identifier: **letters and digits only, starting with a letter, no underscore** (for example `GfabLkg1`). VERIFIED: an underscore is refused with FND-2567 |
| `<VS>` | YOUR OWN character value set (Prerequisite 2) |

On Windows (Git Bash) set `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` first, write paths as `E:/...` and use `python` for `python3`. Set `API=/fscmRestApi/resources/11.13.18.05` in the same shell before the REST lines (if your tool starts a new shell for every command, repeat these lines at the start of each block).

## Sign-in
FSCR's own sign-in (a person signs in in the browser with their own Oracle account; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
Skip it if you were told a sign-in is cached. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED").
Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user. Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
1. Read the flexfield and its structures; write down the deployment status and check that `<STR>` is free:
```bash
mkdir -p "<RUN>" && cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "$API/keyFlexfields" --query "q=KeyFlexfieldCode='<KFF>'" --query "expand=structures" \
  --query onlyData=true --output "<RUN>/kff_before.json" --token-cache auto --no-open-browser
python3 -c "import json,sys; i=json.load(open(sys.argv[1]))['items'][0]; print(i['DeploymentStatus'], len(i['structures']), [s['StructureCode'] for s in i['structures'] if s['StructureCode']==sys.argv[2]])" "<RUN>/kff_before.json" <STR>
```
Expected: `DEPLOYED <n> []` (VERIFIED; `<n>` is the number of structures, 14 on the tested environment before our load; the number grows as people add structures, VERIFIED). If the list at the end is not empty, `<STR>` is taken: pick another.
2. Your own character value set:
```bash
python3 -B "<GF_SCRIPTS>/rest_read.py" "<FSCR>" valueSets "q=ValueSetCode='<VS>'" --fields ValueSetCode,ValueDataType
```
Want `count 1` and `ValueDataType` VARCHAR2. If you have none, create one with `../inventory-value-sets/SKILL.md` under a new `<PREFIX>` code (with a `GAPFILL_` prefix use `build_fsm_package_ab.py` in place of `build_fsm_package.py` there). Never use a seeded value set or another person's.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code <TASK> --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
ls "<RUN>/export_before/"*.zip | wc -l
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <STR>
```
Each export or import usually takes 1 to 5 minutes; if your tool has a shorter time limit than `--wait-seconds`, lower that value to fit (500 worked, VERIFIED). Go on only if `wc -l` prints `1`. If it prints `0`, `grep -i error "<RUN>/export_before.out"` says why (a time-out or network error is usually temporary): delete `<RUN>/export_before` and run the same block again.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `FND_APP_KEY_FLEXFIELD.csv` (1 row: `<KFF>`, 401; existing structures are used by stock locators, never touch them), `KEY_FLEXFIELD_STRUCTURE.csv`, `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv`, `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_INSTANCE.csv`, `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_INSTANCE_SEGMENT.csv` and two empty label files. The last line `matching rows for '<STR>': 0` means your code is free.

## Step 2: Build the package
Write `<RUN>/rows.json` (replace every placeholder; keep `EnabledFlag` `N` in both rows):
```json
{"KEY_FLEXFIELD_STRUCTURE.csv": [{"FND_APP_KEY_FLEXFIELD.KeyFlexfieldCode": "<KFF>", "FND_APP_KEY_FLEXFIELD.ApplicationId": "401",
   "StructureCode": "<STR>", "Name": "<STR>", "Description": "<STR> gap fill test, not used", "Delimiter": ".", "EnabledFlag": "N"}],
 "ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv": [{"FND_APP_KEY_FLEXFIELD.KeyFlexfieldCode": "<KFF>", "FND_APP_KEY_FLEXFIELD.ApplicationId": "401",
   "KEY_FLEXFIELD_STRUCTURE.StructureCode": "<STR>", "SegmentCode": "<SEG>", "SegmentIdentifier": "<SEGID>", "ColumnName": "SEGMENT1",
   "Name": "<SEG>", "Description": "<SEG>", "Prompt": "<SEG>", "ShortPrompt": "GFAB", "SequenceNumber": "1", "EnabledFlag": "N",
   "DisplayWidth": "20", "DefaultValueSetCode": "<VS>"}]}
```
Then (the flexfield's existing parent row is copied unchanged, because a child row is processed only with its parent in the same ZIP):
```bash
cd "<RUN>"
python3 -I "<GF_SCRIPTS>/build_fsm_package_ab.py" --export "$(ls "<RUN>/export_before/"*.zip)" --rows "<RUN>/rows.json" --prefix <PREFIX> \
  --keep-parent "FND_APP_KEY_FLEXFIELD.csv:KeyFlexfieldCode=<KFF>" --out "<RUN>/load.zip"
```
Expected (VERIFIED): `wrote ... | KEY_FLEXFIELD_STRUCTURE.csv: 1 row(s), ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv: 1 row(s) | parents copied unchanged: FND_APP_KEY_FLEXFIELD.csv:KeyFlexfieldCode=<KFF> | other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code <TASK> \
  --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
python3 "<GF_SCRIPTS>/log_messages.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it). Success (VERIFIED): `A total of 3 rows were processed. 0 rows of them failed` (parent, structure, segment) and `IMPORT RESULT: OK (0 failed objects)`; `log_messages.py` prints `messages: 0`.
A refusal shows `A total of 0 rows were processed`, `Total Objects Failed: 1` and `IMPORT RESULT: NOT OK`; the reason is printed by `log_messages.py` (for example FND-2567 for a segment identifier with an underscore, VERIFIED). The whole package is rolled back; nothing is created. Fix one thing and try again with the same codes (at most 3 tries).
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4.

## Step 4: Read back
1. REST:
```bash
cd "<RUN>"
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "$API/keyFlexfields" --query "q=KeyFlexfieldCode='<KFF>'" --query "expand=structures" \
  --query onlyData=true --output "<RUN>/kff_after.json" --token-cache auto --no-open-browser
python3 -c "import json,sys; i=json.load(open(sys.argv[1]))['items'][0]; print(i['DeploymentStatus'], len(i['structures']), [(s['StructureCode'], s['EnabledFlag']) for s in i['structures'] if s['StructureCode']==sys.argv[2]])" "<RUN>/kff_after.json" <STR>
```
Want `DEPLOYED <n+1> [('<STR>', 'N')]` (VERIFIED): same deployment status as before, one structure more, yours disabled. (Other people may add structures meanwhile; your own entry is what counts.)
2. Export again and compare:
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code <TASK> --data \
  --wait-seconds 700 --poll-interval 15 --output-dir "<RUN>/export_after" --token-cache auto --no-open-browser > "<RUN>/export_after.out" 2>&1
ls "<RUN>/export_after/"*.zip | wc -l
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
Want `1`, then `RESULT: PASS (only prefix rows added, existing changed 0)` with your rows added to `KEY_FLEXFIELD_STRUCTURE.csv` and `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv` (VERIFIED). Other testers' new `<PREFIX>` rows may show up too; that is still a PASS. The list after `rows added N` holds every `<PREFIX>` code found in the added rows (structure, segment and value set codes), so it can be longer than N (VERIFIED).

## Rules and limits
- Only the flexfield's EXISTING parent row goes in the package, unchanged. Never send, change or enable an existing structure, segment or structure instance.
- Load a NEW structure and segment, both DISABLED; create no structure instance; never deploy the flexfield (no deployment is needed for a disabled structure; the status stays as it was, VERIFIED).
- Segment identifier: letters and digits only (VERIFIED, FND-2567). Codes: keep them at most 30 characters (GUESS from Oracle's flexfield code limit; 19 characters VERIFIED).
- Use your own value set. New records only; never import the full export.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED, 2026-12-07; do not reuse the codes)
Own test: structure `GAPFILL_AB_IN8_LKS1` with segment `GAPFILL_AB_IN8_LKG1` (identifier `GfabIn8Lkg1`, column SEGMENT1, value set `GAPFILL_AB_IN6_VS1`) on `MTLL`. Try 1 (identifier `GAPFILL_AB_IN8_LKG1`) refused with FND-2567, nothing created (ProcessId 100004744563040); try 2 OK, 3 rows processed (ProcessId 100004744557930). REST: `DEPLOYED 15 [('GAPFILL_AB_IN8_LKS1', 'N')]` (14 structures before); export compare PASS.
