"""Added by GoSaaS. Offline. Writes SKILL.md for Manage Contract Types and its two billing-indicator tasks."""
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
VER = "1.0.0"
P = [
 ("OKC_MANAGE_CONTRACT_TYPES", "Manage Contract Types", "manage-contract-types", "", "a plain sell-side enterprise contract type (both billing indicators N)",
  "FSCRT_AA_GF_CT1", "100004744520099", "5 (Contract Type, Additional Party, Allowed Line, Buyer Role, Seller Role)", "Total Objects Processed: 5`, `Total Objects Succeeded: 5"),
 ("PJB_MANAGE_CONTRACT_TYPE_FOR_INTERCOMPANY_BILLING", "Manage Contract Types: Intercompany Billing Indicator", "manage-contract-types-intercompany-billing", "--intercompany Y", "a sell-side enterprise contract type with **InterCompanyFlag = Y** (used for intercompany billing contracts)",
  "FSCRT_AA_GF_CTIC1", "100004744519418", "1 (Contract Type only)", "Total Objects Processed: 1`, `Total Objects Succeeded: 1"),
 ("PJB_MANAGE_CONTRACT_TYPE_FOR_INTERPROJECT_BILLING", "Manage Contract Types: Interproject Billing Indicator", "manage-contract-types-interproject-billing", "--interproject Y", "a sell-side enterprise contract type with **InterProjectFlag = Y** (used for interproject billing contracts)",
  "FSCRT_AA_GF_CTIP1", "100004744520431", "1 (Contract Type only)", "Total Objects Processed: 1`, `Total Objects Succeeded: 1"),
]
OTHERS = "Manage Contract Types (OKC_MANAGE_CONTRACT_TYPES), Manage Contract Types: Intercompany Billing Indicator (PJB_MANAGE_CONTRACT_TYPE_FOR_INTERCOMPANY_BILLING) and Manage Contract Types: Interproject Billing Indicator (PJB_MANAGE_CONTRACT_TYPE_FOR_INTERPROJECT_BILLING)"

