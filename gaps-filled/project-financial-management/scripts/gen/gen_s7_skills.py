"""Added by GoSaaS. Offline. Writes SKILL.md, STATUS.md and CHANGELOG.md for the 10 tasks of sitting 7 (AB, batches 17 and 18).

Run:  python -I gen_s7_skills.py [--fresh fresh.json]
fresh.json (optional) = {"<folder>": {"pass": "...", "records": "...", "notes": "..."}} filled after the fresh tests.
"""
import json, sys
from pathlib import Path

MOD = Path(__file__).resolve().parents[2]
DATE = "2026-12-05"
VER = "1.0.0"

SHELL = """## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` (Windows Git Bash; write paths as `E:/...`, never `/e/...`). Shell variables do not survive between tool calls. Use bash.
- **Never print the import log, the export metadata XML or FSCR's `*.out` files whole** (they hold the environment name and the submitting user name). Read the import log only with `read_import_log.py` (Step 4). FSCR's output file names start with the environment name: never copy them into a report.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); the steps filter them out with `grep -v "^   added:"`.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- A call "hangs" when it has not returned after 10 minutes; exports and imports wait up to 400 seconds by design.
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run the read-back step, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again.
- Build the ZIP from the export of THIS task. A ZIP built from the export of a sister task is refused with HTTP 400 (VERIFIED), because the metadata inside names the task.
"""

SIGNIN = """## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B`; run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser > "<RUN>/login.log" 2>&1`. Port 8765 must be free. The person finishes the browser page. Never print `login.log` (it holds the sign-in address).
- Never print tokens, the server address or user names.
"""

PH = """## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
{extra}
```
Pick a NAME that does not exist yet. Do not reuse the names of the worked example. Replace every `<...>` before you run a block.
"""

def export_block(code, extra=""):
    return f"""```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
{extra}```"""

def import_block(code, name, note=""):
    return f"""Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \\
  --task-code {code} --task-name "{name}" \\
  --zip-file "<RUN>/payload/new.zip" \\
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId; it is the only key to the full log. FSCR may print `StatusCode: (unknown)`; that is normal.{note}"""

def export_after(code):
    return f"""```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```"""

def front(t):
    return f'''---
skill_id: "gosaas.gap-fills.project-financial-management.{t['folder']}"
name: "{t['tname']} (GoSaaS gap fill)"
description: "{t['desc']} New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 7 (AB), {DATE}. Written and tested live on one test environment. NOT official FSCR."
task_code: "{t['code']}"
task_name: "{t['tname']}"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "{VER}"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs); one CSV import that adds one new record. Plan as if it stays (this skill never deletes)."
---

# {t['tname']} (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test ({DATE}) · **GUESS** = judgment, not tested.
'''

# ---------------------------------------------------------------- task specs
ADR = dict(
    files="`XLA_ADR_RULE.csv` (the rule: SegmentRuleCode, SegmentRuleTypeCode, Name, EnabledFlag, FlexfieldAssignModeCode, StructureInstanceCode ...), `XLA_ADR_RULE_DETAIL.csv` (what the rule returns: one row per value), `XLA_ADR_RULE_TRANSLATION.csv` and `XLA_ADR_RULE_COND.csv` (conditions)",
)

def adr(folder, code, tname, app, appname, src, newcode, pid, ex_before, notes, tries):
    what = (f"An account rule (accounting derivation rule, Subledger Accounting) decides which account a subledger line gets. The project-costing task **{tname}** exports and loads these rules for the subledger applications of the environment "
            f"(VERIFIED: the export of all four project account-rule tasks holds the same rule files and the rules of every application, not only {appname}). This skill adds ONE **new** account rule for the **{appname}** application by copying a simple working rule of that application under a new code. The new rule is **disabled** (`EnabledFlag N`) and used by no rule set, so it changes nobody's accounting.")
    return dict(folder=folder, code=code, tname=tname, kind="adr", app=app, appname=appname, src=src, newcode=newcode, pid=pid, what=what,
                desc=f"Add ONE new, disabled account rule for the {appname} application through FSCR's setup-task CSV export and import (copy of a simple working rule), then prove it with a second export.",
                ex_before=ex_before, notes=notes, tries=tries, status="tested", own=f"GAPFILL_AB_PF17_{newcode}",
                route="FSM CSV (XLA_ADR_RULE + DETAIL + TRANSLATION), round trip: copy of one working rule under a new code; read-back by second export",
                depends_on="an existing enabled account rule of the application with exactly one detail row and no condition rows (to copy)")

T = []
T.append(adr("update-payables-account-rules", "PJC_UPDATE_PAYABLES_ACCOUNT_RULES", "Update Payables Account Rules", "AP", "Payables", "AAEXP_ACC", "AP1", "100004744542036",
             "25 rules at the first run (17 AP, 5 PO, 2 CJM, 1 CST); later runs list more, so expect at least 25", "Batch 17. First try passed. Built with clone_record_package.py from AB's own export of this task.", ""))
T.append(adr("manage-purchasing-account-rules", "PJC_MANAGE_PURCHASING_ACCOUNT_RULES", "Manage Purchasing Account Rules", "PO", "Purchasing", "GO_PR_CHARGE", "PO1", "100004743574186",
             "25 rules at the first run (17 AP, 5 PO, 2 CJM, 1 CST); later runs list more, so expect at least 25", "Batch 17. First import attempt failed before any process started (HTTP 400): the ZIP had been built from the export of the Payables sister task. Rebuilt from this task's own export: passed (ProcessId 100004743574186).", "HTTP 400 on the first attempt (ZIP built from a sister task export), nothing created"))
