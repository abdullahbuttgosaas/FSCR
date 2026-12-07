---
skill_id: "gosaas.gap-fills.receivables.manage-collections-note-types"
name: "Manage Collections Note Type (GoSaaS gap fill)"
description: "Add ONE new code to the seeded standard lookup type ZMM_NOTE_TYPE through FSCR's setup-task CSV export and import, then prove it by REST and a second export. New codes only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 07, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
task_code: "IEX_MANAGE_COLLECTIONS_NOTE_TYPE"
task_name: "Manage Collections Note Type"
offering: "Financials (Receivables)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports and REST GETs; one CSV import that adds one new code to the lookup type ZMM_NOTE_TYPE. Plan as if it stays (this skill never deletes)."
---

# Manage Collections Note Type (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-07; the recipe was first tested in Revenue Management on 2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
The task maintains the note types a person can pick when adding a note in Collections (Advanced Collections). The type `ZMM_NOTE_TYPE` is the common note type list shared by many applications (73 codes in our test), so a new code can show in other applications' note type lists too. The values are the codes of the seeded **standard** lookup type `ZMM_NOTE_TYPE` (VERIFIED: the task's export scope is this one type). The same type is the scope of Manage Receivables Note Type, Manage Revenue Management Note Types and Manage Project Note Type (VERIFIED for the Receivables and Collections tasks on 2026-12-07): a code added by any of them shows in all of them. Run these tasks one after the other, never at the same time: each read of the code list must be fresh.
Use this skill to add a **new** code. Do not use it to change, disable or delete an existing code: a row with an existing code would update it.

## Placeholders
```text
FSCR    = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties). Read only.
GAPS    = the gaps-filled folder that holds revenue-management\scripts\ (the helpers and rest_call.py)
RUN     = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project". Create it first: mkdir -p "<RUN>"
PREFIX  = your test prefix, e.g. GAPFILL_<INITIALS>_
CODE    = the new code: PREFIX + short name, upper case letters, digits, _ (e.g. GAPFILL_AB_X1). GUESS max 30 characters
MEANING = the display text; must not be the meaning of another code of the type. Default: CODE with _ replaced by spaces (in Bash: MEANING="${CODE//_/ }" after CODE=...). GUESS max 80
DESC    = a short description. Default: "GoSaaS gap fill test code". GUESS max 240
```
Pick a CODE that does not exist yet. Do not reuse the names of the worked example.
In the commands below, replace every `<...>` with its value before you run the block (or set shell variables such as `CODE=...` at the top of the same block and use `"$CODE"`).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls: set them again in each call.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"` (prints only the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- To look at any `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- FSCR's export and import file names start with the environment name; never copy them into reports.
- If an export makes no ZIP (`NO ZIP`, often after `Error: Failed calling ...`), run it again into a NEW folder (read-only; up to 3 times) and use that folder name in every later command (Steps 2 and 4) in place of `export_before`. VERIFIED (it happened in our tests).
- **Network drop during the import:** if `import.out` shows `Error: Failed calling ...` and **no** ProcessId line, nothing may have reached Oracle, or it may still run. Do **not** import again at once. Wait 10 minutes, then read the codes by REST (Step 4 command) and run a new export: if CODE is not there, nothing was created; try once more with a NEW code (VERIFIED: this happened in our test; nothing was created and a new code then imported fine). If the ProcessId line **was** printed, the import runs on in Oracle: never import again; fetch its log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code IEX_MANAGE_COLLECTIONS_NOTE_TYPE --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.
- Do not wrap FSCR scripts in a shell `timeout`; their own `--wait-seconds` is enough.

