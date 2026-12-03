"""Added by GoSaaS. Offline. Writes SKILL.md for the 7 module-scoped "Manage <Product> Value Sets" tasks."""
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
VER = "1.0.2"

P = [
 # key, product name, task code, task name, folder, lookup pattern of the SCOPE module, scope label, own code, pid, extra
 ("GMS", "Grants Management", "ORA_GMS_MANAGE_VALUE_SETS", "Manage Grants Management Value Sets", "manage-grants-value-sets", "ORA_GMS_%", "Grants Management (GMS)", "FSCRT_AA_GF_GMV1", "100004743558478", ""),
 ("PJB", "Project Billing", "ORA_PJB_MANAGE_VALUE_SETS", "Manage Project Billing Value Sets", "manage-project-billing-value-sets", "PJB_%", "Project Billing (PJB)", "FSCRT_AA_GF_PBV1", "100004743550804", ""),
 ("PJO", "Project Control", "ORA_PJO_MANAGE_VALUE_SETS", "Manage Project Control Value Sets", "manage-project-control-value-sets", "PJO_%", "Project Control (PJO)", "FSCRT_AA_GF_POV1", "100004744508765", ""),
 ("PJC", "Project Costing", "ORA_PJC_MANAGE_VALUE_SETS", "Manage Project Costing Value Sets", "manage-project-costing-value-sets", "PJC_%", "Project Costing (PJC)", "FSCRT_AA_GF_PCV1", "100004743552191",
  "Our first read-only export of this task returned HTTP 500 and no ZIP; the same export into a new folder 3 minutes later worked (VERIFIED). Retry as the shell rules say."),
 ("PJF", "Project Foundation", "ORA_PJF_MANAGE_VALUE_SETS", "Manage Project Foundation Value Sets", "manage-project-foundation-value-sets", "PJF_%", "Project Foundation (PJF)", "FSCRT_AA_GF_PFV1", "100004744500826",
  "The task **Manage Project Management Value Sets** (ORA_PJT_MANAGE_VALUE_SETS) lists the same PJF-module value sets (VERIFIED), so value sets made by either skill appear in both exports."),
 ("PJR", "Project Resource Management", "ORA_PJR_MANAGE_VALUE_SETS", "Manage Project Resource Management Value Sets", "manage-project-resource-management-value-sets", "PJR_%", "Project Resource Management (PJR)", "FSCRT_AA_GF_PRV1", "100004743558495", ""),
 ("PJT", "Project Management", "ORA_PJT_MANAGE_VALUE_SETS", "Manage Project Management Value Sets", "manage-project-management-value-sets", "PJF_%", "Project Foundation (PJF), **not** Project Management (PJT)", "FSCRT_AA_GF_PTV2", "100004744500855",
  "**This task is scoped to the Project Foundation (PJF) module, not to PJT** (VERIFIED): its export lists PJF-module value sets, including one made with the Manage Project Foundation Value Sets task. Our first try with the PJT lookup types' ModuleId (`FSCRT_AA_GF_PTV1`, ProcessId 100004743552141) was created (REST shows it) but is **not** in this task's export; try 2 with the PJF ModuleId appeared. So Step 2 reads the PJF lookup types. The export therefore also shows value sets made by the PJF value-set skill: that is normal."),
]