T.append(adr("update-receiving-account-rules", "PJC_UPDATE_RECEIVING_ACCOUNT_RULES", "Update Receiving Account Rules", "PO", "Receiving (purchasing receipts)", "AG_PO_ACCRUAL", "RC1", "100004743573249",
             "25 rules at the first run (17 AP, 5 PO, 2 CJM, 1 CST); later runs list more, so expect at least 25", "Batch 17. No rule of the export belongs to a separate receiving application; the rule was copied from the Purchasing (PO) application (GUESS: receipt accounting uses PO rules). First import attempt HTTP 400 (ZIP built from a sister task export), then passed.", "HTTP 400 on the first attempt (ZIP built from a sister task export), nothing created"))
T.append(adr("update-inventory-account-rules", "PJC_UPDATE_INVENTORY_ACCOUNT_RULES", "Update Inventory Account Rules", "CST", "Cost Management (inventory)", "INV_0087", "CS1", "100004744542126",
             "25 rules at the first run (17 AP, 5 PO, 2 CJM, 1 CST); later runs list more, so expect at least 25", "Batch 17. Copied from the only CST rule of the export (inventory valuation). First import attempt HTTP 400 (ZIP built from a sister task export), then passed.", "HTTP 400 on the first attempt (ZIP built from a sister task export), nothing created"))

T.append(dict(folder="manage-milestones", code="PJT_MANAGE_MILESTONES", tname="Manage Milestones", kind="lookup", status="tested", pid="100004743575323", own="GAPFILL_AB_PF17_MS1",
              desc="Add ONE new code to the Requirement Milestone lookup type through FSCR's setup-task CSV export and import, then prove it with REST and a second export.",
              what="Milestones in Project Execution (for requirements) are the codes of the lookup type `PJT_REQMT_MILESTONE` (Requirement Milestone, extensible, VERIFIED). This skill adds ONE **new** code with your PREFIX. The type row is sent unchanged (REST copy) because a code row is processed only with its parent row in the same ZIP.",
              route="FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE), type row copied unchanged from REST, new code row; read-back by REST and second export",
              depends_on="lookup type PJT_REQMT_MILESTONE (exists, extensible)", notes="Batch 17. Same recipe as the other standard-lookup tasks of this module. Export empty before (0 rows), REST showed 0 codes.", tries=""))
T.append(dict(folder="manage-labor-costing-rules", code="PJF_MANAGE_LABOR_COSTING_RULES", tname="Manage Labor Costing Rules", kind="labor", status="tested", pid="100004743574260", own="GAPFILL_AB_PF18_LC2",
              desc="Add ONE new labor costing rule (rows written in full, costing method read live by REST) through FSCR's setup-task CSV export and import, then prove it with a second export.",
              what="A labor costing rule (compensation rule set) says how labor cost is calculated for project costing: by rates or by an extension. This skill adds ONE **new** rule with costing method `LABOR_RATES` (no overtime rows). A rule that nothing uses changes nobody's costing.",
              route="FSM CSV (PJF_LABOR_COSTING_RULE, rows written in full; the two overtime files stay header only); read-back by second export",
              depends_on="lookup PJF_LABOR_COSTING_METHOD (codes read live)", notes="Batch 18. Try 1 (CostingMethod only) was refused: 'You must provide a value for the CostingMethod attribute' (ProcessId 100004744542397); try 2 passed with the lookup columns LookupType, LookupCode, Meaning also filled.", tries="try 1 refused (nothing created)"))
T.append(dict(folder="manage-project-descriptive-flexfields", code="ORA_PJT_MANAGE_PROJECT_DESCR_FLEX", tname="Manage Project Descriptive Flexfields", kind="dff", status="tested", pid="100004743575505", own="GAPFILL_AB_PF18_CTX1",
              dff="PJF_PROJECTS_DESC_FLEX", dffname="Project descriptive flexfield (PJF_PROJECTS_DESC_FLEX)", col="ATTRIBUTE20", ctxn="CTX1",
              desc="Add ONE new, disabled context with one text segment to the Project descriptive flexfield through FSCR's setup-task CSV export and import, then prove it with a second export.",
              what="The project descriptive flexfield `PJF_PROJECTS_DESC_FLEX` holds extra fields on projects. This skill adds ONE **new** context (disabled, so no screen shows it) with ONE text segment, using GoSaaS's `dff_context_package.py`. The flexfield's own row is sent unchanged (a child row is processed only with its parent in the same ZIP).",
              route="FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment), built with dff_context_package.py; read-back by second export",
              depends_on="a character value set (Text 150, read live) and a free ATTRIBUTE column", notes="Batch 18. Passed first try. A context uses a column only inside itself; the helper refuses a column used by a global segment.", tries=""))
T.append(dict(folder="manage-project-foundation-descriptive-flexfields", code="PJF_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS", tname="Manage Project Foundation Descriptive Flexfields", kind="dff", status="tested", pid="100004744543006", own="GAPFILL_AB_PF18_CTX2",
              dff="PJF_TASK_STRUCTURE_DFF", dffname="Task structure descriptive flexfield (PJF_TASK_STRUCTURE_DFF)", col="ATTRIBUTE1", ctxn="CTX2",
              desc="Add ONE new, disabled context with one text segment to the Task Structure descriptive flexfield through FSCR's setup-task CSV export and import, then prove it with a second export.",
              what="This task covers the Project Foundation descriptive flexfields: the project flexfield `PJF_PROJECTS_DESC_FLEX` and the task structure flexfield `PJF_TASK_STRUCTURE_DFF` (both VERIFIED in the export). This skill adds ONE **new** disabled context with ONE text segment to the **task structure** flexfield (it has no contexts of its own yet), so it does not clash with the sister task Manage Project Descriptive Flexfields, which uses the project flexfield. The flexfield's own row is sent unchanged.",
              route="FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment), built with dff_context_package.py; read-back by second export",
              depends_on="a character value set (Text 150, read live) and a free ATTRIBUTE column", notes="Batch 18. Passed first try. The export of this task also lists the project flexfield contexts, so a context added by the sister task shows up as an extra added row between the before and after export (expected).", tries=""))
