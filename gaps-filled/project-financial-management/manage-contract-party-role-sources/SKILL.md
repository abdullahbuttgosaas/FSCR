---
skill_id: "gosaas.gap-fills.project-financial-management.manage-contract-party-role-sources"
name: "Manage Contract Party Role and Contact Sources (GoSaaS gap fill)"
description: "Add ONE new party role source through FSCR's setup-task CSV export and import (rows written in full), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 10 (batch 20), 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
task_code: "OKC_MANAGE_CONTRACTS_PARTY_ROLE_AND_CONTACT_SOURCES"
task_name: "Manage Contract Party Role and Contact Sources"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new party role source. Plan as if it stays (this skill never deletes)."
---

# Manage Contract Party Role and Contact Sources (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-07) · **GUESS** = judgment, not tested.

## What it is and when to use
A party role source says where the parties of a contract role are picked from on buy-side and sell-side contracts (suppliers, customers, business units ...). This skill gives a **new** party role (your own test role) its sources, written in full, as the seeded `THIRD_PARTY` role has them (buy: suppliers `OKX_VENDOR`, sell: parties `OKX_PARTY`).
The export lists the source of every party role that has one (6 seeded roles in our test, VERIFIED).
Use this skill to add a **new** party role source. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = your own party role code (a code of the lookup type OKC_PARTY_ROLE, starting with PREFIX) that has no source yet
```
Pick a NAME that does not exist yet (Step 1 says whether it is free). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls. Use bash (in zsh an unquoted variable holding two words stays one argument).
- **Never read the import log or the export metadata XML with cat, sed or grep**, and never list `import_result` with `ls`: the log holds the environment name and the submitting user name, and FSCR's output file names start with the environment name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `import.out` (FSCR's console output) is not the import log: the one `grep -o` in Step 4 prints only the ProcessId and is allowed.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); Step 5 filters them out. Never paste them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- A call "hangs" when it has not returned after 10 minutes (output goes to a file; exports and imports wait up to 500 seconds by design).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code OKC_MANAGE_CONTRACTS_PARTY_ROLE_AND_CONTACT_SOURCES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **A party role code** NAME in the lookup type `OKC_PARTY_ROLE` (task Manage Contract Party Roles; VERIFIED: the own code `FSCRT_AA_GF_PR1` was added first with the gap skill `manage-contract-party-roles`, ProcessId 100004744568829). Use your own role, never a seeded one: a seeded role with a source would be updated.
2. No contact-source rows are needed (VERIFIED). Contact roles per party role were not tried (GUESS).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_PARTY_ROLE_AND_CONTACT_SOURCES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/OKC_PARTY_ROLE_SOURCE.csv" PartyRoleCode "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): `OKC_PARTY_ROLE_SOURCE.csv` (PartyRoleCode, BuySourceCode, SellSourceCode, BuySourceVo, SellSourceVo) and `ORA_OKC_PARTY_CONTACT_SOURCE.csv` (contact roles per party role). If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Read the role and the sources in use (read only)
NAME must be a code of the lookup type `OKC_PARTY_ROLE` (Manage Contract Party Roles) that has no source yet (Step 1 said `free`). Print the seeded sources:
```bash
export PYTHONUTF8=1
<PY> -I -c "import sys,csv; [print(r['PartyRoleCode'], '|', r['BuySourceCode'], '|', r['SellSourceCode']) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]" "<RUN>/export_before/unz/OKC_PARTY_ROLE_SOURCE.csv"
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/OKC_PARTY_ROLE/child/lookupCodes --query onlyData=true --query limit=500 --query fields=LookupCode,EnabledFlag --no-open-browser --output "<RUN>/roles.json"
<PY> -I -c "import json,sys; print('role code exists:', any(i['LookupCode']==sys.argv[2] for i in json.load(open(sys.argv[1]))['items']))" "<RUN>/roles.json" "<NAME>"
```
Use the source pair of a seeded role; this skill copies `THIRD_PARTY` (`OKX_VENDOR` / `OKX_PARTY` with the view objects `VendorVO` / `PartyVO`; VERIFIED). `role code exists: False` = make the role first (gap skill `manage-contract-party-roles`).

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \
  --prefix "<PREFIX>" --key OKC_PARTY_ROLE_SOURCE.csv=PartyRoleCode \
  --row "OKC_PARTY_ROLE_SOURCE.csv|PartyRoleCode=<NAME>|BuySourceCode=OKX_VENDOR|SellSourceCode=OKX_PARTY|BuySourceVo=oracle.apps.contracts.coreAuthoring.partyContactSources.model.view.VendorVO|SellSourceVo=oracle.apps.contracts.coreAuthoring.partyContactSources.model.view.PartyVO"
```
Expect `OKC_PARTY_ROLE_SOURCE.csv: 1 row(s)` and `ORA_OKC_PARTY_CONTACT_SOURCE.csv: 0 row(s)` and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged. These export files have no audit columns (VERIFIED). The builder writes the export's headers with only the given columns filled, keeps every other file with its header only, and refuses a key that does not start with PREFIX or that is already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_PARTY_ROLE_AND_CONTACT_SOURCES --task-name "Manage Contract Party Role and Contact Sources" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Contract Party Role Source. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Contract Party Role Contact Source. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message; a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code OKC_MANAGE_CONTRACTS_PARTY_ROLE_AND_CONTACT_SOURCES --data \
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key OKC_PARTY_ROLE_SOURCE.csv=PartyRoleCode | grep -v "^   added:"
<PY> -I "<GAPS>/project-financial-management/scripts/row_check.py" "<RUN>/export_after/unz/OKC_PARTY_ROLE_SOURCE.csv" PartyRoleCode "<NAME>" "BuySourceCode=OKX_VENDOR" "SellSourceCode=OKX_PARTY"
```
If an export prints `NO ZIP` (its rc is 1, often with `no result yet` in its .out file), export again into a NEW folder such as `<RUN>/export_after2` and use that folder in the unzip, compare and `row_check.py` lines (not a sign-in problem; VERIFIED).
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run prints the row count, `(ok)` on every column line it checks (a run without columns prints none) and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new party role source that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-07 (VERIFIED).

## Worked example (VERIFIED, 2026-12-07). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
| New record | `FSCRT_AA_GF_PR1`, buy OKX_VENDOR (VendorVO), sell OKX_PARTY (PartyVO), no contact rows |
| Import | ProcessId 100004743601696: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