T = '''---
skill_id: "gosaas.gap-fills.project-financial-management.{folder}"
name: "{tname} (GoSaaS gap fill)"
description: "Add ONE new independent value set (with its values) to the {scope_short} module through FSCR's setup-task CSV export and import, with the module's ModuleId read live by REST, then prove it with a second export and a REST read. New value sets only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 5 (batches 09-10), 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "{code}"
task_name: "{tname}"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "{ver}"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports and REST GETs; one CSV import that adds one new value set and its values. Plan as if it stays (this skill never deletes)."
---

# {tname} (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
A value set is the list of allowed values for a flexfield segment or a parameter. This task keeps the value sets of one Applications Core module; its export lists only the value sets whose `ModuleId` is that module (VERIFIED). Scope module of this task: {scope}.
{extra}
Use this skill to add a **new** independent value set (validation type `INDEP`, text, values you choose). Do not use it to change, disable or delete an existing value set or value: a row with an existing `ValueSetCode` would update it. Table-validated and format-only value sets are not covered (GUESS: they need the extra CSVs of the package).

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name that only contains the word, like "gwproject-x", is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
CODE     = the new value set code: PREFIX + short name, upper case letters, digits and _ ; codes of 16 characters were tested (VERIFIED); the limit of about 60 characters is a GUESS (column size)
VALUES   = 1 to a few short test values, e.g. V1 and V2 (at most 10 characters each: the builder sets MaximumLength 10)
```
Pick a CODE that does not exist yet (Step 1 lists the existing ones; the builder refuses a duplicate). Do not reuse the codes of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls.
- **Never read the import log or the export metadata XML with cat, sed or grep**: they hold the environment name and the submitting user name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `import.out` (FSCR's console output) is not the import log: the one `grep -o` in Step 4 prints only the ProcessId and is allowed.
- A call "hangs" when it has not returned after 10 minutes (exports and imports send their output to a file and wait up to 500 seconds by design, so silence alone means nothing).
- FSCR's export and import file names start with the environment name; never copy them into reports.
- If an export makes no ZIP (for example `Error: HTTP 500`), run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- Counts grow: on a shared environment the before-export already lists value sets made by earlier runs of this skill. That is normal.
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if CODE is absent try once more with a NEW code. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code {code} --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test (audit columns empty were accepted).

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs with no output, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **The scope module's ModuleId** (read live in Step 2; never copy it from this file or an export). A value set sent with another module's ModuleId is created but does not appear in this task's export (VERIFIED on the PJT task).
Nothing else: an independent value set is a stand-alone record.

## Step 1. Read-only export (shows the scope and the existing value sets)
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,os; print('metadata XML present' if os.path.exists(sys.argv[1]+'/ASM_SETUP_CSV_METADATA.xml') else 'metadata XML MISSING')" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r['ValueSetCode'] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('existing codes:', ', '.join(c) or 'none'); print('CODE is', 'TAKEN: pick another' if sys.argv[2] in c else 'free')" "<RUN>/export_before/unz/FND_APP_FLEX_VALUE_SET.csv" "<CODE>"
```
Expect `ASM_SETUP_CSV_METADATA.xml` plus 6 CSV files (VERIFIED): `FND_APP_FLEX_VALUE_SET.csv` (the value sets: ValueSetCode, ModuleId, ValidationType, ValueDataType, ValueSubtype, MaximumLength, flags, audit columns ...), `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv` (the values), and 4 CSVs for related, table-validated and view-object value sets. On a clean environment all 6 hold 0 rows (VERIFIED); seeded value sets are not exported. **On a shared environment the two main CSVs already list value sets made by earlier runs of this skill (for example the worked example's code) and their values: that is normal** (VERIFIED). The last commands confirm the metadata XML and list the existing codes; if CODE is TAKEN, pick a new one (no need to export again; the Step 3 builder also refuses a duplicate).

## Step 2. Read the scope module's ModuleId by REST (read only)
Every standard lookup type of a module carries the module's ModuleId (VERIFIED: all lookup types matching `{pat}` share one ModuleId, and a value set sent with it appeared in this task's export).{s2note}
```bash
export PYTHONUTF8=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups \\
  --query onlyData=true --query "q=LookupType LIKE '{pat}'" --query fields=LookupType,ModuleId --query limit=500 \\
  --no-open-browser --output "<RUN>/module_lookups.json"; echo "rc=$?"
MID=$(<PY> -I "<GAPS>/project-financial-management/scripts/module_id_from_lookups.py" "<RUN>/module_lookups.json"); echo "ModuleId read: ${{#MID}} characters"
```
Expect `REST GET OK http=200 count=<n> hasMore=False` (n depends on the environment and is not checked; we saw 14 to 104) and `ModuleId read: 32 characters`. If it says `hasMore=True`, run it again with `--query limit=1000`; the helper needs only the lookup types that were read to agree. `MID` is read again in Steps 3 and 5 on purpose, because shell variables do not survive between calls. The helper STOPs if the lookup types disagree; then STOP and report (do not guess).

## Step 3. Build the package
```bash
export PYTHONUTF8=1
MID=$(<PY> -I "<GAPS>/project-financial-management/scripts/module_id_from_lookups.py" "<RUN>/module_lookups.json")
<PY> -I "<GAPS>/project-financial-management/scripts/value_set_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \\
  --prefix "<PREFIX>" --code "<CODE>" --module-id "$MID" --value V1 --value V2
```
Expect `FND_APP_FLEX_VALUE_SET.csv: 1 row(s)`, `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv: 2 row(s)` (one per `--value`), the 4 other CSVs with 0 rows, and the ZIP path (VERIFIED). These counts are the package only: it holds CODE's rows and never the value sets already in the export. The builder keeps the metadata XML unchanged, uses the export's headers, writes ValidationType `INDEP`, ValueDataType `VARCHAR2`, ValueSubtype `TEXT`, MaximumLength 10, uppercase/zero-fill/security flags N, each value enabled with SummaryFlag N, and leaves the audit columns empty (VERIFIED: Oracle accepts them empty). It refuses a CODE without PREFIX, a ModuleId that is not 32 characters, or a CODE already in the export.

## Step 4. Import
Approval: the person must approve the environment, the task and CODE before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \\
  --task-code {code} --task-name "{tname}" \\
  --zip-file "<RUN>/payload/new.zip" \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Application Flexfield Value Set. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed` (1 value set + the number of values; 3 with V1 and V2), `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute.

## Step 5. Read back (second export compared with the first, plus REST)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/valueSets \\
  --query onlyData=true --query "q=ValueSetCode='<CODE>'" --query expand=values \\
  --no-open-browser --output "<RUN>/rest_after.json"; echo "rc=$?"
MID=$(<PY> -I "<GAPS>/project-financial-management/scripts/module_id_from_lookups.py" "<RUN>/module_lookups.json")
<PY> -I "<GAPS>/project-financial-management/scripts/value_set_readback.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" "<CODE>" "$MID" 2 --rest "<RUN>/rest_after.json"
```
The `2` is the number of values you sent. `READBACK: PASS` = no value set or value of the before-export removed or changed, CODE added with the scope module's ModuleId and 2 values, and the REST resource `valueSets` shows CODE with 2 values (VERIFIED). Expect `REST GET OK http=200 count=1 hasMore=False` and, before the PASS line, `value sets before N, after N+1; values before M, after M+2; removed 0, changed 0`, `<CODE>: found, ModuleId matches, ValidationType INDEP, values 2 (expected 2)` and `REST: <CODE> found, values 2`.

## Rules and limits
1. New value sets only; never send an existing ValueSetCode and never import a full export.
2. Keep all 7 files in the package; the metadata XML unchanged.
3. Always send the scope module's ModuleId (Step 2).
4. Test value sets stay (no delete). They are not attached to any flexfield segment, so nobody's screens change.
5. Tested on one environment, release 11.13.26.10.0, on 2026-12-03 for all 7 Project Financial Management value-set tasks (GMS, PJB, PJC, PJF, PJO, PJR, PJT) (VERIFIED).

## Worked example (VERIFIED, 2026-12-03). Do not reuse these codes.
| Step | Result |
|---|---|
| Export before | 0 rows in all 6 CSVs (clean environment; on a shared one, codes of earlier runs appear) |
| ModuleId | read from the `{pat}` standard lookup types: one value, 32 characters |
| New value set | `{own}`, INDEP / VARCHAR2 / TEXT, max length 10, values V1 and V2 |
| Import | ProcessId {pid}: 3 rows processed, 0 failed; IMPORT: PASS |
| Export after + REST | value sets added 1, values added 2, removed 0, changed 0; ModuleId matches; REST count 1 with 2 values: READBACK: PASS |
{ex_extra}'''

for key, prod, code, tname, folder, pat, scope, own, pid, extra in P:
    ex_extra = ""
    if key == "PJT":
        ex_extra = "| Earlier try (same day) | `FSCRT_AA_GF_PTV1` sent with the PJT lookup types' ModuleId: ProcessId 100004743552141, IMPORT PASS and REST shows it, but it is absent from this task's export (it belongs to the PJT module) |\n"
    scope_short = scope.split(",")[0]
    d = MOD / folder
    d.mkdir(exist_ok=True)
    (d / "SKILL.md").write_text(T.format(folder=folder, tname=tname, code=code, ver=VER, scope=scope, scope_short=scope_short,
                                         extra=("\n" + extra + "\n") if extra else "", pat=pat, own=own, pid=pid, ex_extra=ex_extra, s2note=(" `PJF_%` is right for this PJT task: it is scoped to the PJF module (see above)." if key=="PJT" else "")), encoding="utf-8")
    print("wrote", folder)