T.append(dict(folder="manage-invoice-formats", code="PJB_MANAGE_INVOICE_FORMATS", tname="Manage Invoice Formats", kind="invfmt", status="failed", pid="100004743571887; 100004743573292; 100004744542303; 100004743573322", own="(none: all 4 tries refused)",
              desc="Add ONE new invoice format through FSCR's setup-task CSV export and import (rows written in full). NOT WORKING YET: needs one screen-made example (see Next step).",
              what="An invoice format says how invoice lines are grouped and printed (types EVENTS, INVOICES, LABOR, NON LABOR). The export is empty on a clean environment, so the rows must be written in full. **This skill does not complete yet**: four tries were refused, the cause is written below.",
              route="FSM CSV (PJB_INVOICE_FORMAT + PJB_INVOICE_FORMAT_DETAIL), rows written in full; no REST resource found",
              depends_on="a valid grouping option (InvoiceGroupName) and the column names of the detail rows (unreadable: no REST, empty export)",
              notes="Batch 18. FAILED after 4 tries (all refused, nothing created). Cause: Oracle needs a valid InvoiceGroupName and a valid detail row, and neither can be read: the export is empty, there is no REST resource, no lookup holds the group names (search of lookups PJB_*GROUP*/GRP* found none). Tries: (1) LABOR without a group: PJB_INV_FMT_GRP_MND 'A valid grouping option is required' (100004743571887); (2) type INVOICES without a group: same error (100004743573292); (3) LABOR with InvoiceGroupName 'Contract Line Project/Task, Person' (name from an Oracle community post): the group was ACCEPTED, new error 'You must enter a valid detail record for the selected invoice format' (100004744542303); (4) same plus one detail row (StartPosition 1, EndPosition 30, Text): JBO-29000 / JBO-25009 Java exception (100004743573322), most likely because the detail row names no InvoiceGroupColumnName. Next step: make ONE invoice format on the Oracle page (Manage Invoice Formats), export the task, and copy its group and detail row values into a new PREFIX row (round trip).",
              tries="four tries refused"))
T.append(dict(folder="manage-capitalized-interest-rate-schedules", code="PJC_MANAGE_CAPITALIZED_INTEREST_RATE_SCHEDULES", tname="Manage Capitalized Interest Rate Schedules", kind="capint", status="failed", pid="100004743571915; 100004743574384; 100004743574410", own="(none: all 3 tries refused)",
              desc="Add ONE new capitalized interest rate schedule through FSCR's setup-task CSV export and import (rows written in full). NOT WORKING YET: needs an active organization hierarchy (see Next step).",
              what="A capitalized interest rate schedule holds the interest rates (multipliers) used to capitalize interest on projects. It must point to an organization hierarchy (a tree). **This skill does not complete yet**: three tries were refused, the cause is written below.",
              route="FSM CSV (PJC_CAPINT_RATE_SCHEDULE + VERSION + MULTIPLIER), rows written in full; no REST resource found",
              depends_on="an ACTIVE organization hierarchy tree (tree structure, tree code, tree version name)",
              notes="Batch 18. FAILED after 3 tries (all refused, nothing created). Cause (proven by the same error three times): JBO-PJC PJC_IRS_INVALID_ORG_HIERARCHY (PJC-2220866) 'The organization hierarchy is invalid for the interest rate schedule because it either doesn't exist or isn't available for use.' Tries: (1) no tree columns (100004743571915); (2) the only ACTIVE tree of the environment, a department tree (PER_DEPT_TREE_STRUCTURE) (100004743574384); (3) the organization tree structure PER_ORG_TREE_STRUCTURE with its only tree, whose only version is in status DRAFT (100004743574410). The tree export (FND_MANAGE_TREES_AND_TREE_VERSIONS) shows no ACTIVE organization hierarchy. Next step: have an organization hierarchy tree with an ACTIVE version created or activated by the owner (skill manage-trees-and-tree-versions in common-features; activating the existing draft tree changes shared data, so it needs the owner's OK), then retry with its tree structure code, tree code and version name in the schedule row.",
              tries="three tries refused"))