## Sign-in
- Run FSCR scripts with their full path and `python -B`. Run `rest_call.py` with `python -B` too (never `-I`: FSCR's sign-in needs packages from the user site on Windows).
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
None: the type `ZMM_NOTE_TYPE` is seeded. Step 2 checks that it allows new codes (CustomizationLevel `E` or `U`; VERIFIED: `E`) and that CODE and MEANING are free.

## Step 1. Read-only export (shows the scope)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code IEX_MANAGE_COLLECTIONS_NOTE_TYPE --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I "<GAPS>/revenue-management/scripts/scope_lookup_types.py" "<RUN>/export_before/unz"
```
Count the rows of each file (header not counted):
```bash
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 3 files (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `FND_APP_STANDARD_LOOKUP.csv`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv`. The last command of the first block prints just the type name, `ZMM_NOTE_TYPE` (one bare line); if it prints another type, STOP (the task changed). The row counts depend on what was imported before; both cases are normal (VERIFIED):
- nobody has ever added a code to this type by import: both CSV files hold the header only (0 rows), even when the type has seeded codes;
- a code was added by import before (for example by an earlier run of this skill): `FND_APP_STANDARD_LOOKUP.csv` holds 1 row and `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv` holds **all** codes of the type, seeded ones too.
Never open the metadata XML in a report: it holds a user name.

## Step 2. Read the type and ALL its codes by REST (read only), then build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/revenue-management/scripts/rest_call.py"
P="/fscmRestApi/resources/11.13.18.05/standardLookups/ZMM_NOTE_TYPE"
python -B "$H" "<FSCR>" "$P" --query onlyData=true --no-open-browser --output "<RUN>/type_before.json" > "<RUN>/rest1.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/codes_before.json" > "<RUN>/rest2.out" 2>&1; echo "rc=$?"
S="<GAPS>/revenue-management/scripts"
TYPEROW=$(python -I "$S/lookup_type_row.py" "<RUN>/type_before.json" --codes-json "<RUN>/codes_before.json" --kind standard --new-code <CODE> --new-meaning "<MEANING>") && \
python -I "$S/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode \
  --row "$TYPEROW" \
  --row "ORA_FND_APP_STANDARD_LOOKUP_CODE.csv|FND_APP_STANDARD_LOOKUP.LookupType=ZMM_NOTE_TYPE|LookupCode=<CODE>|Meaning=<MEANING>|Description=<DESC>|EnabledFlag=Y"
```
- Both `rc=0` = the reads worked. Print the code count: `python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('codes', d['count'], 'hasMore', d['hasMore'])" "<RUN>/codes_before.json"`. Read the codes with `child/lookupCodes` and `limit=500`, never with `expand=lookupCodes` (that returns only the first 25 codes; VERIFIED in another module).
- `lookup_type_row.py` copies the type row **unchanged** from REST and STOPS if the type is not extensible, the code list is incomplete, CODE already exists or MEANING is already used. The type row must be in the ZIP: a code row is processed only with its parent row in the same package. VERIFIED
- Expect the builder to print `FND_APP_STANDARD_LOOKUP.csv: 1 row(s)`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv: 1 row(s)` and the ZIP path. VERIFIED. It copies the metadata XML unchanged and refuses a CODE without PREFIX or already in the export.
- Leave dates, `DisplaySequence`, `Tag` and audit columns empty. VERIFIED

## Step 3. Import
Approval: the person must approve the environment, the task and CODE before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code IEX_MANAGE_COLLECTIONS_NOTE_TYPE --task-name "Manage Collections Note Type" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/revenue-management/scripts/read_import_log.py" "<RUN>/import_result"
```
- Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
- Success (VERIFIED): `Business object: Application Standard Lookup. Status: Completed successfully`, `A total of 2 rows were processed. 0 rows of them failed` (type row + code row), `IMPORT: PASS`.
- If the `grep` prints nothing, see the network-drop rule above.

## Step 4. Read back (REST before vs after, then a second export)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/revenue-management/scripts/rest_call.py"; P="/fscmRestApi/resources/11.13.18.05/standardLookups/ZMM_NOTE_TYPE"
python -B "$H" "<FSCR>" "$P" --query onlyData=true --no-open-browser --output "<RUN>/type_after.json" > "<RUN>/rest3.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/codes_after.json" > "<RUN>/rest4.out" 2>&1; echo "rc=$?"
python -I "<GAPS>/revenue-management/scripts/lookup_readback.py" "<RUN>" <CODE>
```
`READBACK: PASS` = the type row did not change, no code was removed or changed, and CODE was added with EnabledFlag Y. VERIFIED. This is the main proof.

Then make a second export and compare it with the first:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code IEX_MANAGE_COLLECTIONS_NOTE_TYPE --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/revenue-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode --expect ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=<CODE>
```
If it prints `NO ZIP`, run the export again into a new folder (for example `export_after2`) and use that folder in the compare. A compare that says there is no export in a folder means "export again", not "the import failed".
`RESULT: PASS` = nothing removed or changed and CODE is among the added rows; the compare also prints the before/after row counts. If the before-export was empty (first import ever), the seeded codes also show as "added": after the first import the export lists every code of the type (VERIFIED). That is not a change; the REST read-back above proves no existing code changed.

## Rules and limits
1. New codes only; never import a full export and never send an existing code.
2. Keep all 3 files in the package; the metadata XML unchanged.
3. The type row goes in unchanged (from REST); never edit its meaning or description.
4. Test codes stay (no delete). Make a test code disabled (`EnabledFlag=N`) only if you must hide it: GUESS, not tested.
5. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-07). Do not reuse these names.
Counts on your environment will differ: the before-export holds 1 type row and N code rows (N = the REST code count) once any code was added by import, and the compare shows only your new code as added.
| Step | Result |
|---|---|
| Export before | type row 1, code rows 74 (scope `ZMM_NOTE_TYPE`) |
| REST before | type `ZMM_NOTE_TYPE`, level E, codes before 74, hasMore False |
| New code | `GAPFILL_AB_AR7_CNT1`, meaning = code with spaces, enabled Y |
| Import | ProcessId 100004743592195: 2 rows processed, 0 failed |
| REST after | codes after 75: added 1, removed 0, changed 0; type unchanged: READBACK PASS |
| Export after + compare | RESULT PASS (code rows 74 -> 75, only your code added) |

Network note (VERIFIED in this run): the import script lost the connection (`WinError 10060`) after printing the ProcessId; the import still finished. The log was fetched later with `get_setup_task_csv_import_result.py` (see the network-drop rule) and the first after-export made no ZIP, so it was run again into a new folder.