T = '''---
skill_id: "gosaas.gap-fills.project-financial-management.{folder}"
name: "{tname} (GoSaaS gap fill)"
description: "Add ONE new contract type ({what_short}) through FSCR's setup-task CSV export and import, with the reference set read live by REST, then prove it with a second export. New contract types only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 5 (batch 10), 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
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
  - "Read-only CSV exports and REST GETs; one CSV import that adds one new contract type. Plan as if it stays (this skill never deletes)."
---

# {tname} (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
A contract type sets the rules for a group of contracts (intent buy or sell, contract class, party roles, line types, terms). This skill adds {what}.
The three tasks {others} use the **same** package (5 CSV files) and the same export scope: each export lists every contract type (VERIFIED), so contract types made by any of the three skills appear in all three exports. Run tests of these tasks one after the other, never at the same time, or the before/after compare sees the other run's row.
Use this skill to add a **new** contract type. Do not use it to change, end-date or delete an existing one: a row with an existing `ContractTypeCode` would update it. Party roles, allowed line types, terms, numbering and e-signature are not covered (all left empty or N; GUESS: they can be added later on the screen or with more rows).

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new contract type code (also used as its name): PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; codes of 15 to 17 characters VERIFIED)
SET      = a reference data set code for the contract type, e.g. COMMON (Step 2 reads its name live)
```
Pick a NAME that does not exist yet (Step 1 says whether it is free). Do not reuse the codes of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls. Use bash (in zsh an unquoted variable holding two words stays one argument).
- **Never read the import log or the export metadata XML with cat, sed or grep**, and never list `import_result` with `ls`: the log holds the environment name and the submitting user name, and FSCR's output file names start with the environment name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `import.out` (FSCR's console output) is not the import log: the one `grep -o` in Step 4 prints only the ProcessId and is allowed.
- `compare_exports.py` prints whole rows on its "added:" lines; do not paste them into reports (Step 5 filters them out).
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- Counts grow: on a shared environment the before-export already lists contract types made by earlier runs of these three skills. That is normal (VERIFIED). On a clean environment it held 0 rows (VERIFIED: seeded or screen-made types of other users may also be listed elsewhere).
- A call "hangs" when it has not returned after 10 minutes (output goes to a file; exports and imports wait up to 500 seconds by design).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code {code} --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
1. **A reference data set** (SET) with its name, read live in Step 2. Contract types are set-enabled. Oracle needs **both** `SetCode` and `SetNameTrans` (the set's name) in the row (VERIFIED: no set gave `JBO-27014: Attribute SetId in ContractTypeEO is required`; SetCode alone gave `OKC_SETUP_INVALID_SETID: You must enter a valid contract types set`; code + name was accepted). `COMMON` (the common set every environment has) worked (VERIFIED).
2. Lookup codes used (seeded, read live if you want to check): Intent `S` (lookup `OKC_SETUP_INTENT`: B = Buy, S = Sell) and ContractClass `CONTRACT` (lookup `OKC_CONTRACT_CLASS`: Enterprise contract) (VERIFIED).
Nothing else: a contract type with no party roles or line types is accepted (VERIFIED).

## Step 1. Read-only export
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
<PY> -I -c "import sys,csv; c=[r['ContractTypeCode'] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('existing codes:', ', '.join(c) or 'none'); print('NAME is', 'TAKEN: pick another' if sys.argv[2] in c else 'free')" "<RUN>/export_before/unz/OKC_CONTRACT_TYPE.csv" "<NAME>"
```
Expect `ZIP written` and 5 CSV files (VERIFIED): `OKC_CONTRACT_TYPE.csv` (66 columns: ContractTypeCode, Name, Description, Intent, StartDate, InterCompanyFlag, InterProjectFlag, ContractClass, SetCode, SetNameTrans, ChrType, LineClass, many option flags ...), `ORA_OKC_CONTRACT_TYPE_ADTL_PARTY.csv`, `ORA_OKC_CONTRACT_TYPE_ALLOWED_LINE.csv`, `ORA_OKC_CONTRACT_TYPE_BUYER_ROLE.csv`, `ORA_OKC_CONTRACT_TYPE_SELLER_ROLE.csv`. If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

## Step 2. Read the reference set's name by REST (read only)
```bash
export PYTHONUTF8=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/setIdSets \\
  --query onlyData=true --query "q=SetCode='<SET>'" --query fields=SetCode,SetName \\
  --no-open-browser --output "<RUN>/sets.json"; echo "rc=$?"
```
Expect `REST GET OK http=200 count=1 hasMore=False` (VERIFIED). count=0 means the set code does not exist: pick another (list them by leaving out the `q=` query).

## Step 3. Build the package
```bash
export PYTHONUTF8=1
<PY> -I "<GAPS>/project-financial-management/scripts/contract_type_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \\
  --prefix "<PREFIX>" --code "<NAME>" --sets-json "<RUN>/sets.json" --set-code "<SET>" {flag}
```
Expect `OKC_CONTRACT_TYPE.csv: 1 row(s)`, the 4 other CSVs with 0 rows, and the ZIP path (VERIFIED). The package holds only NAME's row, never the contract types already in the export. The builder keeps the metadata XML unchanged and writes Name = NAME, Intent S, ContractClass CONTRACT, StartDate 2026/01/01, SetCode and SetNameTrans{flag_note}, every other Y/N option N, and the rest empty (ChrType and LineClass empty were accepted, VERIFIED). It refuses a NAME without PREFIX, longer than 30, already in the export, or a SET that is not in sets.json.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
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
Keep the ProcessId. Success (VERIFIED): `Business object: Contract Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `{totals}`, `Total Objects Failed: 0`, `IMPORT: PASS`. This task reports {objs} business object(s). The import took under a minute.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I "<GAPS>/project-financial-management/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key OKC_CONTRACT_TYPE.csv=ContractTypeCode | grep -v "^   added:"
<PY> -I -c "import csv,sys; r=[x for x in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if x['ContractTypeCode']==sys.argv[2]]; print(sys.argv[2], 'found' if r else 'NOT FOUND', *(f'Intent {{x[\\"Intent\\"]}} Class {{x[\\"ContractClass\\"]}} InterCompany {{x[\\"InterCompanyFlag\\"]}} InterProject {{x[\\"InterProjectFlag\\"]}} Set {{x[\\"SetCode\\"]}}' for x in r))" "<RUN>/export_after/unz/OKC_CONTRACT_TYPE.csv" "<NAME>"
```
PASS = `OKC_CONTRACT_TYPE.csv: before N, after N+1; added 1, removed 0, changed 0`, the 4 other files added 0 / removed 0 / changed 0, `RESULT: PASS`, and the last line `<NAME> found Intent S Class CONTRACT InterCompany {ic} InterProject {ip} Set <SET>` (VERIFIED).
REST: the resource `contractTypes` exists but returned **0 rows** for every query in our test, also for this new type and with no filter (VERIFIED; GUESS: it is filtered by business-unit data access). Do not use it as proof; the export is the proof.

## Rules and limits
1. New contract types only; never send an existing ContractTypeCode and never import a full export.
2. Keep all 6 files in the package; the metadata XML unchanged.
3. Always send SetCode **and** SetNameTrans (Step 2).
4. Test contract types stay (no delete). A new type that no contract uses changes nobody's work.
5. Never run two of the three contract-type skills at the same time (shared export scope).
6. Tested on one environment, release 11.13.26.10.0, on 2026-12-03 (VERIFIED).

## Worked example (VERIFIED, 2026-12-03). Do not reuse these codes.
| Step | Result |
|---|---|
| Export before | 5 CSVs; OKC_CONTRACT_TYPE.csv held the contract types of earlier runs only |
| Set | COMMON, name read by REST setIdSets: count 1 |
| New contract type | `{own}`: Intent S, class CONTRACT, start 2026/01/01, InterCompany {ic}, InterProject {ip} |
| Import | ProcessId {pid}: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | added 1, removed 0, changed 0: RESULT: PASS; the row shows the values above |
{ex}'''

for code, tname, folder, flag, what, own, pid, objs, totals in P:
    ic = "Y" if "intercompany" in flag else "N"
    ip = "Y" if "interproject" in flag else "N"
    ex = ""
    if code == "OKC_MANAGE_CONTRACT_TYPES":
        ex = ("| Earlier tries (same day) | `FSCRT_AA_GF_CT1` without SetCode: ProcessId 100004744500884, `JBO-27014: Attribute SetId in ContractTypeEO is required`; "
              "with SetCode COMMON only: ProcessId 100004744508992, `OKC_SETUP_INVALID_SETID`. Both refused, nothing created (the next export had 0 rows) |\n")
    flag_note = {"": "", "--intercompany Y": ", **InterCompanyFlag Y**", "--interproject Y": ", **InterProjectFlag Y**"}[flag]
    what_short = what.split(" (")[0].replace("**", "")
    d = MOD / folder
    d.mkdir(exist_ok=True)
    (d / "SKILL.md").write_text(T.format(folder=folder, tname=tname, code=code, ver=VER, what=what, what_short=what_short, others=OTHERS,
        flag=flag, flag_note=flag_note, own=own, pid=pid, objs=objs, totals=totals, ic=ic, ip=ip, ex=ex), encoding="utf-8")
    print("wrote", folder)