# ---------------------------------------------------------------- bodies
def body(t):
    k = t["kind"]; code = t["code"]; name = t["tname"]
    out = [front(t), "## What it is and when to use\n" + t["what"] + "\nDo not use it to change, end-date or delete an existing record: a row with an existing key would update it.\n"]
    if k == "adr":
        out.append(PH.format(extra=f"NAME     = the new rule code: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (names of 24 characters VERIFIED)\nAPP      = {t['app']} (the ApplicationShortName of the rule to copy)\nSOURCE   = the code of ONE simple working rule of that application (Step 2)"))
        out += [SHELL, SIGNIN]
        out.append("## Prerequisites\n1. **A simple working rule of application `%s`** in the export to copy (SOURCE): enabled, `SegmentRuleTypeCode C`, exactly one row in `XLA_ADR_RULE_DETAIL.csv` and no row in `XLA_ADR_RULE_COND.csv`. Step 2 lists them. If the export has none for this application, STOP (GUESS: then copy a rule of another application of the export, the helper does not care).\nNothing else (VERIFIED).\n" % t["app"])
        out.append("## Step 1. Read-only export\n" + export_block(code))
        out.append(f"""Expect `ZIP written` and these files (VERIFIED): `{ADR['files'].split('`')[1]}`, `XLA_ADR_RULE_DETAIL.csv`, `XLA_ADR_RULE_TRANSLATION.csv`, `XLA_ADR_RULE_COND.csv`. VERIFIED counts at our test: {t['ex_before']} on the first run.
""")
        out.append(f"""## Step 2. Choose SOURCE (read only)
```bash
export PYTHONUTF8=1
<PY> -I - "<RUN>/export_before/unz" "{t['app']}" <<'PYEOF'
import csv, sys
d, app = sys.argv[1], sys.argv[2]
rd = lambda n: list(csv.DictReader(open(d + '/' + n, encoding='utf-8-sig')))
R = rd('XLA_ADR_RULE.csv'); D = rd('XLA_ADR_RULE_DETAIL.csv'); C = rd('XLA_ADR_RULE_COND.csv')
cond = {{x['XLA_ADR_RULE.SegmentRuleCode'] for x in C}}
nd = {{}}
for x in D: nd[x['XLA_ADR_RULE.SegmentRuleCode']] = nd.get(x['XLA_ADR_RULE.SegmentRuleCode'], 0) + 1
for r in R:
    if r['ApplicationShortName'] == app:
        ok = r['SegmentRuleTypeCode'] == 'C' and r['EnabledFlag'] == 'Y' and nd.get(r['SegmentRuleCode']) == 1 and r['SegmentRuleCode'] not in cond
        print(('OK    ' if ok else 'no    '), r['SegmentRuleCode'], r['SegmentRuleTypeCode'], r['EnabledFlag'], nd.get(r['SegmentRuleCode']))
PYEOF
```
Pick one line that starts with `OK` as SOURCE: if `{t['src']}` (the VERIFIED worked example) is listed with `OK`, use it, otherwise any other `OK` line. Check that NAME is free: `grep -c "<NAME>" "<RUN>/export_before/unz/XLA_ADR_RULE.csv"` must print 0.
""")
        out.append(f"""## Step 3. Build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/clone_record_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix "<PREFIX>" \\
  --top XLA_ADR_RULE.csv --key SegmentRuleCode --source <SOURCE> --new <NAME> \\
  --set "XLA_ADR_RULE.csv:EnabledFlag=N" --set "*:Name=<NAME>" --set "*:Description=GoSaaS gap fill test rule" \\
  --max-len 30 --audit-from-metadata
```
Expect (VERIFIED) `XLA_ADR_RULE.csv: 1 row(s)`, `XLA_ADR_RULE_COND.csv: 0 row(s)`, `XLA_ADR_RULE_DETAIL.csv: 1 row(s)`, `XLA_ADR_RULE_TRANSLATION.csv: 1 row(s)` and the ZIP path. The package holds only the new rows; the metadata XML is copied unchanged. `--audit-from-metadata` fills the audit columns with the export's submitter (never printed). The rule is disabled (`EnabledFlag N`) so no rule set can use it.
""")
        out.append("## Step 4. Import\n" + import_block(code, name, f"\nSuccess (VERIFIED): `Business object: Subledger Account Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Subledger Account Rule Detail. Status: Completed successfully`, `Total Objects Succeeded: 2`, `IMPORT: PASS`."))
        out.append("## Step 5. Read back (second export compared with the first)\nRun this step also when the import failed: it proves whether anything changed.\n" + export_after(code) + f"""
```bash
export PYTHONUTF8=1
S="<GAPS>/project-financial-management/scripts"
<PY> -I "$S/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key XLA_ADR_RULE.csv=SegmentRuleCode | grep -v "^   added:"
<PY> -I "$S/row_check.py" "<RUN>/export_after/unz/XLA_ADR_RULE.csv" SegmentRuleCode "<NAME>" "EnabledFlag=N"
```
PASS = `removed 0, changed 0` on every file, `added 1` on `XLA_ADR_RULE.csv`, `XLA_ADR_RULE_DETAIL.csv` and `XLA_ADR_RULE_TRANSLATION.csv` (and 0 on the condition file), `RESULT: PASS`, and `row_check.py` ends with `CHECK: PASS` (VERIFIED). If someone else imported a rule between your two exports, extra `added` rows are normal; your own NAME must be there.
""")
        out.append(f"""## Rules and limits
1. New records only; never send an existing rule code and never import a full export.
2. Copy only a rule that has no conditions (the helper copies conditions only when they point at the top rule's key; a rule with conditions is GUESS).
3. The test rule stays (no delete). It is disabled and unused: it changes nobody's accounting.
4. The four project account-rule tasks (Payables, Purchasing, Receiving, Inventory) export the **same** package and scope; run their tests one after the other, never in parallel.
5. Tested on one environment, release 11.13.26.10.0, on {DATE} (VERIFIED).

## Worked example (VERIFIED, {DATE}). Do not reuse this name.
| Step | Result |
|---|---|
| Export before | the four CSV files above; {t['ex_before']} |
| New record | `{t['own']}` copied from `{t['src']}` (application {t['app']}), disabled |
| Import | ProcessId {t['pid']}: 1 rule row processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added (rule, detail, translation), removed 0, changed 0: RESULT: PASS; CHECK: PASS |
""")
    elif k == "lookup":
        out.append(PH.format(extra="CODE     = the new lookup code: PREFIX + short name, upper case letters, digits and _ (at most 30 characters; GUESS)\nMEANING  = the code's display name, not used by another code of the type (at most 80 characters; GUESS)\nDESC     = a short neutral description, e.g. GoSaaS gap fill test milestone"))
        out += [SHELL, SIGNIN]
        out.append("## Prerequisites\n1. **The lookup type `PJT_REQMT_MILESTONE`** (VERIFIED: exists, `CustomizationLevel U` = users may add codes). Step 2 reads it live.\nNothing else (VERIFIED).\n")
        out.append("## Step 1. Read-only export\n" + export_block(code) + "\nExpect `ZIP written` and these files (VERIFIED): `FND_APP_STANDARD_LOOKUP.csv`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv` (header only, 0 rows, when nobody has ever added a code by import; after a first import, by you or by an earlier run of this skill, the type file holds the type row and the code file lists **all** codes of the type, as in the 'Counts grow' note above).\n")
        out.append(f"""## Step 2. Read the type and ALL its codes by REST (read only), then build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
P="/fscmRestApi/resources/11.13.18.05/standardLookups/PJT_REQMT_MILESTONE"
<PY> -B "$H" "<FSCR>" "$P" --query onlyData=true --no-open-browser --output "<RUN>/type_before.json" > "<RUN>/rest1.out" 2>&1; echo "rc=$?"
<PY> -B "$H" "<FSCR>" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "<RUN>/codes_before.json" > "<RUN>/rest2.out" 2>&1; echo "rc=$?"
S="<GAPS>/project-financial-management/scripts"
TYPEROW=$(<PY> -I "$S/lookup_type_row.py" "<RUN>/type_before.json" --codes-json "<RUN>/codes_before.json" --kind standard --new-code <CODE> --new-meaning "<MEANING>") && \\
<PY> -I "$S/build_csv_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix "<PREFIX>" \\
  --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode \\
  --row "$TYPEROW" \\
  --row "ORA_FND_APP_STANDARD_LOOKUP_CODE.csv|FND_APP_STANDARD_LOOKUP.LookupType=PJT_REQMT_MILESTONE|LookupCode=<CODE>|Meaning=<MEANING>|Description=<DESC>|EnabledFlag=Y"
```
- Both `rc=0` = the reads worked. Read the codes with `child/lookupCodes` and `limit=500`, never with `expand=lookupCodes` (only the first 25 codes).
- `lookup_type_row.py` copies the type row **unchanged** from REST and STOPS if the type is not extensible, the code list is incomplete, CODE exists or MEANING is used. The type row must be in the ZIP (VERIFIED).
- Expect `FND_APP_STANDARD_LOOKUP.csv: 1 row(s)`, `ORA_FND_APP_STANDARD_LOOKUP_CODE.csv: 1 row(s)` and the ZIP path (VERIFIED). Leave dates, `DisplaySequence`, `Tag` and audit columns empty.
""")
        out.append("## Step 3. Import\n" + import_block(code, name, "\nSuccess (VERIFIED): `Business object: Application Standard Lookup. Status: Completed successfully`, `A total of 2 rows were processed. 0 rows of them failed` (type row + code row), `IMPORT: PASS`."))
        out.append("## Step 4. Read back (REST, then a second export)\n```bash\nexport PYTHONUTF8=1 MSYS_NO_PATHCONV=1\nH=\"<GAPS>/common-features/scripts/rest_call.py\"\n<PY> -B \"$H\" \"<FSCR>\" /fscmRestApi/resources/11.13.18.05/standardLookups/PJT_REQMT_MILESTONE/child/lookupCodes --query onlyData=true --query limit=500 --no-open-browser --output \"<RUN>/codes_after.json\" > \"<RUN>/rest3.out\" 2>&1\n<PY> -I -c \"import json,sys; c=json.load(open(sys.argv[1]))['items']; print('codes', len(c)); [print(x['LookupCode'], '|', x['Meaning'], '|', x['EnabledFlag']) for x in c if x['LookupCode']==sys.argv[2]]\" \"<RUN>/codes_after.json\" \"<CODE>\"\n```\nThen the second export and the compare:\n" + export_after(code) + f"""
```bash
export PYTHONUTF8=1
S="<GAPS>/project-financial-management/scripts"
<PY> -I "$S/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode | grep -v "^   added:"
<PY> -I "$S/row_check.py" "<RUN>/export_after/unz/ORA_FND_APP_STANDARD_LOOKUP_CODE.csv" LookupCode "<CODE>" "EnabledFlag=Y"
```
PASS = REST prints your CODE with `Y`, the compare shows `added 1` on the code file and `added 0` on the type file (the type row is unchanged), `removed 0, changed 0`, `RESULT: PASS`, and `CHECK: PASS` (VERIFIED).

## Rules and limits
1. New codes only; never send an existing code. The type row goes in unchanged.
2. The test code stays (no delete). A new milestone code that no requirement uses changes nobody's work.
3. Tested on one environment, release 11.13.26.10.0, on {DATE} (VERIFIED).

## Worked example (VERIFIED, {DATE}). Do not reuse this name.
| Step | Result |
|---|---|
| Export before | both CSV files header only (0 rows); REST: 0 codes (a later run already sees the earlier codes) |
| New record | `{t['own']}` (Y) |
| Import | ProcessId {t['pid']}: 2 rows processed, 0 failed; IMPORT: PASS |
| Read back | REST lists the code; export after: added 1 + 1, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
""")
    elif k == "labor":
        out.append(PH.format(extra="NAME     = the new rule set name: PREFIX + short name, upper case letters, digits and _ ; at most 30 characters (GUESS; 19 characters VERIFIED)\nSTART    = a start date in the export's format, e.g. 2026/01/01\nMETHOD   = a costing method code (lookup PJF_LABOR_COSTING_METHOD), e.g. LABOR_RATES"))
        out += [SHELL, SIGNIN]
        out.append("## Prerequisites\n1. **A costing method code** (`CostingMethod`, lookup `PJF_LABOR_COSTING_METHOD`), read live in Step 2.\nNothing else (VERIFIED). Do not add overtime rows (they need expenditure types and payroll elements; GUESS).\n")
        out.append("## Step 1. Read-only export\n" + export_block(code, f"""<PY> -I -c "import sys,csv; c=[r['CompRuleSetName'] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[2] in c else 'free')" "<RUN>/export_before/unz/PJF_LABOR_COSTING_RULE.csv" "<NAME>"
""") + "\nExpect `ZIP written` and these files (VERIFIED): `PJF_LABOR_COSTING_RULE.csv` (CompRuleSetName, CostingMethod, StartDateActive, EndDateActive, Meaning, LookupType, LookupCode), `PJF_OVERTIME_EXPENDITURE_TYPE.csv` and `PJF_OVERTIME_PROCESSING.csv`; 0 rows on a clean environment, or one rule row per earlier run of this skill (the 'Counts grow' note above).\n")
        out.append("""## Step 2. Read the costing method codes (read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/PJF_LABOR_COSTING_METHOD/child/lookupCodes --query onlyData=true --query fields=LookupCode,Meaning,EnabledFlag --no-open-browser --output "<RUN>/lookup_method.json" > "<RUN>/rest1.out" 2>&1
<PY> -I -c "import json,sys; [print(i['LookupCode'], '=', i['Meaning'], i['EnabledFlag']) for i in json.load(open(sys.argv[1]))['items']]" "<RUN>/lookup_method.json"
```
VERIFIED codes: `LABOR_COST_EXTN` = Extension and `LABOR_RATES` = Rates, both enabled. Use an enabled code; remember its MEANING (`Rates`).
""")
        out.append("""## Step 3. Build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \\
  --prefix "<PREFIX>" --key PJF_LABOR_COSTING_RULE.csv=CompRuleSetName \\
  --row "PJF_LABOR_COSTING_RULE.csv|CompRuleSetName=<NAME>|CostingMethod=<METHOD>|StartDateActive=<START>|LookupType=PJF_LABOR_COSTING_METHOD|LookupCode=<METHOD>|Meaning=<MEANING>"
```
Expect `PJF_LABOR_COSTING_RULE.csv: 1 row(s)` and the ZIP path (VERIFIED). **Fill `LookupType`, `LookupCode` and `Meaning` too**: with only `CostingMethod` filled Oracle refuses with `You must provide a value for the CostingMethod attribute` (VERIFIED, ProcessId 100004744542397).
""")
        out.append("## Step 4. Import\n" + import_block(code, name, "\nSuccess (VERIFIED): `Business object: Project Labor Costing Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, the two overtime objects completed successfully, `Total Objects Succeeded: 3`, `IMPORT: PASS`."))
        out.append("## Step 5. Read back (second export compared with the first)\nRun this step also when the import failed.\n" + export_after(code) + f"""
```bash
export PYTHONUTF8=1
S="<GAPS>/project-financial-management/scripts"
<PY> -I "$S/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key PJF_LABOR_COSTING_RULE.csv=CompRuleSetName | grep -v "^   added:"
<PY> -I "$S/row_check.py" "<RUN>/export_after/unz/PJF_LABOR_COSTING_RULE.csv" CompRuleSetName "<NAME>" "CostingMethod=<METHOD>"
```
PASS = `added 1` on `PJF_LABOR_COSTING_RULE.csv`, `removed 0, changed 0` everywhere, `RESULT: PASS`, `CHECK: PASS` (VERIFIED).

## Rules and limits
1. New rule sets only; never send an existing name.
2. The test rule stays (no delete). A rule set no project type or person uses changes nobody's costing.
3. Tested on one environment, release 11.13.26.10.0, on {DATE} (VERIFIED).

## Worked example (VERIFIED, {DATE}). Do not reuse this name.
| Step | Result |
|---|---|
| Export before | the three CSV files, 0 rows each |
| Try 1 | `GAPFILL_AB_PF18_LC1` with only CostingMethod: refused, ProcessId 100004744542397, nothing created |
| New record | `{t['own']}`, method LABOR_RATES |
| Import | ProcessId {t['pid']}: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | one rule row added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
""")
    elif k == "dff":
        out.append(PH.format(extra=f"DFF      = {t['dff']} (the flexfield code; VERIFIED in the export)\nCTX      = the new context code: PREFIX + short name, upper case letters, digits and _\nSEG      = the new segment code: PREFIX + short name\nCOL      = a free ATTRIBUTE column of the flexfield, e.g. {t['col']} (the helper refuses one used by a global segment)\nVS       = an existing character value set, e.g. Text 150 (read live in Step 2)"))
        out += [SHELL, SIGNIN]
        out.append(f"## Prerequisites\n1. **The flexfield** `{t['dff']}` in the export (VERIFIED).\n2. **A character value set** (Step 2 checks `Text 150`).\nNothing else (VERIFIED).\n")
        out.append("## Step 1. Read-only export\n" + export_block(code) + f"\nExpect `ZIP written`, the flexfield row(s) in `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` and the context, segment and global segment files (VERIFIED). The context rows are in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv` and the segment rows of the contexts are in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv` (the file `..._CONTEXT_SEGMENT.csv` is something else and stays unchanged; VERIFIED). Check that CTX and SEG are not already used: `grep -c '<CTX>' \"<RUN>/export_before/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv\"`, and the same with `<SEG>` on the SEGMENT file, must print 0. COL is checked by the helper in Step 3 (it refuses a column used by a global segment).\n")
        out.append("""## Step 2. Check the value set (read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/valueSets --query onlyData=true --query "q=ValueSetCode='Text 150'" --query fields=ValueSetCode,ValueDataType --no-open-browser --output "<RUN>/vs.json" > "<RUN>/rest1.out" 2>&1
<PY> -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('value set found' if d['count'] else 'NOT FOUND: pick another character value set from the export segment rows')" "<RUN>/vs.json"
```
VERIFIED: `Text 150` exists (VARCHAR2).
""")
        out.append(f"""## Step 3. Build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/dff_context_package.py" \\
  --export-dir "<RUN>/export_before/unz" --dff {t['dff']} --prefix "<PREFIX>" \\
  --context <CTX> --segment <SEG> --column <COL> --value-set "<VS>" --enabled N \\
  --out-dir "<RUN>/payload" --zip-name new.zip
```
Expect (VERIFIED) `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 1 rows (parent, unchanged)`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv: 1 rows`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv: 1 rows` and the ZIP path (`<RUN>/payload/new.zip`). The context is disabled (`--enabled N`), so no screen shows it.
""")
        out.append("## Step 4. Import\n" + import_block(code, name, "\nSuccess (VERIFIED): `Business object: Application Descriptive Flexfield. Status: Completed successfully`, `A total of 3 rows were processed. 0 rows of them failed`, `IMPORT: PASS`."))
        out.append("## Step 5. Read back (second export compared with the first)\nRun this step also when the import failed.\n" + export_after(code) + f"""
```bash
export PYTHONUTF8=1
S="<GAPS>/project-financial-management/scripts"
<PY> -I "$S/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=ContextCode | grep -v "^   added:"
<PY> -I "$S/row_check.py" "<RUN>/export_after/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv" ContextCode "<CTX>" "EnabledFlag=N"
```
PASS = `added 1` on the context file and on the segment file, `removed 0, changed 0` everywhere, `RESULT: PASS`, `CHECK: PASS` (VERIFIED). If another person added a context to the same package between your two exports, extra `added` rows are normal; your own CTX must be there.

## Rules and limits
1. New contexts only; never send an existing context code. The flexfield row goes in unchanged (read from the export).
2. The test context stays (no delete); it is disabled and used on no page. A column is used only inside the context, but the helper refuses columns used by global segments.
3. This skill adds a context to flexfield `{t['dff']}`. The sister task covers the other flexfield of the Project Foundation family; run their tests one after the other.
4. Tested on one environment, release 11.13.26.10.0, on {DATE} (VERIFIED, one text segment).

## Worked example (VERIFIED, {DATE}). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | flexfield rows, contexts and segments as listed (counts depend on earlier work) |
| New record | context `{t['own']}` (disabled) with one text segment on `{t['col']}`, value set Text 150, flexfield `{t['dff']}` |
| Import | ProcessId {t['pid']}: 3 rows processed, 0 failed; IMPORT: PASS |
| Export after | context and segment added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
""")
    elif k == "invfmt":
        out.append(PH.format(extra="NAME     = the new format name: PREFIX + short name, at most 30 characters\nSTART    = a start date, e.g. 2026/01/01"))
        out += [SHELL, SIGNIN]
        out.append("## Prerequisites\n1. **A valid grouping option** (`InvoiceGroupName`). Not readable by REST or lookup (VERIFIED: no REST resource, no lookup). One value was ACCEPTED by Oracle: `Contract Line Project/Task, Person` for type `LABOR` (VERIFIED, try 3); it comes from an Oracle community post, so other environments may use other names (GUESS).\n2. **A valid detail row** and its column names (`InvoiceGroupColumnName`): unknown (see Next step).\n")
        out.append("## Step 1. Read-only export\n" + export_block(code) + "\nVERIFIED files: `PJB_INVOICE_FORMAT.csv` (Name, InvoiceFormatType, StartDateActive, EndDateActive, CustomerInvoiceFlag, InternalInvoiceFlag, FixedFormatFlag, InvoiceGroupName) and `PJB_INVOICE_FORMAT_DETAIL.csv` (StartPosition, EndPosition, InvoiceGroupColumnName, Text, RightJustifyFlag, ExcludeFlag); 0 rows on a clean environment. Type codes (lookup `PJB_INVOICE_FORMAT_TYPE`, VERIFIED): EVENTS, INVOICES, LABOR, NON LABOR.\n")
        out.append("""## Step 2. Build the package (this is where the tries stopped)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix "<PREFIX>" \\
  --key PJB_INVOICE_FORMAT.csv=Name \\
  --row "PJB_INVOICE_FORMAT.csv|Name=<NAME>|InvoiceFormatType=LABOR|StartDateActive=<START>|CustomerInvoiceFlag=Y|InternalInvoiceFlag=N|FixedFormatFlag=N|InvoiceGroupName=<GROUP>" \\
  --row "PJB_INVOICE_FORMAT_DETAIL.csv|PJB_INVOICE_FORMAT.Name=<NAME>|StartPosition=1|EndPosition=30|Text=<TEXT>|RightJustifyFlag=N|ExcludeFlag=N"
```
Then import (Step 3) and read back by a second export (Step 4), exactly as in the sister skills of this module (`manage-billing-cycles` shows the pattern). **VERIFIED outcomes of the tries**, all refused with nothing created:
| Try | Row | Oracle answer | ProcessId |
|---|---|---|---|
| 1 | LABOR, no group | `PJB_INV_FMT_GRP_MND: A valid grouping option is required` | 100004743571887 |
| 2 | INVOICES, no group | same | 100004743573292 |
| 3 | LABOR + group `Contract Line Project/Task, Person` | group accepted; `You must enter a valid detail record for the selected invoice format` | 100004744542303 |
| 4 | try 3 + one detail row (positions 1 to 30, Text) | `JBO-29000` / `JBO-25009` Java exception (GUESS: the detail row lacks a valid `InvoiceGroupColumnName`) | 100004743573322 |
""")
        out.append("## Step 3 and 4. Import and read back\nUse the import block of `manage-billing-cycles` with `--task-code PJB_MANAGE_INVOICE_FORMATS --task-name \"Manage Invoice Formats\"`, then a second export, `compare_exports.py --key PJB_INVOICE_FORMAT.csv=Name` and `row_check.py` (not tested: no try passed).\n")
        out.append(f"""## Next step (what would finish this task)
Make ONE invoice format on the Oracle page (Setup and Maintenance > Manage Invoice Formats, any grouping option, one detail line), export this task (`--data`), and copy the group and detail row values of that record into a new PREFIX row (round trip: copy the row, change only the name). That gives the valid `InvoiceGroupName` and `InvoiceGroupColumnName` values. Then update this skill and test it.

## Rules and limits
1. New records only. 2. Nothing was created by the four tries (each refused; nothing changed). 3. Status {t['status']}, release 11.13.26.10.0, {DATE}.
""")
    elif k == "capint":
        out.append(PH.format(extra="NAME     = the new schedule name: PREFIX + short name, at most 30 characters\nSTART    = a start date, e.g. 2026/01/01\nTREE     = an ACTIVE organization hierarchy: tree structure code, tree code and tree version name"))
        out += [SHELL, SIGNIN]
        out.append("## Prerequisites\n1. **An ACTIVE organization hierarchy** for the schedule (`OrgTreeStructureCode`, `OrgTreeCode`, `TreeVersionName`). Without one Oracle answers `PJC_IRS_INVALID_ORG_HIERARCHY` (VERIFIED, three times). Read the trees with the Manage Trees and Tree Versions export (`FND_MANAGE_TREES_AND_TREE_VERSIONS`, read only) and look at the status of each version (VERIFIED on our test: the only organization tree is DRAFT; the only ACTIVE tree is a department tree, refused).\n")
        out.append("## Step 1. Read-only export\n" + export_block(code) + "\nVERIFIED files: `PJC_CAPINT_RATE_SCHEDULE.csv` (RateSchName, Description, OrgTreeStructureCode, OrgTreeCode, StartDateActive, EndDateActive, TreeVersionName, Name), `PJC_CAPINT_RATE_SCHEDULE_VERSION.csv` (RateSchRevision ...) and `PJC_CAPINT_RATE_MULTIPLIER.csv` (RateName, OrganizationName, EffectiveStartDate, Multiplier ...); 0 rows on a clean environment.\n")
        out.append("""## Step 2. Build the package
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
<PY> -I "<GAPS>/project-financial-management/scripts/build_csv_package.py" \\
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix "<PREFIX>" \\
  --key PJC_CAPINT_RATE_SCHEDULE.csv=RateSchName \\
  --row "PJC_CAPINT_RATE_SCHEDULE.csv|RateSchName=<NAME>|Name=<NAME>|Description=GoSaaS gap fill test|StartDateActive=<START>|OrgTreeStructureCode=<TREE_STRUCTURE>|OrgTreeCode=<TREE_CODE>|TreeVersionName=<TREE_VERSION>"
```
VERIFIED: the builder runs and the ZIP imports; Oracle then refuses the schedule with the organization hierarchy error unless the tree is ACTIVE. Import with the block of `manage-billing-cycles` (`--task-code PJC_MANAGE_CAPITALIZED_INTEREST_RATE_SCHEDULES`), read back by a second export and `compare_exports.py --key PJC_CAPINT_RATE_SCHEDULE.csv=RateSchName` (not tested: no try passed). To read Oracle's message safely, print only the text between `Status details:` and `Review and report` of the process log (it holds the environment and user name elsewhere).

| Try | Tree used | ProcessId |
|---|---|---|
| 1 | none | 100004743571915 |
| 2 | department tree (the only ACTIVE tree) | 100004743574384 |
| 3 | organization tree, version DRAFT | 100004743574410 |
All three: `PJC_IRS_INVALID_ORG_HIERARCHY`. Nothing was created.
""")
        out.append(f"""## Next step (what would finish this task)
Have an organization hierarchy tree with an ACTIVE version available (owner's decision: activating the existing DRAFT organization tree changes shared data; or create a new tree with the `manage-trees-and-tree-versions` skill of Common Features and activate that). Then repeat Step 2 with its tree structure code, tree code and tree version name, import, read back, and update this skill.

## Rules and limits
1. New schedules only. 2. Nothing was created by the three tries. 3. Status {t['status']}, release 11.13.26.10.0, {DATE}.
""")
    return "\n".join(s if s.endswith("\n") else s + "\n" for s in out)

