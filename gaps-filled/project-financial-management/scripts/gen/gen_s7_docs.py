"""Added by GoSaaS. Offline. Writes evidence (txt), BATCH_17/18_RESULT.md and the sitting 7 part of my_gaps for the 10 tasks of sitting 7.
Run after gen_s7_skills.py:  python -I gen_s7_docs.py
Evidence holds codes and ProcessIds only: no user names, server addresses or environment names.
"""
import csv, io, importlib.util, shutil
from pathlib import Path

MOD = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("g", MOD / "scripts" / "gen" / "gen_s7_skills.py")
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
DATE = g.DATE

FRESH = {  # folder: (batch, fresh result text, own result text, found text, minutes (write, test, wait))
 "update-payables-account-rules": ("17", "Fresh F: AP1F PASS (ProcessId 100004744543119, copied AAEXP_ACC; added 1/1/1, removed 0, changed 0). Wording fixes applied after it (counts, which rule to pick, grep for NAME). Fresh R after the fixes: AP1R PASS (ProcessId 100004743575939).",
   "Own: AP1 ProcessId 100004744542036, IMPORT PASS (2 objects). One export after the four own account-rule imports (shared package): XLA_ADR_RULE 25 -> 29 (added 4), DETAIL 25 -> 29, TRANSLATION 25 -> 29, COND 5 -> 5; removed 0, changed 0; RESULT PASS; row_check CHECK PASS for AP1, PO1, CS1, RC1.",
   "Export: XLA_ADR_RULE.csv 25, XLA_ADR_RULE_DETAIL.csv 25, XLA_ADR_RULE_TRANSLATION.csv 25, XLA_ADR_RULE_COND.csv 5 (applications AP 17, PO 5, CJM 2, CST 1).", (5, 8, 6)),
 "manage-purchasing-account-rules": ("17", "Fresh F: PO1F PASS (ProcessId 100004743575828, copied GO_PR_CHARGE; added 1/1/1, removed 0, changed 0).",
   "Own: PO1 ProcessId 100004743574186, IMPORT PASS. First attempt HTTP 400 (ZIP built from the Payables export); rebuilt from this task's export.",
   "Export: same four XLA_ADR files, 25 rules.", (4, 6, 5)),
 "update-receiving-account-rules": ("17", "Fresh F: RC1F PASS (ProcessId 100004744542952, copied AG_PO_ACCRUAL; added 1/1/1, removed 0, changed 0).",
   "Own: RC1 ProcessId 100004743573249, IMPORT PASS. First attempt HTTP 400 (ZIP built from the Payables export).",
   "Export: same four XLA_ADR files, 25 rules.", (4, 6, 5)),
 "update-inventory-account-rules": ("17", "Fresh F: CS1F PASS (ProcessId 100004743575917, copied an Inventory rule; added 1/1/1, removed 0, changed 0).",
   "Own: CS1 ProcessId 100004744542126, IMPORT PASS. First attempt HTTP 400 (ZIP built from the Payables export).",
   "Export: same four XLA_ADR files, 25 rules.", (4, 6, 5)),
 "manage-milestones": ("17", "Fresh F: MSF PASS (ProcessId 100004744543079). Wording fixes applied (PASS line, counts grow, DESC example). Fresh R: MSR PASS (ProcessId 100004744542851).",
   "Own: MS1 ProcessId 100004743575323, IMPORT PASS (2 rows). REST: code listed with Y; export after: type file added 1, code file added 1, removed 0, changed 0, RESULT PASS, CHECK PASS.",
   "Export: FND_APP_STANDARD_LOOKUP.csv 0 rows, ORA_FND_APP_STANDARD_LOOKUP_CODE.csv 0 rows; REST: type PJT_REQMT_MILESTONE (extensible, U), 0 codes.", (6, 10, 6)),
 "manage-labor-costing-rules": ("18", "Fresh F: LC PASS (ProcessId 100004743574632). Wording fixes applied (code name sentence, counts). Fresh R: LCR PASS (ProcessId 100004744543156).",
   "Own: LC1 refused (CostingMethod required, ProcessId 100004744542397); LC2 ProcessId 100004743574260, IMPORT PASS (3 objects). Export after: added 1, removed 0, changed 0, RESULT PASS, CHECK PASS.",
   "Export: PJF_LABOR_COSTING_RULE.csv, PJF_OVERTIME_EXPENDITURE_TYPE.csv, PJF_OVERTIME_PROCESSING.csv, 0 rows each.", (6, 10, 8)),
 "manage-project-descriptive-flexfields": ("18", "Fresh F: CTX1F PASS (ProcessId 100004744543095). Wording fixes applied (file names, grep example). Fresh R: CTX1R PASS (ProcessId 100004743574853).",
   "Own: CTX1 ProcessId 100004743575505, IMPORT PASS (3 rows). Export after: context added 1, segment added 1, removed 0, changed 0, RESULT PASS, CHECK PASS.",
   "Export: flexfield PJF_PROJECTS_DESC_FLEX, 2 contexts, 7 global segments, 2 segments.", (5, 9, 6)),
 "manage-project-foundation-descriptive-flexfields": ("18", "Fresh F: CTX2F PASS (ProcessId 100004744543171).",
   "Own: CTX2 ProcessId 100004744543006, IMPORT PASS (3 rows). Export after: contexts added 2 (own CTX2 + CTX1 of the sister task, same package scope), removed 0, changed 0, RESULT PASS, CHECK PASS.",
   "Export: flexfields PJF_PROJECTS_DESC_FLEX and PJF_TASK_STRUCTURE_DFF, 3 contexts, 7 global segments, 2 segments.", (5, 9, 6)),
 "manage-invoice-formats": ("18", "Not run (task failed).",
   "Own: 4 tries refused (ProcessIds 100004743571887, 100004743573292, 100004744542303, 100004743573322); nothing created. See STATUS.md.",
   "Export: PJB_INVOICE_FORMAT.csv 0 rows, PJB_INVOICE_FORMAT_DETAIL.csv 0 rows; no REST resource (7 names 404).", (6, 22, 14)),
 "manage-capitalized-interest-rate-schedules": ("18", "Not run (task failed).",
   "Own: 3 tries refused (ProcessIds 100004743571915, 100004743574384, 100004743574410), all PJC_IRS_INVALID_ORG_HIERARCHY; nothing created. See STATUS.md.",
   "Export: PJC_CAPINT_RATE_SCHEDULE.csv, _VERSION.csv, _MULTIPLIER.csv, 0 rows each. Trees export: no ACTIVE organization hierarchy.", (6, 15, 10)),
}
CF = {}  # code -> (batch, minutes)

