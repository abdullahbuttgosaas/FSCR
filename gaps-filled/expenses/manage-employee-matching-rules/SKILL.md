---
skill_id: "gosaas.gap-fills.expenses.manage-employee-matching-rules"
name: "Manage Employee Matching Rules (GoSaaS gap fill)"
description: "Add a new code to the Expenses lookup type EXM_EMP_MATCH_RULE (task Manage Employee Matching Rules) through FSCR's setup-task CSV export and import (Financials generic lookup package), then read it back by REST and a second export. New codes only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 01, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_EMPLOYEE_MATCHING_RULES"
task_name: "Manage Employee Matching Rules"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only export and REST reads; one CSV import that adds one new code to the lookup type EXM_EMP_MATCH_RULE. The code shows in that list for every user (loaded disabled: it is not offered for use). There is no delete by CSV: plan as if it stays."
---

# Manage Employee Matching Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
Employee matching rules decide how a new corporate card in an issuer's transaction file is matched to an employee (seeded codes: default rule, worker number rule, an AMEX rule that is disabled). A card program names one rule. (GUESS from the code names; not opened in our test.) The type is level `S` (system) by REST, yet Oracle's CSV import ACCEPTS a new code (VERIFIED). A new code has no matching logic behind it (GUESS), so load test codes with `EnabledFlag` `N`: then no card program can pick it by mistake (GUESS).
The task's export scope is the one lookup type `EXM_EMP_MATCH_RULE` (VERIFIED). The task uses the **Financials generic lookup** package (`FUN_APP_GENERIC_LOOKUP` files), not the standard lookup package of other lookup tasks (VERIFIED).
Use this skill to **add a new code**. Do not use it to rename, disable or end-date an existing code: a row with an existing code would update it.

## Placeholders
```text
FSCR    = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS    = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN     = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
          Check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX  = your test prefix, e.g. GAPFILL_<INITIALS>_
CODE    = the new code: PREFIX + short name (upper case, digits, _; max 30 GUESS), e.g. GAPFILL_AB_X1
MEANING = its display name (max 80 GUESS; must not be the meaning of another code of EXM_EMP_MATCH_RULE; no "|")
DESC    = a short description (optional; no "|")
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`, and never pass `$PWD`: it is a `/e/...` path and FSCR's REST client then fails with `No module named 'rest_client_common'`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<CODE>` ... in the commands below is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"`, which prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL` (it judges the LAST status line: the log also holds progress lines such as `Status: In progress` and `A total of 0 rows were processed`, which are normal). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Use only the helper scripts and commands shown below. Existing codes may carry people's names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written (the error lines hold the server address). If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`; the script's `--wait-seconds` is enough. Save its output to `<RUN>/import.out`. The ProcessId is on the line `Started setup task CSV import process: <n>`; `grep -o` on that line is safe; never print `import.out` whole (it may hold the server address).
- If the import prints an error and there is **no** ProcessId line, you cannot tell whether Oracle got the file. **Do not import again.** Run the Step 4 REST read every minute for 10 minutes. If CODE shows up, go on with Step 4. If not, nothing was created (prove it with the after-export of Step 4); a second import needs the person's approval again.
- If the connection drops **after** the ProcessId line, the import still runs: **never import again**. Fetch its log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code EXM_MANAGE_EMPLOYEE_MATCHING_RULES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` (again if it says not complete), then read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`:
  `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
None: the lookup type `EXM_EMP_MATCH_RULE` is seeded. Step 2 reads it live and checks that CODE and MEANING are free.

