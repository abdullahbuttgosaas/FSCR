---
skill_id: "gosaas.gap-fills.project-financial-management.update-receiving-account-rules"
name: "Update Receiving Account Rules (GoSaaS gap fill)"
description: "Add ONE new, disabled account rule for the Receiving (purchasing receipts) application through FSCR's setup-task CSV export and import (copy of a simple working rule), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 7 (AB), 2026-12-05. Written and tested live on one test environment. NOT official FSCR."
task_code: "PJC_UPDATE_RECEIVING_ACCOUNT_RULES"
task_name: "Update Receiving Account Rules"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs); one CSV import that adds one new record. Plan as if it stays (this skill never deletes)."
---

# Update Receiving Account Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
An account rule (accounting derivation rule, Subledger Accounting) decides which account a subledger line gets. The project-costing task **Update Receiving Account Rules** exports and loads these rules for the subledger applications of the environment (VERIFIED: the export of all four project account-rule tasks holds the same rule files and the rules of every application, not only Receiving (purchasing receipts)). This skill adds ONE **new** account rule for the **Receiving (purchasing receipts)** application by copying a simple working rule of that application under a new code. The new rule is **disabled** (`EnabledFlag N`) and used by no rule set, so it changes nobody's accounting.
Do not use it to change, end-date or delete an existing record: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new rule code: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (names of 24 characters VERIFIED)
APP      = PO (the ApplicationShortName of the rule to copy)
SOURCE   = the code of ONE simple working rule of that application (Step 2)
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (Windows Git Bash; write paths as `E:/...`, never `/e/...`). Shell variables do not survive between tool calls. Use bash.
- **Never print the import log, the export metadata XML or FSCR's `*.out` files whole** (they hold the environment name and the submitting user name). Read the import log only with `read_import_log.py` (Step 4). FSCR's output file names start with the environment name: never copy them into a report.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); the steps filter them out with `grep -v "^   added:"`.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- A call "hangs" when it has not returned after 10 minutes; exports and imports wait up to 400 seconds by design.
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run the read-back step, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again.
- Build the ZIP from the export of THIS task. A ZIP built from the export of a sister task is refused with HTTP 400 (VERIFIED), because the metadata inside names the task.

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser > "<RUN>/login.log" 2>&1`. Port 8765 must be free. The person finishes the browser page. Never print `login.log` (it holds the sign-in address).
- Never print tokens, the server address or user names.

## Prerequisites
1. **A simple working rule of application `PO`** in the export to copy (SOURCE): enabled, `SegmentRuleTypeCode C`, exactly one row in `XLA_ADR_RULE_DETAIL.csv` and no row in `XLA_ADR_RULE_COND.csv`. Step 2 lists them. If the export has none for this application, STOP (GUESS: then copy a rule of another application of the export, the helper does not care).
Nothing else (VERIFIED).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJC_UPDATE_RECEIVING_ACCOUNT_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
```

Expect `ZIP written` and these files (VERIFIED): `XLA_ADR_RULE.csv`, `XLA_ADR_RULE_DETAIL.csv`, `XLA_ADR_RULE_TRANSLATION.csv`, `XLA_ADR_RULE_COND.csv`. VERIFIED counts at our test: 25 rules at the first run (17 AP, 5 PO, 2 CJM, 1 CST); later runs list more, so expect at least 25 on the first run.