gaps = {r["task_code"]: r for r in csv.DictReader(open(MOD / "my_gaps.csv", encoding="utf-8-sig", newline=""))}

for t in g.T:
    batch, fresh, own, found, mins = FRESH[t["folder"]]
    ev = MOD / "evidence" / f"batch-{batch}" / t["code"]
    ev.mkdir(parents=True, exist_ok=True)
    row = gaps.get(t["code"], {})
    (ev / "01_missing.txt").write_text(f"task_code: {t['code']}\ntask_name: {t['tname']}\nmodule: Project Financial Management\nlevel: {row.get('level','route only')}\nstate before sitting 7: open (no skill, no STATUS.md card)\n", encoding="utf-8", newline="\n")
    (ev / "02_found.txt").write_text(f"Read-only export (--data), {DATE}:\n{found}\n", encoding="utf-8", newline="\n")
    shutil.copyfile(MOD / t["folder"] / "SKILL.md", ev / "03_skill.txt")
    if t["status"] == "tested" or t["status"] == "failed":
        (ev / "04_test_result.txt").write_text(f"{own}\n", encoding="utf-8", newline="\n")
        (ev / "05_fresh_test.txt").write_text(f"{fresh}\n", encoding="utf-8", newline="\n")
    t["_mins"] = mins; t["_batch"] = batch

