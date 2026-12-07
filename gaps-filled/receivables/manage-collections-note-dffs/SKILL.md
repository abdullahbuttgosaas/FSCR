---
skill_id: "gosaas.gap-fills.receivables.manage-collections-note-dffs"
name: "Manage Collections Note Descriptive Flexfields: add a new disabled context with one segment by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new DISABLED context with ONE text segment to the notes flexfield ZMM_NOTE_DFF through the task's FSM CSV import; the flexfield's own row is sent unchanged (from the export, or read live by REST when the export is empty). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 08, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "IEX_MANAGE_COLLECTIONS_NOTE_DESCRIPTIVE_FLEXFIELDS"
task_name: "Manage Collections Note Descriptive Flexfields"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas revenue-management/scripts (dff_context_package.py, check_dff_rows.py, compare_fsm_exports_cf.py, read_import_log.py, rest_call.py)"
side_effects:
  - "One CSV import that adds a context and a segment to a flexfield that live pages use. A test loads the context DISABLED (EnabledFlag N), so no page offers it. The flexfield's own row goes in unchanged. No deployment is run. Plan as if the records stay (there is no delete by CSV)."
---

# Manage Collections Note Descriptive Flexfields (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). Read FSCR's flexfield skill (`core/fusion-api/apps-common/descriptive-flexfields`) for real designs. This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
Notes (on customers, transactions, collections and many other objects) use the notes flexfield `ZMM_NOTE_DFF` ("Notes Descriptive Flexfields", application 10062, VERIFIED by REST). VERIFIED 2026-12-07: this task's export scope is that one flexfield; Manage Receivables Note Descriptive Flexfields and the Revenue Management, Project and Resource note flexfield tasks use the same flexfield and package, so a context made by one shows in all their exports. Run their tests one after the other.

The package (VERIFIED, 13 CSV files + `ASM_SETUP_CSV_METADATA.xml`) is the standard flexfield package: parent `FND_APP_DESCRIPTIVE_FLEXFIELD.csv`, contexts `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv`, segments `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv`, and 10 more. A child row is processed only when its parent row is in the same ZIP, so the builder copies the flexfield's own row **unchanged**.

Use it to add a context with one field. **For a test** the context is disabled (`EnabledFlag N`): it exists, but no page offers it. Do not use it to change or delete an existing context or segment (a row with an existing code would update it).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder (holds receivables\ and revenue-management\scripts\)
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
DFF    = ZMM_NOTE_DFF
CTX    = new context code = PREFIX + short name (upper case letters, digits, _), not yet in the flexfield
SEG    = new segment code = PREFIX + short name, at most 30 characters
COL    = a column of the flexfield: ATTRIBUTE1 to ATTRIBUTE15 (VERIFIED: earlier contexts use ATTRIBUTE10 to ATTRIBUTE15; a column is used only inside its own context, so it may repeat across contexts)
VS     = an existing character value set: Text 150 (VERIFIED)
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts and `rest_call.py`: full path and `python -B` (never `-I`). Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never cat/grep the import log, the metadata XML or FSCR's `.out` files whole: they hold the environment name and a user name. FSCR's output file names start with the environment name: never copy them into reports. To look at an `.out` file: `sed -E 's#https?://[^ "]+#<URL>#g' "<file>" | tail -5`.
- If an export makes no ZIP (`NO ZIP`, often a dropped connection, `WinError 10060`), run it again into a NEW folder (read only; up to 3 times) and **use that folder name in every later command** in place of the old one.
- Sign-in: if a call says HTTP 401/403 or hangs with no output, stop it and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page on port 8765; with a valid saved sign-in it returns at once). About one hour. Never print tokens, the server address or user names.

