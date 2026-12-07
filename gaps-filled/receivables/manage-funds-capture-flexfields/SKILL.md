---
skill_id: "gosaas.gap-fills.receivables.manage-funds-capture-flexfields"
name: "Manage Funds Capture Flexfields: add a new disabled context with one segment by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new DISABLED context with ONE text segment to one Payments (IBY) descriptive flexfield, for a test IBY_PAYMENT_METHODS, through the task's FSM CSV import; the flexfield's own row is sent unchanged. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 09, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables / Payments)"
task_code: "IBY_MANAGE_FLEXFIELDS:_FUNDS_CAPTURE"
task_name: "Manage Funds Capture Flexfields"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas revenue-management/scripts (dff_context_package.py, compare_fsm_exports_cf.py, read_import_log.py, rest_call.py)"
side_effects:
  - "One CSV import that adds a context and a segment to a Payments flexfield. A test loads the context DISABLED (EnabledFlag N), so no page offers it. The flexfield's own row goes in unchanged. No deployment is run. There is no delete by CSV: plan as if the records stay."
---

# Manage Funds Capture Flexfields (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
The task covers the descriptive flexfields of Oracle Payments (application id 673) used on the funds capture side. VERIFIED 2026-12-07: its export lists two flexfields, `IBY_BEPINFO` (Payment Systems) and `IBY_PAYMENT_METHODS` (payment methods), with all their contexts. The same flexfields (and the same export scope) are used by the sister tasks Manage Disbursement Flexfields and Manage Payment System Connectivity Flexfields, so contexts made by those tasks show up here too.

The package (VERIFIED, 13 CSV files + `ASM_SETUP_CSV_METADATA.xml`) is the standard flexfield package: parent `FND_APP_DESCRIPTIVE_FLEXFIELD.csv`, contexts `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv`, segments `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv`, and 10 more. A child row is processed only when its parent row is in the same ZIP; the builder copies the parent row unchanged.

Use it to add a context with one field. **For a test** the context is disabled (`EnabledFlag N`): it exists, but no page offers it. Do not use it to change or delete an existing context or segment (a row with an existing code would update it).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder (holds receivables\ and revenue-management\scripts\)
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
DFF    = IBY_PAYMENT_METHODS (test default; VERIFIED) or IBY_BEPINFO (GUESS for the column below)
CTX    = new context code = PREFIX + short name (upper case letters, digits, _), not yet in the flexfield
SEG    = new segment code = PREFIX + short name, at most 30 characters
COL    = ATTRIBUTE1 (VERIFIED registered on IBY_PAYMENT_METHODS). A column is used only inside its own context, so ATTRIBUTE1 may be used again in a new context. Other ATTRIBUTEn columns are GUESS.
VS     = an existing character value set: Text 150 (VERIFIED)
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block. Run the steps in order, one block per call: each step needs the files of the step before. The task code contains a colon; for folder names write it with `_` instead.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts and `rest_call.py`: full path and `python -B` (never `-I`). Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never cat/grep the import log, the metadata XML or FSCR's `.out` files whole: they hold the environment name and a user name. FSCR's output file names start with the environment name: never copy them into notes.
- If an export makes no ZIP (`NO ZIP`, often a dropped connection, `WinError 10060`), run it again into a NEW folder (read only; up to 3 times) and use that folder name in every later command.
- Sign-in: if a call says HTTP 401/403 or hangs with no output, stop it and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page on port 8765), then carry on. Never print the token or the server address.

## Prerequisites
1. Read the flexfield's own row live (read only):
   ```bash
   export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
   cd "<RUN>"; python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='<DFF>'" --query onlyData=true --no-open-browser --output parent.json > parent.log 2>&1; echo "rc=$?"
   python -I -c "import json; print([(r['DescriptiveFlexfieldCode'],r['ApplicationId'],r['ProtectedFlag'],r['DeploymentStatus']) for r in json.load(open('parent.json',encoding='utf-8'))['items']])"
   ```
   Expect one row with application `673`, `ProtectedFlag N`. Note `DeploymentStatus` (VERIFIED `DEPLOYED`). If ProtectedFlag is Y, stop: the flexfield cannot take contexts.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "IBY_MANAGE_FLEXFIELDS:_FUNDS_CAPTURE" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/exp1"
