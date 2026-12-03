"""Added by GoSaaS. Offline. Writes STATUS.md, CHANGELOG.md and evidence txt for the 7 value-set tasks."""
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
D = "2026-12-03"
T = [
 # folder, code, name, prod, batch, pattern, lookups, own, op, F, fp, R, rp, R2, r2p, w, t, wait
 ("manage-grants-value-sets","ORA_GMS_MANAGE_VALUE_SETS","Manage Grants Management Value Sets","GMS","09","ORA_GMS_%",22,"GMV1","100004743558478","GMVF","100004744500901","GMVR","100004743552369","GMV2R","100004743558964",3,10,6),
 ("manage-project-billing-value-sets","ORA_PJB_MANAGE_VALUE_SETS","Manage Project Billing Value Sets","PJB","09","PJB_%",44,"PBV1","100004743550804","PBVF","100004744519112","PBVR","100004743552388","PBV2R","100004744520292",3,10,6),
 ("manage-project-control-value-sets","ORA_PJO_MANAGE_VALUE_SETS","Manage Project Control Value Sets","PJO","09","PJO_%",78,"POV1","100004744508765","POVF","100004744519146","POVR","100004744519272","POV2R","100004743558947",3,10,6),
 ("manage-project-costing-value-sets","ORA_PJC_MANAGE_VALUE_SETS","Manage Project Costing Value Sets","PJC","09","PJC_%",68,"PCV1","100004743552191","PCVF","100004744519129","PCVR","100004744519289","PCV2R","100004744519346",3,10,8),
 ("manage-project-foundation-value-sets","ORA_PJF_MANAGE_VALUE_SETS","Manage Project Foundation Value Sets","PJF","09","PJF_%",104,"PFV1","100004744500826","PFVF","100004743558658","","","PFV2R","100004743552582",5,10,6),
 ("manage-project-resource-management-value-sets","ORA_PJR_MANAGE_VALUE_SETS","Manage Project Resource Management Value Sets","PJR","10","PJR_%",14,"PRV1","100004743558495","PRVF","100004744508945","PRVR","100004744500932","PRV2R","100004744519321",3,10,6),
 ("manage-project-management-value-sets","ORA_PJT_MANAGE_VALUE_SETS","Manage Project Management Value Sets","PJT","10","PJF_% (task scoped to PJF)",104,"PTV2","100004744500855","PTVF","100004743558859","","","PTV2R","100004744520415",5,14,9),
]
P = "FSCRT_AA_GF_"
WRONG1 = "Step 1 'all 6 hold 0 rows' needs the shared-environment case; Step 2 count line ends with hasMore=False; '3 rows' is 1 + number of values; Step 3 counts are the package only; 16-character wording; RUN 'project' rule unexplained"
WRONG2 = "'hangs when it prints nothing' (output goes to a file); 'Run FSCR scripts with their full path' while blocks cd into FSCR; RUN never created; worked example 0 rows needs '(clean environment)'"
for f, code, name, prod, b, pat, cnt, own, op, F, fp, R, rp, R2, r2p, w, t, wt in T:
    d = MOD / f
    try1 = f"{P}PTV1 (100004743552141, own try 1 with the PJT lookup types' ModuleId: created, REST shows it, but not in this task's export: wrong scope module); " if prod == "PJT" else ""
    fv = "v1.0.1" if prod == "PJT" else "v1.0.0"
    rpart = f"; {P}{R} ({rp}, re-test R (v1.0.1))" if R else ""
    recs = f"{try1}{P}{own} ({op}, own test); {P}{F} ({fp}, fresh F ({fv})){rpart}; {P}{R2} ({r2p}, re-test R (v1.0.2))"
    if prod == "PJT":
        hist = "Fresh F PTVF on v1.0.1 PASS; GMS re-tester then reported 2 wrong sentences in the shared template (hang rule, full-path rule): fixed in v1.0.2; fresh R PTV2R on v1.0.2 PASS, no wrong sentence."
    elif prod == "PJF":
        hist = "Fresh F PASS on v1.0.0; testers reported wording faults in the shared template, fixed in v1.0.1 and v1.0.2; fresh R PFV2R on v1.0.2 PASS, no wrong sentence (PJF waited for the PJT test: same export scope)."
    else:
        hist = "Fresh F PASS on v1.0.0; template wording fixed in v1.0.1, re-test R PASS (GMS tester found 2 more wrong sentences); fixed in v1.0.2; re-test R2 PASS on v1.0.2, no wrong sentence."
    scope = ("Scope module PJF, not PJT (proven: try 1 with the PJT ModuleId was created but not listed; try 2 with the PJF ModuleId listed). " if prod == "PJT" else "")
    notes = (f"PFM batch {b} (sitting 5, AA). {scope}Own test: 3 rows processed, 0 failed, IMPORT PASS; read-back PASS (export compare: value set +1, values +2, removed 0, changed 0, ModuleId matches; REST valueSets count 1 with 2 values). "
             f"ModuleId read live from the {cnt} lookup types matching {pat}. {hist} Own read-back of all records in a new export: all present with 2 values each.")
    (d / "STATUS.md").write_text("\n".join([
        f"task_code: {code}", f"task_name: {name}", "module: Project Financial Management", "status: tested",
        "filled_by: AA", f"date: {D}", f"minutes_to_write: {w}", f"minutes_to_test: {t}", f"waiting_minutes: {wt}",
        f"fresh_claude_pass: yes (fresh F PASS {fv}; wording fixed; fresh R PASS v1.0.2, no wrong sentence)",
        f"route: FSM CSV (FND_APP_FLEX_VALUE_SET + ORA_FND_APP_FLEX_VALUE_SET_VALUE), ModuleId read by REST standardLookups; read-back by second export and REST valueSets",
        f"depends_on: none (needs the scope module's ModuleId, read live)",
        f"test_records: {recs}", f"notes: {notes}"]) + "\n", encoding="utf-8")
    r1 = f"- Re-test R: `{P}{R}`, ProcessId {rp}: PASS.\n" if R else ""
    (d / "CHANGELOG.md").write_text(f"""# CHANGELOG: {name}

## 1.0.2 ({D}, AA)
- Wrong sentences fixed (reported by the GMS v1.0.1 re-tester, same template): {WRONG2}. Also: Step 1 prints whether CODE is free and whether the metadata XML is present; lookup count "not checked"{'; Step 2 says why PJF_% is right for this task' if prod == 'PJT' else ''}.
- Re-test R: `{P}{R2}`, ProcessId {r2p}: PASS, no wrong sentence.

## 1.0.1 ({D}, AA)
- Wording fixed after the fresh F tests of all value-set skills: {WRONG1}.
{r1 if prod != 'PJT' else f'- Fresh F (first fresh test of this skill): `{P}{F}`, ProcessId {fp}: PASS.'+chr(10)}
## 1.0.0 ({D}, AA)
- First version. Own test `{P}{own}`, ProcessId {op}: PASS.{' Earlier try FSCRT_AA_GF_PTV1 (ProcessId 100004743552141) with the PJT lookup types ModuleId: created but outside this task scope.' if prod == 'PJT' else ''}
{'' if prod == 'PJT' else f'- Fresh F: `{P}{F}`, ProcessId {fp}: PASS.'+chr(10)}
## Tester suggestions (not applied)
- Save the ModuleId to a file once instead of re-reading it in Steps 3 and 5.
- Set VALUES and their count once and reuse them in Steps 3 and 5 (now hard-coded V1, V2 and 2).
- Combine each step into one shell block with variables at the top; add an end-of-run "nothing left running" check.
""", encoding="utf-8")
    ev = MOD / "evidence" / f"batch-{b}" / code
    ev.mkdir(parents=True, exist_ok=True)
    src = "Source: gaps-filled/project-financial-management/" + f
    (ev / "01_missing.txt").write_text(f"{name} ({code})\nCoverage: route only (FSCR has the FSM CSV route, no task skill). Tracker status before this sitting: open.\n{src}\n", encoding="utf-8")
    (ev / "02_found.txt").write_text(f"Read-only export of {code}: metadata XML + 6 CSVs (FND_APP_FLEX_VALUE_SET, ORA_FND_APP_FLEX_VALUE_SET_VALUE, 2 related-value-set, table-validation, view-object), 0 rows each.\n"
        f"REST valueSets exists (read-back). ModuleId: the {cnt} lookup types matching {pat} share one ModuleId (32 characters, read live).\n"
        + ("Try 1 with the PJT ModuleId: created (REST) but absent from this task's export; this task lists PJF-module value sets.\n" if prod == "PJT" else "")
        + ("First export try: HTTP 500, no ZIP; the next try worked.\n" if prod == "PJC" else "") + src + "/SKILL.md\n", encoding="utf-8")
    (ev / "03_skill.txt").write_text(f"SKILL.md v1.0.2 written: {f}/SKILL.md\nSteps: 1 export, 2 ModuleId by REST, 3 build (value_set_package.py), 4 import, 5 read-back (value_set_readback.py: export compare + REST).\n{src}/SKILL.md\n", encoding="utf-8")
    (ev / "04_test_result.txt").write_text(f"Own test {P}{own}: ProcessId {op}. Log: 3 rows processed, 0 failed; IMPORT PASS.\nRead-back: value sets +1, values +2, removed 0, changed 0; ModuleId matches; REST count 1, 2 values: READBACK PASS.\n{src}/STATUS.md\n", encoding="utf-8")
    lines = [f"Fresh F {P}{F} ({fv}): ProcessId {fp}, READBACK PASS."]
    if R: lines.append(f"Re-test R {P}{R} (v1.0.1): ProcessId {rp}, READBACK PASS.")
    lines.append(f"Re-test R {P}{R2} (v1.0.2): ProcessId {r2p}, READBACK PASS, no wrong sentence.")
    lines.append("Own read-back in a new export: all records present with 2 values each.")
    (ev / "05_fresh_test.txt").write_text("\n".join(lines) + f"\n{src}/CHANGELOG.md\n", encoding="utf-8")
    print("cards", f)