## Prerequisites
1. DFF is fixed: `ZMM_NOTE_DFF` (the task's export scope; VERIFIED).
2. Read the flexfield's own row live (read only; the builder uses it when the export has no row for DFF):
   ```bash
   export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
   cd "<RUN>"; python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='<DFF>'" --query onlyData=true --no-open-browser --output parent.json > parent.log 2>&1; echo "rc=$?"
   python -I -c "import json; print([(r['DescriptiveFlexfieldCode'],r['ApplicationId'],r['ProtectedFlag'],r['DeploymentStatus']) for r in json.load(open('parent.json',encoding='utf-8'))['items']])"
   ```
   Expect one row with `ProtectedFlag N`. Note `DeploymentStatus` (VERIFIED `DEPLOYED`).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IEX_MANAGE_COLLECTIONS_NOTE_DESCRIPTIVE_FLEXFIELDS --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/exp1"
python -I -c "import csv,sys; d,f=sys.argv[1],sys.argv[2]; K='FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode'; rd=lambda n: [r for r in csv.DictReader(open(d+'/'+n,encoding='utf-8-sig')) if r[K]==f]; print('parent rows', sum(r['DescriptiveFlexfieldCode']==f for r in csv.DictReader(open(d+'/FND_APP_DESCRIPTIVE_FLEXFIELD.csv',encoding='utf-8-sig')))); print('contexts', [r['ContextCode'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv')]); print('global columns', [r['ColumnName'] for r in rd('ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv')])" "<RUN>/exp1/unz" <DFF>
```
- **Case A:** `parent rows 0` and `contexts []`: nobody has added a context to DFF yet (the export lists a flexfield only after a first context was imported; then it lists all its contexts). Not expected for this flexfield (other note tasks have already added contexts).
- **Case B:** `parent rows 1` and contexts are listed (earlier tests too). VERIFIED on the tested environment: 8 or more contexts, all earlier disabled test contexts; the count grows with every run.
- CTX must not be among the listed contexts; COL must not be among the global columns (the builder checks both).

## Step 2. Build (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<H>/dff_context_package.py" --export-dir exp1/unz --dff <DFF> --parent-json parent.json --prefix <PREFIX> --context <CTX> --segment <SEG> --column <COL> --value-set "Text 150" --enabled N --out-dir pay --zip-name dff.zip
```
Success (VERIFIED): in Case A first `parent row of <DFF> taken from parent.json (REST read)`; then `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv: 1 rows`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv: 1 rows` and `wrote pay\dff.zip`. The builder refuses codes without the prefix, an existing context, a segment code over 30 characters and a column used by a global segment.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task, DFF, CTX and SEG before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code IEX_MANAGE_COLLECTIONS_NOTE_DESCRIPTIVE_FLEXFIELDS --task-name "Manage Collections Note Descriptive Flexfields" --zip-file "<RUN>/pay/dff.zip" --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Application Descriptive Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.
- **`IMPORT: FAIL (found 0 process logs ...)` after a ProcessId was printed** = the script lost the connection while waiting (VERIFIED on this environment). The import still runs: **never import again**. Wait 2 minutes, then fetch the log and read it again with the `read_import_log.py` line:
  `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code IEX_MANAGE_COLLECTIONS_NOTE_DESCRIPTIVE_FLEXFIELDS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt" > "<RUN>/recover.out" 2>&1`
- No ProcessId line at all: do not import again; wait 10 minutes and do Step 4. If CTX is not in the after-export, nothing was created; try once more with NEW codes.
- Oracle refuses a column the flexfield does not have (`FND-2637`) and creates nothing: build again with another column and NEW codes.

## Step 4. Read back
Export again (Step 1's first two lines with `exp1` replaced by `exp2` everywhere). Then:
- **Case A** (the before-export had no row for DFF; now the flexfield appears with its own row and Oracle's context segment row): prove that only your two rows were created or updated on the load day. DAY = the server date of your new context row, read from the export (VERIFIED: the server date can be a day behind your local date):
  ```bash
  export PYTHONUTF8=1
  cd "<RUN>"; DAY=$(python -I -c "import csv,sys; print([r['CreationDate'][:10] for r in csv.DictReader(open('exp2/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv',encoding='utf-8-sig')) if r['ContextCode']==sys.argv[1]][0])" <CTX>); echo "DAY=$DAY"
  python -I "<H>/check_dff_rows.py" --export-dir exp2/unz --dff <DFF> --date "$DAY" --prefix <PREFIX> --expect-context <CTX> --expect-segment <SEG>
  ```
- **Case B** (DFF was already in the before-export):
  ```bash
  export PYTHONUTF8=1
  cd "<RUN>"; python -I "<H>/compare_fsm_exports_cf.py" exp1/unz exp2/unz --key "FND_APP_DESCRIPTIVE_FLEXFIELD.csv=DescriptiveFlexfieldCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode,ContextCode" --key "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode,SegmentCode" --expect "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=<DFF>,<CTX>" --expect "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv=<DFF>,<SEG>" | cut -c1-220
  ```
Both print `RESULT: PASS` when only your context and segment were added (VERIFIED). In Case A do not use the compare: it shows the flexfield's own row and Oracle's context segment row as "added" (`PROBLEM`), which only means the export now lists the flexfield. If another person loaded a context into the same package between your two exports, its rows show as extra added rows; then check that `removed 0` and `changed 0` hold and your own rows are the ones with your PREFIX.

Then check that your context is disabled and nothing was deployed:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I -c "import csv,sys; print([(r['ContextCode'],r['EnabledFlag']) for r in csv.DictReader(open('exp2/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv',encoding='utf-8-sig')) if r['ContextCode']==sys.argv[1]])" <CTX>
python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='<DFF>'" --query onlyData=true --no-open-browser --output parent_after.json > parent2.log 2>&1
python -I -c "import json; print([(r['DescriptiveFlexfieldCode'],r['DeploymentStatus']) for r in json.load(open('parent_after.json',encoding='utf-8'))['items']])"
```
Expect `[('<CTX>', 'N')]` and the same `DeploymentStatus` as in prerequisite 2 (VERIFIED `DEPLOYED` before and after; no deploy step is needed or run).

## Rules and limits
1. A test loads `--enabled N` only; enabling a context shows it to everyone on the flexfield's pages.
2. New contexts only; never send a changed seeded context or segment. There is no delete by CSV.
3. Build the ZIP from the export of THIS task (a ZIP from a sister task's export is refused with HTTP 400 in other modules; GUESS here).
4. Tested with one text segment (value set `Text 150`); other display types are GUESS. Tested on one environment (release 11.13.26.10.0).
5. Do not test at the same time as the other note flexfield tasks (shared package).

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Before | Case B: `ZMM_NOTE_DFF` with 8 contexts and 8 segments; `ProtectedFlag N`, `DEPLOYED` |
| Import | context `GAPFILL_AB_AR8_CNCX1` (disabled) + segment `GAPFILL_AB_AR8_CNSG1` on `ATTRIBUTE10`, `Text 150`: ProcessId 100004743594181; 3 rows processed, 0 failed |
| Read back | the sign-in expired before the after-export (it waited for a browser sign-in and made no ZIP); after a new sign-in the export was run again into a new folder: contexts 8 -> 9, segments 8 -> 9, only the two rows added, changed 0: RESULT PASS; `EnabledFlag N`; `DEPLOYED` before and after |