## Step 2. Choose SOURCE (read only)
```bash
export PYTHONUTF8=1
<PY> -I - "<RUN>/export_before/unz" "PO" <<'PYEOF'
import csv, sys
d, app = sys.argv[1], sys.argv[2]
rd = lambda n: list(csv.DictReader(open(d + '/' + n, encoding='utf-8-sig')))
R = rd('XLA_ADR_RULE.csv'); D = rd('XLA_ADR_RULE_DETAIL.csv'); C = rd('XLA_ADR_RULE_COND.csv')
cond = {x['XLA_ADR_RULE.SegmentRuleCode'] for x in C}
nd = {}
for x in D: nd[x['XLA_ADR_RULE.SegmentRuleCode']] = nd.get(x['XLA_ADR_RULE.SegmentRuleCode'], 0) + 1
for r in R:
    if r['ApplicationShortName'] == app:
        ok = r['SegmentRuleTypeCode'] == 'C' and r['EnabledFlag'] == 'Y' and nd.get(r['SegmentRuleCode']) == 1 and r['SegmentRuleCode'] not in cond
        print(('OK    ' if ok else 'no    '), r['SegmentRuleCode'], r['SegmentRuleTypeCode'], r['EnabledFlag'], nd.get(r['SegmentRuleCode']))
PYEOF
```
Pick one line that starts with `OK` as SOURCE: if `AG_PO_ACCRUAL` (the VERIFIED worked example) is listed with `OK`, use it, otherwise any other `OK` line. Check that NAME is free: `grep -c "<NAME>" "<RUN>/export_before/unz/XLA_ADR_RULE.csv"` must print 0.

## Step 3. Build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix "<PREFIX>" \
  --top XLA_ADR_RULE.csv --key SegmentRuleCode --source <SOURCE> --new <NAME> \
  --set "XLA_ADR_RULE.csv:EnabledFlag=N" --set "*:Name=<NAME>" --set "*:Description=GoSaaS gap fill test rule" \
  --max-len 30 --audit-from-metadata
```
Expect (VERIFIED) `XLA_ADR_RULE.csv: 1 row(s)`, `XLA_ADR_RULE_COND.csv: 0 row(s)`, `XLA_ADR_RULE_DETAIL.csv: 1 row(s)`, `XLA_ADR_RULE_TRANSLATION.csv: 1 row(s)` and the ZIP path. The package holds only the new rows; the metadata XML is copied unchanged. `--audit-from-metadata` fills the audit columns with the export's submitter (never printed). The rule is disabled (`EnabledFlag N`) so no rule set can use it.

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code PJC_UPDATE_RECEIVING_ACCOUNT_RULES --task-name "Update Receiving Account Rules" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.
Success (VERIFIED): `Business object: Subledger Account Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Subledger Account Rule Detail. Status: Completed successfully`, `Total Objects Succeeded: 2`, `IMPORT: PASS`.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code PJC_UPDATE_RECEIVING_ACCOUNT_RULES --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1
S="<GAPS>/project-financial-management/scripts"
<PY> -I "$S/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key XLA_ADR_RULE.csv=SegmentRuleCode | grep -v "^   added:"
<PY> -I "$S/row_check.py" "<RUN>/export_after/unz/XLA_ADR_RULE.csv" SegmentRuleCode "<NAME>" "EnabledFlag=N"
```
PASS = `removed 0, changed 0` on every file, `added 1` on `XLA_ADR_RULE.csv`, `XLA_ADR_RULE_DETAIL.csv` and `XLA_ADR_RULE_TRANSLATION.csv` (and 0 on the condition file), `RESULT: PASS`, and `row_check.py` ends with `CHECK: PASS` (VERIFIED). If someone else imported a rule between your two exports, extra `added` rows are normal; your own NAME must be there.

## Rules and limits
1. New records only; never send an existing rule code and never import a full export.
2. Copy only a rule that has no conditions (the helper copies conditions only when they point at the top rule's key; a rule with conditions is GUESS).
3. The test rule stays (no delete). It is disabled and unused: it changes nobody's accounting.
4. The four project account-rule tasks (Payables, Purchasing, Receiving, Inventory) export the **same** package and scope; run their tests one after the other, never in parallel.
5. Tested on one environment, release 11.13.26.10.0, on 2026-12-05 (VERIFIED).

## Worked example (VERIFIED, 2026-12-05). Do not reuse this name.
| Step | Result |
|---|---|
| Export before | the four CSV files above; 25 rules at the first run (17 AP, 5 PO, 2 CJM, 1 CST); later runs list more, so expect at least 25 |
| New record | `GAPFILL_AB_PF17_RC1` copied from `AG_PO_ACCRUAL` (application PO), disabled |
| Import | ProcessId 100004743573249: 1 rule row processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added (rule, detail, translation), removed 0, changed 0: RESULT: PASS; CHECK: PASS |