def status(t, fresh):
    f = fresh.get(t["folder"], {})
    fp = f.get("pass", "not run (task failed)" if t["status"] == "failed" else "pending")
    return f"""task_code: {t['code']}
task_name: {t['tname']}
module: Project Financial Management
status: {t['status']}
filled_by: AB
date: {DATE}
minutes_to_write: {t.get('w', 5)}
minutes_to_test: {t.get('t', 8)}
waiting_minutes: {t.get('wait', 6)}
fresh_claude_pass: {fp}
route: {t['route']}
depends_on: {t['depends_on']}
test_records: {t['own']} (ProcessId {t['pid']}){('; ' + f['records']) if f.get('records') else ''}
notes: {t['notes']}{(' Fresh test: ' + f['notes']) if f.get('notes') else ''}
"""

def changelog(t, fresh):
    f = fresh.get(t["folder"], {})
    s = [f"# Changelog: {t['tname']}", "", f"## v{VER} ({DATE}, AB, sitting 7)", f"- Skill written and tested live: {t['status']}.", f"- Own record: {t['own']} (ProcessId {t['pid']}).", f"- {t['notes']}"]
    if t.get("tries"): s.append(f"- Earlier tries: {t['tries']}.")
    if f: s.append(f"- Fresh test: {f.get('pass','')} Records: {f.get('records','')}. {f.get('notes','')}")
    return "\n".join(s) + "\n"

if __name__ == "__main__":
    fresh = {}
    if "--fresh" in sys.argv:
        fresh = json.load(open(sys.argv[sys.argv.index("--fresh") + 1], encoding="utf-8"))
    for t in T:
        d = MOD / t["folder"]; d.mkdir(exist_ok=True)
        (d / "SKILL.md").write_text(body(t), encoding="utf-8", newline="\n")
        (d / "STATUS.md").write_text(status(t, fresh), encoding="utf-8", newline="\n")
        (d / "CHANGELOG.md").write_text(changelog(t, fresh), encoding="utf-8", newline="\n")
        print("wrote", t["folder"])
