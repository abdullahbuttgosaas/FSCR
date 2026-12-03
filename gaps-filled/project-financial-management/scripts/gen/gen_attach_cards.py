"""Added by GoSaaS. Offline. Writes STATUS.md, CHANGELOG.md and evidence txt for the 7 attachment-category tasks."""
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
D = "2026-12-01"
T = [
 # folder, code, name, prod, batch, own, ownpid, F, Fpid, R, Rpid, count, w, t, wait
 ("manage-grants-attachment-categories","ORA_GMS_MANAGE_ATTACHMENT_CATEGORIES","Manage Grants Management Attachment Categories","GMS","07","FSCRT_AA_GF_GMA1","100004743530461","FSCRT_AA_GF_GMAF","100004743531410","FSCRT_AA_GF_GMAR","100004744488488",22,2,9,6),
 ("manage-project-billing-attachment-categories","ORA_PJB_MANAGE_ATTACHMENT_CATEGORIES","Manage Project Billing Attachment Categories","PJB","07","FSCRT_AA_GF_PBA1","100004744488253","FSCRT_AA_GF_PBAF","100004743530552","FSCRT_AA_GF_PBAR","100004744489340",44,2,9,6),
 ("manage-project-control-attachment-categories","ORA_PJO_MANAGE_ATTACHMENT_CATEGORIES","Manage Project Control Attachment Categories","PJO","07","FSCRT_AA_GF_POA1","100004744490113","FSCRT_AA_GF_POAF","100004743530520","FSCRT_AA_GF_POAR","100004744490457",78,2,9,6),
 ("manage-project-costing-attachment-categories","ORA_PJC_MANAGE_ATTACHMENT_CATEGORIES","Manage Project Costing Attachment Categories","PJC","07","FSCRT_AA_GF_PCA1","100004744489092","FSCRT_AA_GF_PCAF","100004744490291","FSCRT_AA_GF_PCAR","100004743531572",68,2,9,6),
 ("manage-project-foundation-attachment-categories","ORA_PJF_MANAGE_ATTACHMENT_CATEGORIES","Manage Project Foundation Attachment Categories","PJF","07","FSCRT_AA_GF_PFA2","100004744489075","FSCRT_AA_GF_PFAF","100004743530535","FSCRT_AA_GF_PFAR","100004744490476",104,6,12,10),
 ("manage-project-management-attachment-categories","ORA_PJT_MANAGE_APPLICATIONS_CORE_ATTACHMENT_CATEGORIES","Manage Project Management Attachment Categories","PJT","08","FSCRT_AA_GF_PTA1","100004743531347","FSCRT_AA_GF_PTAF","100004744490306","FSCRT_AA_GF_PTAR","100004744490442",62,2,9,6),
 ("manage-project-resource-management-attachment-categories","ORA_PJR_MANAGE_APPLICATIONS_CORE_ATTACHMENT_CATEGORIES","Manage Project Resource Management Attachment Categories","PJR","08","FSCRT_AA_GF_PRA1","100004744488238","FSCRT_AA_GF_PRAF","100004743530505","FSCRT_AA_GF_PRAR","100004744490427",14,2,9,6),
]
for f, code, name, prod, b, own, op, F, fp, R, rp, cnt, w, t, wt in T:
    d = MOD / f
    try1 = "FSCRT_AA_GF_PFA1 (100004744490045, own try 1, ModuleId empty: log 0 failed but nothing created, proven absent by two exports); " if prod == "PJF" else ""
    recs = f"{try1}{own} ({op}, own test); {F} ({fp}, fresh F (v1.0.0)); {R} ({rp}, re-test R (v1.0.1))"
    notes = (f"PFM batch {b} (sitting 4, AA). Own test: Total Objects Failed 0 (read_import_log prints a false FAIL: second '0 rows' line); "
             f"export compare READBACK PASS (added 1, removed 0, changed 0; ModuleId = {prod} module, read live from the {cnt} {prod} lookup types). "
             + ("Try 1 without ModuleId created nothing (cause proven: the category is stored only with the module's ModuleId); try 2 with ModuleId passed. " if prod == "PJF" else "")
             + "Fresh F PASS on v1.0.0; testers reported 2 wrong sentences (Step 4 log order and exit code 1 not mentioned; Step 1 said both CSVs list earlier categories, the entity CSV stays 0): fixed in v1.0.1; fresh R PASS on v1.0.1 with no wrong sentence. "
             "Own read-back of own, F and R records in a new export: all present.")
    (d / "STATUS.md").write_text("\n".join([
        f"task_code: {code}", f"task_name: {name}", "module: Project Financial Management", "status: tested",
        "filled_by: AA", f"date: {D}", f"minutes_to_write: {w}", f"minutes_to_test: {t}", f"waiting_minutes: {wt}",
        "fresh_claude_pass: yes (fresh F PASS v1.0.0; wording fixed; fresh R PASS v1.0.1, no wrong sentence)",
        f"route: FSM CSV (FND_APP_ATTACHMENT_CATEGORY + ORA_FND_APP_ATTACHMENT_CATEGORY), ModuleId read by REST standardLookups (module {prod}); read-back by second export",
        f"depends_on: none (needs the {prod} module's ModuleId, read live)",
        f"test_records: {recs}", f"notes: {notes}"]) + "\n", encoding="utf-8")
    (d / "CHANGELOG.md").write_text(f"""# CHANGELOG: {name}

## 1.0.1 ({D}, AA)
- Step 4: success lines listed in the real order (In progress, 1 row, Completed successfully, 0 rows, totals) and a note that `read_import_log.py` exits 1 on its false FAIL. Reported by all 7 fresh F testers of the attachment-category skills.
- Step 1: after earlier runs only `FND_APP_ATTACHMENT_CATEGORY.csv` lists categories; the entity CSV stays 0. Reported by the PJF fresh tester.
- Re-test R: `{R}`, ProcessId {rp}: PASS, no wrong sentence.

## 1.0.0 ({D}, AA)
- First version. Own test `{own}`, ProcessId {op}: PASS.{(' Earlier try FSCRT_AA_GF_PFA1 (ProcessId 100004744490045) with ModuleId empty: nothing created.' if prod == 'PJF' else '')}
- Fresh F: `{F}`, ProcessId {fp}: PASS.

## Tester suggestions (not applied)
- Add a one-line command that prints the existing CategoryName values in Step 1 (the builder refuses duplicates anyway).
- Say that GAPS is `<FSCR>/gaps-filled` in this pack; quote `--prefix`/`--name` values; add a closing "nothing left running" check.
- Mention that the worked example started from 0 rows, a shared environment shows earlier test categories.
""", encoding="utf-8")
    ev = MOD / "evidence" / f"batch-{b}" / code
    ev.mkdir(parents=True, exist_ok=True)
    src = "Source: gaps-filled/project-financial-management/" + f
    (ev / "01_missing.txt").write_text(f"{name} ({code})\nCoverage: route only (FSCR has the FSM CSV route, no task skill). Tracker status before this sitting: open.\n{src}\n", encoding="utf-8")
    (ev / "02_found.txt").write_text(f"Read-only export of {code}: 3 files (metadata XML, FND_APP_ATTACHMENT_CATEGORY.csv, ORA_FND_APP_ATTACHMENT_CATEGORY.csv), 0 rows each.\nScope: moduleType=APPLICATION, moduleKey={prod}.\nModuleId: the {cnt} {prod} standard lookup types share one ModuleId (32 characters, read live by REST).\n" + ("First try without ModuleId: 1 row processed, 0 failed, but no category created (absent from this task's export and the global attachment-category export).\n" if prod == "PJF" else "") + src + "/SKILL.md\n", encoding="utf-8")
    (ev / "03_skill.txt").write_text(f"SKILL.md v1.0.1 written: {f}/SKILL.md\nSteps: 1 export, 2 ModuleId by REST, 3 build (attachment_category_package.py), 4 import, 5 read-back (attachment_category_readback.py).\nHelpers: scripts/attachment_category_package.py, module_id_from_lookups.py, attachment_category_readback.py; common-features/scripts/rest_call.py.\n{src}/SKILL.md\n", encoding="utf-8")
    (ev / "04_test_result.txt").write_text(f"Own test {own}: ProcessId {op}. Log: 1 row processed, 0 failed; Total Objects Failed 0.\nRead-back: categories added 1, removed 0, changed 0; entity rows removed 0; ModuleId matches: READBACK PASS.\n{src}/STATUS.md\n", encoding="utf-8")
    (ev / "05_fresh_test.txt").write_text(f"Fresh F {F} (v1.0.0): ProcessId {fp}, READBACK PASS. Wrong sentences reported: Step 4 log order / exit code; Step 1 entity CSV. Fixed in v1.0.1.\nFresh R {R} (v1.0.1): ProcessId {rp}, READBACK PASS, no wrong sentence.\nOwn read-back in a new export: {own}, {F}, {R} all present.\n{src}/CHANGELOG.md\n", encoding="utf-8")
    print("cards", f)