## Step 1. Read-only export (shows the scope and the files)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_EMPLOYEE_MATCHING_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
python -I "<GAPS>/expenses/scripts/scope_lookup_types.py" "<RUN>/export_before/unz"
python -I -c "
import csv,glob,os,sys
for f in sorted(glob.glob(sys.argv[1]+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
" "<RUN>/export_before/unz"
```
Expect (VERIFIED): `ZIP written`; `scope_lookup_types.py` prints the bare type name `EXM_EMP_MATCH_RULE`; the last command lists 5 files: `ASM_SETUP_CSV_METADATA.xml`, `FUN_APP_GENERIC_LOOKUP.csv`, `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv`, `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE_TRANSLATION.csv`. The CSVs hold only codes that were added or changed on this environment; seeded codes are not exported. On a fresh environment the files are empty (header only); where earlier tests added codes (for example your own earlier test codes), the code and translation files hold those rows. Both are normal. VERIFIED

## Step 2. Read EXM_EMP_MATCH_RULE by REST (read only) and build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
B="/fscmRestApi/resources/11.13.18.05/standardLookups/EXM_EMP_MATCH_RULE"
python -B "$H" "<FSCR>" "$B" --query onlyData=true --no-open-browser --output "<RUN>/type_before.json" > "<RUN>/rest_before.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" "$B/child/lookupCodes" --query limit=500 --query onlyData=true --no-open-browser --output "<RUN>/codes_before.json" >> "<RUN>/rest_before.out" 2>&1; echo "rc=$?"
python -I "<GAPS>/expenses/scripts/generic_lookup_package.py" \
  --export-dir "<RUN>/export_before/unz" --type-json "<RUN>/type_before.json" --codes-json "<RUN>/codes_before.json" \
  --out "<RUN>/payload/new.zip" --prefix <PREFIX> --code <CODE> --meaning "<MEANING>" --desc "<DESC>" --enabled N --probe-system-type
```
- Both `rc=0` = the reads worked. To look at an error safely: `sed -E 's#https?://[^ "]+#<URL>#g' "<RUN>/rest_before.out" | tail -3`. VERIFIED
- Run `rest_call.py` **without** `-I` (FSCR sign-in needs packages from the user site on Windows), and pass the FSCR folder as `E:/...`. It wraps FSCR's own `fusion_rest_client.py` unchanged and shows Oracle's real error text.
- Read the codes from the **child** collection with `limit=500`. `?expand=lookupCodes` returns only the first 25 codes (VERIFIED: a type with 109 codes showed 25), which breaks the duplicate and read-back checks.
- The builder prints `TYPE EXM_EMP_MATCH_RULE level <L> codes <n>` (`<L>` = the type's CustomizationLevel: `E` or `U` allow new codes, `S` = system; `<n>` = codes now on the type), then the files with `FUN_APP_GENERIC_LOOKUP.csv: 1 row(s)` and `FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv: 1 row(s)` (the other two `0 row(s)`), then `ZIP ...`. If it prints `STOP: ...`, nothing is built: read the reason (`MEANING TAKEN` = choose another MEANING; `CODE already exists` = choose another CODE) and run the builder again. VERIFIED
- What the builder writes (VERIFIED): the code row (`LookupType`, `LookupCode`, `ViewApplicationId` 0, `SetCode` COMMON, `Meaning`, `Description`, `EnabledFlag`, `ModuleKey` EXM, `ModuleType` APPLICATION, `ModuleId` read from the REST type, `ChangeSinceLastRefresh` N) and its US translation row. `ChangeSinceLastRefresh` is required on both rows: empty gives `JBO-27014 Attribute ChangeSinceLastRefresh ... is required` and nothing is created (VERIFIED). No type row is needed: the code row is a top-level object (VERIFIED).
- **This type is level `S` (system).** The builder stops on a level-S type unless you add `--probe-system-type`, which this skill's command already does: Oracle's CSV import accepts a new code here (VERIFIED 2026-11-30). The command also passes `--enabled N`, so the test code is loaded **disabled** (GUESS: a disabled code is not offered to card programs). Do not change these two flags.

## Step 3. Import
Approval: the person must approve the environment, the task and CODE before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code EXM_MANAGE_EMPLOYEE_MATCHING_RULES --task-name "Manage Employee Matching Rules" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): the output holds `Business object: Financials Generic Lookup. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed` (the code row; its translation is counted inside it), then `Total Objects Processed: 1`, `Total Objects Succeeded: 1`, `Total Objects Failed: 0`, and ends with `IMPORT: PASS`. Earlier progress lines (`Status: In progress`, `A total of 0 rows were processed`) are normal.

## Step 4. Read back (REST before vs after, and a second export)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
B="/fscmRestApi/resources/11.13.18.05/standardLookups/EXM_EMP_MATCH_RULE"
python -B "$H" "<FSCR>" "$B" --query onlyData=true --no-open-browser --output "<RUN>/type_after.json" > "<RUN>/rest_after.out" 2>&1; echo "rc=$?"
python -B "$H" "<FSCR>" "$B/child/lookupCodes" --query limit=500 --query onlyData=true --no-open-browser --output "<RUN>/codes_after.json" >> "<RUN>/rest_after.out" 2>&1; echo "rc=$?"
python -I "<GAPS>/expenses/scripts/lookup_readback.py" "<RUN>" <CODE> N
```
`READBACK: PASS` = the type row did not change, no code was removed or changed, and CODE was added with `EnabledFlag` `N`. VERIFIED. (If someone else adds a code to EXM_EMP_MATCH_RULE at the same moment, `added` lists theirs too and this prints FAIL: look at the `added` list before you judge.)
Second check: a new read-only export into `export_after`, then the compare:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_EMPLOYEE_MATCHING_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key FUN_APP_GENERIC_LOOKUP.csv=LookupType+LookupCode \
  --key FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv=LookupType+LookupCode+Language \
  --expect FUN_APP_GENERIC_LOOKUP.csv=<CODE> --expect FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv=<CODE>
```
`RESULT: PASS` = nothing removed or changed, and CODE (and its US translation) are among the added rows. VERIFIED. Codes others add to EXM_EMP_MATCH_RULE meanwhile also show as "added"; that is not a change to existing rows: check that your CODE is listed and that removed and changed are 0.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Employee Matching Rules**: CODE is in the list of codes. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. New codes only. Never send an existing code (it would update it); never send the type row.
2. Codes: upper case, digits, `_`, max 30 (GUESS); meaning max 80 and unique in the type (GUESS).
3. A new code shows to every user of the list. Test codes stay (no delete by CSV); record them.
4. The Expenses lookup tasks share this package; Manage Travel Policy Lookup Types exports ALL Expenses lookups. Run imports of tasks with an overlapping scope one after the other.
5. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
Counts are from our first run; every test adds codes, so later runs see more codes before. That is expected.
| Step | Result |
|---|---|
| Export before | 5 files; scope EXM_EMP_MATCH_RULE; 0 code rows |
| REST before | EXM_EMP_MATCH_RULE: 3 codes |
| New code | `GAPFILL_AB_E1_EMR1` "GAPFILL AB E1 EMR1" |
| Import | ProcessId 100004744444945: 1 row processed, 0 failed |
| REST after | added 1 (`GAPFILL_AB_E1_EMR1`), removed 0, changed 0, type unchanged: PASS |
| Export after | compare PASS (only the new code and its translation added) |
Our own test code was loaded enabled (`Y`) before the rule to load test codes disabled was written; it is not used by any card program.
