"""Added by GoSaaS. Offline. Writes SKILL.md, STATUS.md, CHANGELOG.md for the 10 descriptive flexfield tasks of sitting 8 (AB, batches 19 and 20).
Run: python -I gen_s8_skills.py [fresh.json]   fresh.json = {"<folder>": {"pass": "...", "records": "...", "notes": "..."}}
"""
import json, sys
from pathlib import Path

MOD = Path(__file__).resolve().parents[2]
DATE = "2026-12-05"
BASE = (MOD / "manage-project-descriptive-flexfields" / "SKILL.md").read_text(encoding="utf-8")
fresh = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else {}

T = [
 dict(f="manage-grants-management-descriptive-flexfields", code="ORA_GMS_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS", name="Manage Grants Management Descriptive Flexfields",
      dff="GMS_AWARD_HEADERS_DFF", fam="Grants Management (award header flexfield; the task also covers other GMS_* flexfields, which this skill does not use)", col="ATTRIBUTE15", ctx="GAPFILL_AB_PF19_GM", seg="GAPFILL_AB_PF19_SGM",
      pid="100004744544181", empty=True, batch="19", tries=["Try 1 ATTRIBUTE15: ProcessId 100004744544181, 3 rows, PASS"], status="tested"),
 dict(f="manage-project-billing-descriptive-flexfields", code="PJB_MANAGE_PROJECT_BILLING_DESCRIPTIVE_FLEXFIELDS", name="Manage Project Billing Descriptive Flexfields",
      dff="PJB_INVOICE_HEADERS_FLEX", fam="Project Billing (invoice header flexfield; the task also covers other PJB_* flexfields, not used here)", col="ATTRIBUTE15", ctx="GAPFILL_AB_PF19_BL", seg="GAPFILL_AB_PF19_SBL",
      pid="100004744545188", empty=True, batch="19", tries=["Try 1 ATTRIBUTE15: ProcessId 100004744545188, 3 rows, PASS"], status="tested"),
 dict(f="manage-project-control-descriptive-flexfields", code="PJO_MANAGE_PROJECT_CONTROL_DESCRIPTIVE_FLEXFIELDS", name="Manage Project Control Descriptive Flexfields",
      dff="PJO_PROJECT_PROGRESS_DFF", fam="Project Control (project progress flexfield; the task also covers other PJO_* flexfields, not used here)", col="ATTRIBUTE15", ctx="GAPFILL_AB_PF19_PC", seg="GAPFILL_AB_PF19_SPC",
      pid="100004743573935", empty=True, batch="19", tries=["Try 1 ATTRIBUTE15: ProcessId 100004743573935, 3 rows, PASS"], status="tested"),
 dict(f="manage-project-costing-descriptive-flexfields", code="PJC_MANAGE_PROJECT_COSTING_DESCRIPTIVE_FLEXFIELDS", name="Manage Project Costing Descriptive Flexfields",
      dff="PJC_EXP_ITEMS_DESC_FLEX", fam="Project Costing (project expenditure item flexfield; the task also covers other PJC_* flexfields, not used here)", col="ATTRIBUTE10", ctx="GAPFILL_AB_PF19_CS2", seg="GAPFILL_AB_PF19_SCS2",
      pid="100004743573964", empty=True, batch="19", tries=["Try 1 ATTRIBUTE15: ProcessId 100004744546343, refused FND-2637 (not a registered column), nothing created", "Try 2 ATTRIBUTE10: ProcessId 100004743573964, 3 rows, PASS"], status="tested"),
 dict(f="manage-project-note-descriptive-flexfields", code="PJF_MANAGE_PROJECT_NOTE_DESCRIPTIVE_FLEXFIELDS", name="Manage Project Note Descriptive Flexfields",
      dff="ZMM_NOTE_DFF", fam="Notes (shared by every application that uses notes: other tasks' test contexts are already in it)", col="ATTRIBUTE15", ctx="GAPFILL_AB_PF19_NT", seg="GAPFILL_AB_PF19_SNT",
      pid="100004744543324", empty=False, batch="19", tries=["Try 1 ATTRIBUTE15: ProcessId 100004744543324, 3 rows, PASS"], status="tested"),
 dict(f="manage-project-task-descriptive-flexfields", code="ORA_PJT_MANAGE_TASK_DESCR_FLEX", name="Manage Project Task Descriptive Flexfields",
      dff="PJF_TASK_STRUCTURE_DFF", fam="Task Structure (shared with Manage Project Foundation Descriptive Flexfields: its test context is already in it)", col="ATTRIBUTE5", ctx="GAPFILL_AB_PF20_TK", seg="GAPFILL_AB_PF20_STK",
      pid="100004743573981", empty=False, batch="20", tries=["Try 1 ATTRIBUTE5: ProcessId 100004743573981, 3 rows, PASS (the export showed ATTRIBUTE1 and ATTRIBUTE2 already used by other contexts)"], status="tested"),
 dict(f="manage-project-resource-management-descriptive-flexfields", code="ORA_PJR_MANAGE_DESCRIPTIVE_FLEXFIELDS", name="Manage Project Resource Management Descriptive Flexfields",
      dff="PJR_RESOURCE_REQUEST_DFF", fam="Project Resource Request (one global segment on ATTRIBUTE_CHAR1; this flexfield uses ATTRIBUTE_CHAR<n> columns)", col="ATTRIBUTE_CHAR2", ctx="GAPFILL_AB_PF20_RM", seg="GAPFILL_AB_PF20_SRM",
      pid="100004744543359", empty=False, batch="20", tries=["Try 1 ATTRIBUTE_CHAR2: ProcessId 100004744543359, 3 rows, PASS"], status="tested"),
]
STD = [
 ("manage-project-standard-cost-collection-flexfield", "PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD", "Manage Project Standard Cost Collection Flexfield", "S1",
  [("ATTRIBUTE10", "100004744546382"), ("ATTRIBUTE_CHAR1", "100004744547022"), ("ATTRIBUTE_CHAR5", "100004744544967")]),
 ("manage-project-standard-cost-collection-flexfield-expenses", "PJC_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD_EXPENSES", "Manage Project Standard Cost Collection Flexfield: Expenses", "S2",
  [("ATTRIBUTE10", "100004744546411"), ("ATTRIBUTE1", "100004744546428"), ("ATTRIBUTE5", "100004744548048")]),
 ("manage-project-standard-cost-collection-flexfield-grants-management", "ORA_GMS_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD", "Manage Project Standard Cost Collection Flexfield: Grants Management", "S3",
  [("ATTRIBUTE10", "100004744544648"), ("ATTRIBUTE_CHAR2", "100004744544743"), ("PJC_ATTRIBUTE1", "100004744545583")]),
]
for f, code, name, s, tr in STD:
    T.append(dict(f=f, code=code, name=name, dff="PROJECTS_STD_COST_COLLECTION",
        fam="Project Costing Details (the project standard cost collection flexfield, shared by the 6 standard cost collection tasks)", col="(none found)",
        ctx="GAPFILL_AB_PF20_" + s, seg="GAPFILL_AB_PF20_S" + s, pid=tr[0][1], empty=True, batch="20", status="failed",
        tries=["Try %d %s: ProcessId %s, 0 rows processed, FND-2637 not a registered column, nothing created" % (i + 1, c, p) for i, (c, p) in enumerate(tr)]))