python -I -c "import csv,sys; d=sys.argv[1]; print('parents', [r['DescriptiveFlexfieldCode'] for r in csv.DictReader(open(d+'/FND_APP_DESCRIPTIVE_FLEXFIELD.csv',encoding='utf-8-sig'))]); print('contexts', [(r['FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode'],r['ContextCode'],r['EnabledFlag']) for r in csv.DictReader(open(d+'/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv',encoding='utf-8-sig'))])" "<RUN>/exp1/unz"
```
VERIFIED: the export listed both IBY flexfields with 5 contexts from other people's tests (some enabled); later runs see more, because earlier test contexts stay. Leave them alone. CTX must not be among the listed contexts.
- **Case B** (normal here): DFF is among `parents`. The builder takes the parent row from the export.
- **Case A** (GUESS, only on an environment where nobody has added a context yet): DFF is not in `parents`; the builder then takes the parent row from `parent.json` (prerequisite 1).

## Step 2. Build (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<H>/dff_context_package.py" --export-dir exp1/unz --dff <DFF> --parent-json parent.json --prefix <PREFIX> --context <CTX> --segment <SEG> --column ATTRIBUTE1 --value-set "Text 150" --enabled N --out-dir pay --zip-name dff.zip
```
Success (VERIFIED): `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv: 1 rows`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv: 1 rows`, `wrote pay\dff.zip`.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task, DFF, CTX and SEG before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "IBY_MANAGE_FLEXFIELDS:_FUNDS_CAPTURE" --task-name "Manage Funds Capture Flexfields" --zip-file "<RUN>/pay/dff.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Application Descriptive Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.
- **`IMPORT: FAIL (found 0 process logs ...)` after a ProcessId was printed** = the connection dropped while waiting. The import still runs: **never import again**. Wait 2 minutes, then fetch the log:
  `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code "IBY_MANAGE_FLEXFIELDS:_FUNDS_CAPTURE" --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt" > "<RUN>/recover.out" 2>&1` and read it with the `read_import_log.py` line.
- No ProcessId line at all: do not import again; wait 10 minutes and do Step 4.
- A column that is not registered on the flexfield is refused with `FND-2637` and nothing is created (seen on a Receivables flexfield; GUESS here). Read only the message codes with:
  `python -I -c "import sys,glob,re; t=open(glob.glob(sys.argv[1]+'/*process_log*')[0],encoding='utf-8').read(); print(sorted(set(m[:150] for m in re.findall(r'FND-[0-9]+[^.]*',t))))" "<RUN>/import_result"`
  Then build again with ATTRIBUTE1 and NEW codes.

## Step 4. Read back
Export again (Step 1's first two lines with `exp1` replaced by `exp2` everywhere). Then (Case B):
```bash
export PYTHONUTF8=1
cd "<RUN>"; python -I "<H>/compare_fsm_exports_cf.py" exp1/unz exp2/unz --key "FND_APP_DESCRIPTIVE_FLEXFIELD.csv=DescriptiveFlexfieldCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode,ContextCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode,SegmentCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT_SEGMENT.csv=FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode,ContextCode,SegmentCode" --expect "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=<DFF>,<CTX>" --expect "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=<DFF>,<SEG>" | grep -E "PROBLEM|RESULT" | cut -c1-220
```
Pass = `RESULT: PASS` (VERIFIED): only your context and segment were added; nothing else was removed or changed. The `--expect` values are exactly `<DFF>,<CTX>` and `<DFF>,<SEG>` (without them every added row is reported as `PROBLEM`). If another person loaded a context into the same flexfield between your two exports, their row shows as `PROBLEM`: check its code is not yours and not changed, and say so.

Then check that your context is disabled and nothing was deployed:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I -c "import csv,sys; print([(r['ContextCode'],r['EnabledFlag']) for r in csv.DictReader(open('exp2/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv',encoding='utf-8-sig')) if r['ContextCode']==sys.argv[1]])" <CTX>
python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='<DFF>'" --query onlyData=true --no-open-browser --output parent_after.json > parent2.log 2>&1
python -I -c "import json; print([(r['DescriptiveFlexfieldCode'],r['DeploymentStatus']) for r in json.load(open('parent_after.json',encoding='utf-8'))['items']])"
```
Expect `[('<CTX>', 'N')]` and the same `DeploymentStatus` as in prerequisite 1.

## Rules and limits
1. A test loads `--enabled N` only; enabling a context shows it on the payment method / payment system pages.
2. New contexts only; never send a changed existing context or segment. There is no delete by CSV.
3. Build the ZIP from the export of THIS task (a ZIP from a sister task's export is refused with HTTP 400 in other modules; GUESS here).
4. Tested with one text segment (value set `Text 150`) on `IBY_PAYMENT_METHODS`, column `ATTRIBUTE1`; other display types, columns and `IBY_BEPINFO` are GUESS. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Choice | `IBY_PAYMENT_METHODS` (application 673, ProtectedFlag N, DEPLOYED) |
| Before | Case B: 2 flexfields, 5 contexts of other tests, 0 segments |
| Import | context `GAPFILL_AB_AR9_FCX1` (disabled) + segment `GAPFILL_AB_AR9_FSG1` on `ATTRIBUTE1`, `Text 150`: ProcessId 100004744562840; 3 rows processed, 0 failed |
| Read back | compare RESULT PASS (context +1, segment +1, nothing else); `EnabledFlag N` |
