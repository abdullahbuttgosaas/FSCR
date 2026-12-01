---
skill_id: "gosaas.gap-fills.project-financial-management.manage-cross-project-comparison-graph-types"
name: "Manage Cross Project Comparison Graph Types (GoSaaS gap fill)"
description: "Change the Description of ONE seeded code of the system lookup type PJS_CROSS_PROJECT_CONTENT by REST and put the old value back at once (test-and-restore), proven by REST reads and a task export. The type is system level: no new codes. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 06, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJS_MANAGE_CROSS_PROJECT_COMPARISON_GRAPH_TYPES"
task_name: "Manage Cross Project Comparison Graph Types"
offering: "Project Financial Management"
dataloader_import_mode: "REST (the FSM CSV route refuses this system type, see Rules)"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
side_effects:
  - "Two REST PATCH calls on ONE seeded lookup code: the first adds a marker to its Description, the second puts the old Description back (about one minute apart). Read-only REST GETs and CSV exports."
---

# Manage Cross Project Comparison Graph Types (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

## What it is and when to use
The task maintains the graph and table types that the project list can show when it compares projects (for example labor effort, cost variance, time card exceptions). They are the codes of the seeded **standard** lookup type `PJS_CROSS_PROJECT_CONTENT` (VERIFIED: the task's export scope is this one type; 10 seeded codes).
The type has CustomizationLevel **`S` (system)**: no code can be added (VERIFIED level; the "no add" rule is Oracle's level rule, GUESS that it also applies on the page). What a person can change is the text of an existing code (meaning, description).
So this skill is a **test-and-restore**: it changes the Description of ONE code, proves the change, and puts the old Description back at once, then proves that every code and the type row match the first read. Use it to prove the route works, or (without the restore) to change a description on purpose with the owner's approval.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder that holds common-features\scripts\rest_call.py and
         project-financial-management\manage-cross-project-comparison-graph-types\scripts\restore_check.py
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
CODE   = the seeded code to touch, e.g. TIMECARDS (VERIFIED). Any code works; pick one whose text nobody reads, and only one
MARKER = PREFIX + short name (e.g. GAPFILL_AB_X1): added to the end of the old Description for the test, then removed
```
In the commands below, replace every `<...>` with its value before you run the block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- Run `rest_call.py` with `python -B` (never `-I`: FSCR's sign-in needs packages from the user site on Windows). It runs FSCR's REST client unchanged and shows Oracle's real error text.
- To look at any `.out` file, hide addresses first: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- FSCR's export file names start with the environment name; never copy them into reports. Never open the metadata XML in a report: it holds a user name.
- If an export makes no ZIP (`NO ZIP`), run it again into a NEW folder (read-only; up to 3 times).
- Do not wrap FSCR scripts in a shell `timeout`.
- **Write both PATCH bodies before the first PATCH** (Step 2), so the restore follows the change within about a minute. If anything stops you between the two PATCH calls, run the restore PATCH (Step 3c) first, before anything else.

## Sign-in
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour: sign in again **before** Step 3 if your sign-in is older than about 45 minutes. VERIFIED
- Never print tokens, the server address or user names.

## Prerequisites
None: the type and its codes are seeded. The person must approve the test-and-restore of CODE on the environment (a brief that names the task, CODE and MARKER and says proceed is the approval).

## Step 1. Read-only export (shows the scope)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJS_MANAGE_CROSS_PROJECT_COMPARISON_GRAPH_TYPES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I "<GAPS>/project-financial-management/scripts/scope_lookup_types.py" "<RUN>/export_before/unz"
python -I -c "import sys,glob,csv; [print(f.split(chr(92))[-1].split('/')[-1], len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```
Expect 3 files (VERIFIED): `ASM_SETUP_CSV_METADATA.xml`, `FND_APP_STANDARD_LOOKUP.csv`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv`; the scope line prints `PJS_CROSS_PROJECT_CONTENT` (if it prints another type, STOP). Row counts: 0 and 0 if nobody changed a code before; after an earlier change (for example an earlier run of this skill) 1 type row and all 10 codes (VERIFIED both).

## Step 2. Read the type and ALL codes by REST, then write both PATCH bodies
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"; P="/fscmRestApi/resources/11.13.18.05/standardLookups/PJS_CROSS_PROJECT_CONTENT"
python -B "$H" "<FSCR>" "$P" --query onlyData=true --no-open-browser --output "<RUN>/type_before.json" > "<RUN>/rest1.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/codes_before.json" > "<RUN>/rest2.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; t=json.load(open(sys.argv[1])); d=json.load(open(sys.argv[2])); print('level', t['CustomizationLevel'], 'codes', d['count'], 'hasMore', d['hasMore']); [print(' ', c['LookupCode'], '|', c['Description']) for c in d['items']]" "<RUN>/type_before.json" "<RUN>/codes_before.json"
python -I "<GAPS>/project-financial-management/manage-cross-project-comparison-graph-types/scripts/restore_check.py" bodies "<RUN>" <CODE> <MARKER>
```
- Both `rc=0`; expect `level S codes 10 hasMore False` (VERIFIED). If any code's Description already contains a test marker (an earlier run that did not restore), STOP and tell the person: do not stack a second test on it.
- The helper prints the old Description and writes `patch_change.json` (old Description + space + MARKER) and `patch_restore.json` (old Description). Look at both files before Step 3. VERIFIED

## Step 3. Change, read back, restore (run 3a to 3d without a pause)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"; P="/fscmRestApi/resources/11.13.18.05/standardLookups/PJS_CROSS_PROJECT_CONTENT"
# 3a change
python -B "$H" "<FSCR>" "$P/child/lookupCodes/<CODE>" --method PATCH --body-file "<RUN>/patch_change.json" --no-open-browser --output "<RUN>/patch_change_resp.json" > "<RUN>/patch_change.out" 2>&1; echo "change rc=$?"
# 3b read back
python -B "$H" "<FSCR>" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/codes_changed.json" > "<RUN>/rest3.out" 2>&1; echo "rc=$?"
python -I -c "import json,sys; print('after change:', [c['Description'] for c in json.load(open(sys.argv[1]))['items'] if c['LookupCode']==sys.argv[2]])" "<RUN>/codes_changed.json" <CODE>
# 3c restore (always run it, also when 3a or 3b failed)
python -B "$H" "<FSCR>" "$P/child/lookupCodes/<CODE>" --method PATCH --body-file "<RUN>/patch_restore.json" --no-open-browser --output "<RUN>/patch_restore_resp.json" > "<RUN>/patch_restore.out" 2>&1; echo "restore rc=$?"
# 3d read again
python -B "$H" "<FSCR>" "$P" --query onlyData=true --no-open-browser --output "<RUN>/type_restored.json" > "<RUN>/rest4.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/codes_restored.json" > "<RUN>/rest5.out" 2>&1; echo "rc=$?"
python -I "<GAPS>/project-financial-management/manage-cross-project-comparison-graph-types/scripts/restore_check.py" check "<RUN>" <CODE>
```
- `change rc=0` and `patch_change.out` holds the line `HTTP 200` (the second-last line; the last one is `Wrote ... (N bytes)`; check with `tail -2`) (VERIFIED); `after change:` shows the old Description with MARKER.
- `restore rc=0`, then the check prints `changed by the test: ['<CODE>']`, `only the Description of <CODE> changed: True`, `restored == before (all codes, 7 fields): True`, `type row unchanged: True` and **`RESTORE: PASS`**. VERIFIED. This is the main proof.
- If `RESTORE: FAIL` because the Description is not back, run 3c again and re-check. If the change was refused (rc not 0), read `patch_change.out` (addresses hidden) and stop: nothing changed (the check will show `changed by the test: []`).

## Step 4. Second export (proof that the task sees the old value)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJS_MANAGE_CROSS_PROJECT_COMPARISON_GRAPH_TYPES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I -c "import sys,csv,json; e={r['LookupCode']:r['Description'] for r in csv.DictReader(open(sys.argv[1]+'/ORA_FND_APP_STANDARD_LOOKUP_CODE.csv',encoding='utf-8-sig'))}; b={c['LookupCode']:c['Description'] or '' for c in json.load(open(sys.argv[2]))['items']}; print('export codes', len(e), '| export descriptions == first REST read:', e==b)" "<RUN>/export_after/unz" "<RUN>/codes_before.json"
```
Expect `export codes 10 | export descriptions == first REST read: True` (VERIFIED). After the first REST change the export lists the type and all codes (it was empty before); that is not a change.

## Rules and limits
1. **The CSV route refuses this type** (VERIFIED, 2026-12-01, nothing changed either time): a package with the type row unchanged from REST gave `FND-7103 In lookup type PJS_CROSS_PROJECT_CONTENT, value AUTH for attribute REST Access Secured is invalid` (JBO-27024, 0 rows processed); the same package with `RestAccessSecured` empty gave `ORA-01407: cannot update ... to NULL`. A code row is processed only with its type row, so the CSV cannot change a code of this system type. The same type row (`AUTH`) imports fine on types of level E or U. Use REST.
2. Never add a code (level S) and never change `EnabledFlag`, `DisplaySequence`, dates or `Tag`: the project list uses these codes for its graphs (GUESS: a disabled code hides a graph for everybody).
3. One code per run; always restore in the same run. If you change a description on purpose (no restore), it needs the owner's approval.
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-01). Do not reuse the marker.
| Step | Result |
|---|---|
| Export before | header only (0 rows in both files) |
| REST before | `PJS_CROSS_PROJECT_CONTENT`, level S, 10 codes; TIMECARDS Description "Time card exceptions graph." |
| CSV tries (refused, nothing changed) | ProcessId 100004744486066: FND-7103 (AUTH invalid); ProcessId 100004743527509: ORA-01407 (empty) |
| Change by REST | PATCH TIMECARDS Description + ` GAPFILL_AB_PF6_GT1`: HTTP 200; GET shows the marker |
| Restore by REST | PATCH old Description, about 1 minute later: HTTP 200; check: only TIMECARDS changed in the test, restored == before for all 10 codes, type unchanged: RESTORE PASS |
| Export after | 10 codes, descriptions equal the first REST read |