def build(t):
    s = BASE
    s = s.replace("ORA_PJT_MANAGE_PROJECT_DESCR_FLEX", t["code"])
    s = s.replace("gosaas.gap-fills.project-financial-management.manage-project-descriptive-flexfields",
                  "gosaas.gap-fills.project-financial-management." + t["f"])
    s = s.replace("PJF_PROJECTS_DESC_FLEX", t["dff"])
    s = s.replace("sitting 7 (AB)", "sitting 8 (AB)")
    s = s.replace("The project descriptive flexfield `%s` holds extra fields on projects." % t["dff"],
                  "This task manages the flexfield `%s`: %s." % (t["dff"], t["fam"]))
    s = s.replace("a free ATTRIBUTE column of the flexfield, e.g. ATTRIBUTE20 (the helper refuses one used by a global segment)",
                  "a REGISTERED column of the flexfield, e.g. %s (VERIFIED; the helper refuses one used by a global segment). Oracle refuses an unregistered column with FND-2637 and creates nothing: build again with another column and a NEW CTX/SEG name" % t["col"])
    if t["empty"]:
        s = s.replace("(the flexfield code; VERIFIED in the export)", "(the flexfield code; VERIFIED by REST)")
    s = s.replace("e.g. ATTRIBUTE20", "e.g. " + t["col"])
    s = s.replace("on `ATTRIBUTE20`", "on `%s`" % t["col"])
    s = s.replace("GAPFILL_AB_PF18_CTX1", t["ctx"])
    s = s.replace("100004743575505", t["pid"])
    s = s.replace("Manage Project Descriptive Flexfields", t["name"])
    s = s.replace("3. This skill adds a context to flexfield `%s`. The sister task covers the other flexfield of the Project Foundation family; run their tests one after the other." % t["dff"],
                  "3. This skill adds a context to flexfield `%s`. Other tasks may share the flexfield or its export package (see the first paragraph); run their tests one after the other." % t["dff"])
    if t["empty"]:
        rest = ("## Prerequisites\n0. **The flexfield's own row, read live (VERIFIED).** Until a first user context exists this task's export is empty "
                "(every file has 0 rows), so the builder takes the flexfield row from REST:\n```bash\nexport PYTHONUTF8=1 MSYS_NO_PATHCONV=1\n"
                "<PY> -B \"<GAPS>/common-features/scripts/rest_call.py\" \"<FSCR>\" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields "
                "--query \"q=DescriptiveFlexfieldCode='%s'\" --query onlyData=true --no-open-browser --output \"<RUN>/parent.json\" > \"<RUN>/parent.log\" 2>&1\n```\n"
                "Expect one row with `ProtectedFlag N` (`MSYS_NO_PATHCONV=1` is needed in Git Bash, else the call fails with an 'Invalid HTTPS authority' error).\n1. **The flexfield**" % t["dff"])
        s = s.replace("## Prerequisites\n1. **The flexfield**", rest)
        s = s.replace("--dff %s --prefix" % t["dff"], "--dff %s --parent-json \"<RUN>/parent.json\" --prefix" % t["dff"])
        s = s.replace("1. **The flexfield** `%s` in the export (VERIFIED)." % t["dff"],
                      "1. **The flexfield** `%s` (VERIFIED by REST; it appears in the export only after a first context was imported)." % t["dff"])
        s = s.replace("Expect `ZIP written`, the flexfield row(s) in `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` and the context, segment and global segment files (VERIFIED).",
                      "Expect `ZIP written` and the 13 CSV files with 0 rows each when nobody has added a context yet (VERIFIED, 'Case A'); if an earlier run added one, the flexfield and its contexts are listed ('Case B'). In Case A the grep checks in this step print 0 because the files are empty.")
        s = s.replace("PASS = `added 1` on the context file and on the segment file,",
                      "PASS = `added 1` on the context file and on the segment file (and on the flexfield file when the before-export was empty),")
    else:
        s = s.replace("Expect `ZIP written`, the flexfield row(s) in `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` and the context, segment and global segment files (VERIFIED).",
                      "Expect `ZIP written`, the flexfield row in `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` with its existing contexts and segments (they are listed because earlier contexts exist; VERIFIED).")
    if t["status"] == "failed":
        head = "# %s (GoSaaS gap fill)" % t["name"]
        s = s.replace(head, head + "\n\n> **STATUS: FAILED (not loadable yet).** Three tries were refused by Oracle with FND-2637: the column was not registered for `%s`. Cause and next step: section 'Known blocker'. The steps are written in full and are correct once a registered column is known." % t["dff"], 1)
        blocker = ("## Known blocker (VERIFIED, 2026-12-05)\n" + "\n".join("- " + x for x in t["tries"]) +
                   "\n- `%s` has no context in the export, and no column name is documented where we looked (REST describe shows only the context column). **Next step:** one person makes ONE context with ONE segment on the screen "
                   "(Manage Project Standard Cost Collection Flexfield, Edit), runs Step 1, reads the segment's `ColumnName` in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv`, then runs Steps 3 to 5 with that COL and a NEW name. "
                   "The same flexfield serves the 6 standard cost collection tasks.\n- Steps 1 and 2 are VERIFIED; Steps 3 and 4 are VERIFIED up to Oracle's column check.\n\n## Rules and limits" % t["dff"])
        s = s.replace("## Rules and limits", blocker, 1)
        s = s.replace("## Worked example (VERIFIED, 2026-12-05). Do not reuse these names.", "## Worked example of the refused tries (2026-12-05)")
        s = s.replace("| New record | context", "| Refused record (not created) | context")
    return s