def batch_doc(num, codes, title, extra):
    ts = [t for t in g.T if t["_batch"] == num]
    w = sum(t["_mins"][0] + t["_mins"][1] for t in ts); wt = sum(t["_mins"][2] for t in ts)
    L = [f"# Project Financial Management, batch {num} result (AB, sitting 7)", "", title, "", f"## Time log ({DATE}, PC)", "", "| Step | Minutes |", "|---|---|",
         f"| Writing and own tests plus fresh tests (sum of the table, working) | {w} |", f"| Waiting (imports, exports, sub-agent runs; sign-in not counted) | {wt} |", "",
         "Minutes are estimates (batch shares); sign-in is never task time. Fresh tests ran as sub-agents.", "", "## Table", "",
         "| Task | Status | Route | Write+test min | Waiting min | Test records / ProcessIds |", "|---|---|---|---:|---:|---|"]
    for t in ts:
        L.append(f"| {t['code']} | {t['status']} | {t['route'].split(',')[0]} | {t['_mins'][0] + t['_mins'][1]} | {t['_mins'][2]} | {t['own']}; ProcessId {t['pid']} |")
    cnt = {}
    for t in ts: cnt[t["status"]] = cnt.get(t["status"], 0) + 1
    L.append(f"| Total | {', '.join(f'{v} {k}' for k, v in cnt.items())} | | {w} | {wt} | |")
    L += ["", "Test records: all names start with the batch prefix; none can be deleted by CSV.", "", extra]
    (MOD / f"BATCH_{num}_RESULT.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")

batch_doc("17", None, "Prefix `GAPFILL_AB_PF17_`. The four project account-rule tasks (same package and scope: Payables, Purchasing, Receiving, Inventory) and Manage Milestones.",
 "## Problems and findings\n- The four account-rule tasks export the same XLA_ADR files (25 rules of all applications). Each skill copies one simple working rule of its application as a new, disabled rule. Tests of tasks sharing a package ran one after the other.\n- A ZIP built from the export of a sister task is refused with HTTP 400 before any process starts (VERIFIED three times): build from the export of the same task.\n- Manage Milestones is the lookup type PJT_REQMT_MILESTONE (found in the export metadata; no lookup search by name worked): same recipe as the other standard-lookup tasks.\n- Wording faults found by fresh testers were fixed and re-tested (see each CHANGELOG).\n\n## What is left\nNothing in this batch.")
batch_doc("18", None, "Prefix `GAPFILL_AB_PF18_`. Labor costing rules, two descriptive flexfield tasks, invoice formats and capitalized interest rate schedules.",
 "## Problems and findings\n- Labor costing rules: Oracle wants the lookup columns LookupType, LookupCode and Meaning filled as well as CostingMethod (try 1 refused, try 2 passed).\n- Descriptive flexfields: new disabled contexts with one text segment, built with dff_context_package.py; the two tasks use different flexfields (project vs task structure).\n- Manage Invoice Formats FAILED after 4 tries (cause and next step on its card): the grouping option and the detail row columns cannot be read (no REST, empty export).\n- Manage Capitalized Interest Rate Schedules FAILED after 3 tries: no ACTIVE organization hierarchy exists (the only organization tree is DRAFT; the only active tree is a department tree).\n- Lookup searches by name need an upper case `LIKE` in `q=`; lower case `like` returns 0 rows silently.\n\n## What is left\nTwo failed tasks need one screen-made example (invoice format) or an active organization tree (capitalized interest) and then a retry.")

# my_gaps update for the 10
p = MOD / "my_gaps.csv"
rows = list(csv.reader(open(p, encoding="utf-8-sig", newline="")))
h = rows[0]
for r in rows[1:]:
    t = next((x for x in g.T if x["code"] == r[0]), None)
    if not t: continue
    r[h.index("decision")] = {"tested": "done", "failed": "failed"}[t["status"]]
    r[h.index("depends_on")] = t["depends_on"]
    r[h.index("reason")] = f"card {t['folder']}/STATUS.md status {t['status']}"
buf = io.StringIO(); csv.writer(buf, lineterminator="\n").writerows(rows)
p.write_text(buf.getvalue(), encoding="utf-8", newline="\n")
print("docs written")