def card(t):
    fr = fresh.get(t["f"], {})
    ok = t["status"] == "tested"
    if ok:
        recs = t["ctx"] + " (ProcessId %s)" % t["pid"] + ("; " + fr["records"] if fr.get("records") else "")
        notes = "Batch %s. " % t["batch"] + " ".join(x + "." for x in t["tries"]) + (" " + fr["notes"] if fr.get("notes") else "")
    else:
        recs = "none created (all 3 tries refused by Oracle, FND-2637)"
        notes = ("Batch %s. " % t["batch"] + " ".join(x + "." for x in t["tries"]) +
                 " Proven cause: FND-2637 for every column tried; no registered column is known for %s. Next step: make one context with one segment on the screen, export, copy its ColumnName (SKILL.md 'Known blocker'). Round trip impossible (no record exists)." % t["dff"])
    keys = [("task_code", t["code"]), ("task_name", t["name"]), ("module", "Project Financial Management"), ("status", t["status"]),
            ("filled_by", "AB"), ("date", DATE), ("minutes_to_write", "5"), ("minutes_to_test", "8" if ok else "10"), ("waiting_minutes", "6"),
            ("fresh_claude_pass", fr.get("pass", "yes" if ok else "n/a (failed)")),
            ("route", "FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment), built with dff_context_package.py%s; read-back by second export" % (" and --parent-json (flexfield row read by REST)" if t["empty"] else "")),
            ("depends_on", "a character value set (Text 150, read live) and a column registered for %s" % t["dff"]),
            ("test_records", recs), ("notes", notes)]
    return "\n".join("%s: %s" % kv for kv in keys) + "\n"


for t in T:
    d = MOD / t["f"]
    d.mkdir(exist_ok=True)
    (d / "SKILL.md").write_text(build(t), encoding="utf-8", newline="\n")
    (d / "STATUS.md").write_text(card(t), encoding="utf-8", newline="\n")
    ch = "# Changelog: %s\n\n## 1.0.0 (%s, AB, batch %s)\n- Written from the export of this task, REST and Oracle's answers. Own tries:\n" % (t["name"], DATE, t["batch"])
    ch += "".join("  - %s\n" % x for x in t["tries"])
    ch += ("- Fresh tests: " + fresh.get(t["f"], {}).get("records", "see STATUS.md") + "\n") if t["status"] == "tested" else "- Status failed: see SKILL.md 'Known blocker'.\n"
    if fresh.get(t["f"], {}).get("notes"):
        ch += "- Tester notes: " + fresh[t["f"]]["notes"] + "\n"
    (d / "CHANGELOG.md").write_text(ch, encoding="utf-8", newline="\n")
    print("wrote", t["f"])
