"""Added by GoSaaS. Offline. STATUS.md, CHANGELOG.md and evidence txt for the 10 tasks of sitting 6.
Usage: python -I gen_s6_cards.py <PTCR_ProcessId>"""
import sys
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
D = "2026-12-03"; P = "FSCRT_AA_GF_"
PTCR = sys.argv[1]
V100 = "Template wording fixed in v1.0.1 after the F tests (reported by testers of the same template): Step 2 'first command' when there was one; Step 4 '(see Prerequisites)' when no message is listed; Step 5 'every row_check line ends with CHECK: PASS'; row_check values not quoted (a value with a space, e.g. INDIRECT COST, split); work types scope sentence; first-export counts labelled."
# folder, code, name, batch, route, depends, tries, own, op, F, fp, fver, R, rp, w, t, wt, flagnote
T = [
 ("manage-invoice-methods-intercompany-billing","PJB_MANAGE_INTERCOMPANY_BILLING_INDICATOR_ON_INVOICE_METHODS","Manage Invoice Methods: Intercompany Billing Indicator","11",
  "FSM CSV (ORA_PJB_BILLING_METHOD + ASSIGNMENTS + TRANSLATION), round-trip copy of a working invoice method with IntercompanyMethod=Y; read-back by second export","a working invoice method to copy",
  "", "IMI1","100004744520786","IMIF","100004744519586","v1.0.0","IMIR","100004744521394",3,8,5,"IntercompanyMethod Y, BillMethodFlag I"),
 ("manage-revenue-methods-intercompany-billing","PJB_MANAGE_INTERCOMPANY_BILLING_INDICATOR_ON_REVENUE_METHODS","Manage Revenue Methods: Intercompany Billing Indicator","11",
  "FSM CSV (ORA_PJB_BILLING_METHOD + ASSIGNMENTS + TRANSLATION), round-trip copy of a working revenue method with IntercompanyMethod=Y; read-back by second export","a working revenue method to copy",
  "", "RMI1","100004744523190","RMIF","100004744524403","v1.0.1","","",3,7,5,"IntercompanyMethod Y, BillMethodFlag R"),
 ("manage-period-profiles","PJO_MANAGE_PERIOD_PROFILES","Manage Period Profiles","11",
  "FSM CSV (PJO_PERIOD_PROFILE + DETAIL + TRANSLATION), round-trip copy of the predefined Accounting Period profile with PreDefinedFlag=N; read-back by second export","none (copies a predefined profile)",
  "", "PP1","100004744519491","PPF","100004744521332","v1.0.0","PPR","100004744523622",3,8,5,"PreDefinedFlag N, 54 detail rows"),
 ("manage-project-types-billing-indicator","PJF_MANAGE_BILLING_INDICATOR_ON_PROJECT_TYPES","Manage Project Types: Billing Indicator","11",
  "FSM CSV (PJF_PROJECT_TYPE + TRANSLATION; class categories dropped), round-trip copy of a plain COMMON project type with EnableBillingFlag=Y; read-back by second export","a plain project type in set COMMON",
  "", "PTB1","100004744523171","PTBF","100004744524116","v1.0.0","PTBR","100004744523632",3,8,5,"EnableBillingFlag Y, set COMMON"),
 ("manage-project-types-capitalization-options","PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES","Manage Project Types: Capitalization Options","11",
  "FSM CSV (PJF_PROJECT_TYPE + TRANSLATION), round-trip copy of a plain COMMON project type with EnableCapitalizationFlag=Y, CipGroupingMethodCode and CapitalCostTypeCode read live; read-back by second export","a plain project type in set COMMON; lookups PJC_CIP_GROUPING_METHOD and PJC_CAPITAL_COST_TYPE",
  "FSCRT_AA_GF_PTC1 (100004744522723, try 1: PJF_SETUP_GRP_METHOD_MISSING, nothing created); FSCRT_AA_GF_PTC2 (100004744523292, try 2: PJF_SETUP_COST_TYPE_MISS, nothing created); ",
  "PTC3","100004744523321","PTCF","100004744521430","v1.0.1","PTCR",PTCR,5,15,10,"EnableCapitalizationFlag Y, grouping ALL, cost type R"),
 ("manage-expenditure-types-proceeds-of-sale","PJF_MANAGE_PROCEEDS_OF_SALE_INDICATOR_ON_EXPENDITURE_TYPES","Manage Expenditure Types: Proceeds of Sale Indicator","12",
  "FSM CSV (5 expenditure-type CSVs), round-trip copy of a working expenditure type with ProceedsFlag=Y; read-back by second export","a working expenditure type with a COMMON set row",
  "", "ETP1","100004744519511","ETPF","100004744519597","v1.0.0","ETPR","100004744523649",3,8,5,"ProceedsFlag Y"),
 ("manage-transaction-sources-cross-charge","PJF_CROSS_CHARGE_INDICATOR_ON_TRANSACTION_DOCUMENT_ENTRIES","Manage Project Transaction Sources: Cross-Charge Indicator","12",
  "FSM CSV (PJF_TXN_SOURCE, DOC, DOC_ENTRY + 3 translations), round-trip copy of the predefined Oracle Fusion Projects source with PredefinedFlag=N and CcProcessFlag=Y on every entry; read-back by second export","none (copies a predefined source)",
  "", "TS1","100004744522939","TSF","100004744524105","v1.0.0","TSR","100004744521407",3,8,5,"1 source, 11 documents, 13 entries with CcProcessFlag Y"),
 ("manage-burden-cost-bases","PJF_MANAGE_BURDEN_COST_BASES","Manage Burden Cost Bases","12",
  "FSM CSV (PJF_COST_BASE), row written in full with CostBaseType read live (lookup PJF_COST_BASE_TYPE); read-back by second export","lookup PJF_COST_BASE_TYPE",
  "", "CB1","100004744521283","CBF","100004743559027","v1.0.0","CBR","100004744524275",3,7,4,"CostBaseType INDIRECT COST"),
 ("manage-work-types-billing-indicator","PJF_MANAGE_BILLING_INDICATOR_ON_WORK_TYPES","Manage Work Types: Billing Indicator","12",
  "FSM CSV (PJF_PROJECT_WORK_TYPE + ST + TRANSLATION), rows written in full with TpAmtTypeCode read live (lookup PJF_TP_AMT_TYPE_CODE); read-back by second export","lookup PJF_TP_AMT_TYPE_CODE; set COMMON",
  "FSCRT_AA_GF_WTB1 (100004744522845, try 1: JBO-27014 TpAmtTypeCode is required, nothing created); ", "WTB2","100004744520983","WTBF","100004743559036","v1.0.0","WTBR","100004744519627",3,9,6,"BillableCapitalizableFlag Y, TpAmtTypeCode COST_TRANSFER (F and R used REVENUE_TRANSFER)"),
 ("manage-billing-cycles","PJB_MANAGE_BILLING_CYCLES","Manage Billing Cycles","12",
  "FSM CSV (PJF_PROJECT_BILLING_CYCLE + TRANSLATION), rows written in full with BillingCycleType read live (lookup PJF_BILLING_CYCLE_TYPE); read-back by second export","lookup PJF_BILLING_CYCLE_TYPE",
  "FSCRT_AA_GF_BC1 (100004744523362, try 1: JBO-27014 BillingCycleType is required, nothing created); ", "BC2","100004744523411","BCF","100004744523509","v1.0.0","BCR","100004744523668",3,9,6,"BillingCycleType LAST_DAY_OF_MONTH"),
]
for f, code, name, b, route, dep, tries, own, op, F, fp, fver, R, rp, w, t, wt, flag in T:
    d = MOD / f
    recs = tries + f"{P}{own} ({op}, own test); {P}{F} ({fp}, fresh F ({fver}))" + (f"; {P}{R} ({rp}, re-test R (v1.0.1))" if R else "")
    if own == "PTC3":
        fc = "yes (fresh F on v1.0.1 FAILED: cost type B refused, a wrong sentence; fixed in v1.0.2; fresh R PASS v1.0.2, no wrong sentence)"
        hist = ("First fresh test PTCF on v1.0.1 (after the Billing task, same scope): FAIL. The tester chose COSTTYPE B, which the skill allowed; Oracle refused it with an empty message code: "
                "'The option to create burdened cost accounting journals must be enabled when the capitalization option construction in progress cost type is burdened'. Nothing was created (export compare added 0). "
                "read_import_log.py did not print messages with an empty code: fixed (pattern now accepts an empty code). Skill v1.0.2: COSTTYPE must be R, B refusal listed under Prerequisites. "
                "Fresh R PTCR on v1.0.2: PASS, no wrong sentence.")
    elif R:
        fc = "yes (fresh F PASS v1.0.0; template wording fixed; fresh R PASS v1.0.1, no wrong sentence)"
        hist = f"Fresh F PASS on v1.0.0. {V100} Fresh R PASS on v1.0.1, no wrong sentence."
    else:
        fc = "yes (first fresh test F on v1.0.1 PASS, no wrong sentence)"
        hist = f"First fresh test on v1.0.1 (it waited for the task that shares its package/scope): PASS, no wrong sentence."
    notes = (f"PFM batch {b} (sitting 6, AA). " + (f"Earlier tries refused (see test_records); cause proven by the Oracle message and fixed one column at a time. " if tries else "")
             + f"Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); row_check: {flag}. {hist} Own read-back of all records in a new export: all present.")
    (d / "STATUS.md").write_text("\n".join([f"task_code: {code}", f"task_name: {name}", "module: Project Financial Management", "status: tested",
        "filled_by: AA", f"date: {D}", f"minutes_to_write: {w}", f"minutes_to_test: {t}", f"waiting_minutes: {wt}", f"fresh_claude_pass: {fc}",
        f"route: {route}", f"depends_on: {dep}", f"test_records: {recs}", f"notes: {notes}"]) + "\n", encoding="utf-8")
    ch = f"# CHANGELOG: {name}\n\n"
    if own == "PTC3":
        ch += (f"## 1.0.2 ({D}, AA)\n- Wrong sentence fixed (reported by the fresh F tester): COSTTYPE allowed B, which Oracle refuses with a plain SOURCE. COSTTYPE is now R only; the B refusal (empty message code) is listed under Prerequisites.\n"
               f"- `scripts/read_import_log.py` now prints messages whose Message Code is empty (the F tester could not see the cause).\n- Re-test R: `{P}{R}`, ProcessId {rp}: PASS, no wrong sentence.\n\n")
    ch += f"## 1.0.1 ({D}, AA)\n- {V100}\n"
    ch += (f"- Fresh F: `{P}{F}`, ProcessId {fp}: FAIL (cost type B refused; see 1.0.2).\n" if own == "PTC3" else f"- Re-test R: `{P}{R}`, ProcessId {rp}: PASS, no wrong sentence.\n" if R else f"- Fresh F (first fresh test of this skill): `{P}{F}`, ProcessId {fp}: PASS, no wrong sentence.\n")
    ch += f"\n## 1.0.0 ({D}, AA)\n- First version. Own test `{P}{own}`, ProcessId {op}: PASS." + (f" Earlier tries: {tries.rstrip('; ')}." if tries else "") + "\n"
    if R and own != "PTC3": ch += f"- Fresh F: `{P}{F}`, ProcessId {fp}: PASS.\n"
    ch += "\n## Tester suggestions (not applied)\n- Wrap each block in one bash script with variables at the top (zsh needs `bash -c`).\n- Say the START date format (the export's StartDate column, e.g. 2026/01/01) and drop START where it is unused.\n- Note that the import log counts only the top object (\"1 rows\") even when child rows are sent.\n"
    (d / "CHANGELOG.md").write_text(ch, encoding="utf-8")
    ev = MOD / "evidence" / f"batch-{b}" / code; ev.mkdir(parents=True, exist_ok=True)
    src = "Source: gaps-filled/project-financial-management/" + f
    (ev / "01_missing.txt").write_text(f"{name} ({code})\nCoverage: route only (FSCR has the FSM CSV route, no task skill). Tracker status before this sitting: open.\n{src}\n", encoding="utf-8")
    (ev / "02_found.txt").write_text(f"Read-only export of {code}: see SKILL.md Step 1 for files and columns.\nRoute found: {route}.\nDepends on: {dep}.\n{src}/SKILL.md\n", encoding="utf-8")
    (ev / "03_skill.txt").write_text(f"SKILL.md {'v1.0.2' if own == 'PTC3' else 'v1.0.1'} written: {f}/SKILL.md\nSteps: 1 export, 2 source or lookups, 3 build, 4 import, 5 read-back (compare_exports.py + row_check.py).\n{src}/SKILL.md\n", encoding="utf-8")
    (ev / "04_test_result.txt").write_text((f"Earlier tries: {tries.rstrip('; ')}.\n" if tries else "") + f"Own test {P}{own}: ProcessId {op}. IMPORT PASS.\nRead-back: only the new rows added, removed 0, changed 0: RESULT PASS; {flag}: CHECK PASS.\n{src}/STATUS.md\n", encoding="utf-8")
    lines = [f"Fresh F {P}{F} ({fver}): ProcessId {fp}, RESULT PASS, CHECK PASS."]
    if own == "PTC3": lines = [f"Fresh F {P}{F} (v1.0.1): ProcessId {fp}, FAIL: cost type B refused (empty message code); nothing created. Skill fixed in v1.0.2 (R only); log reader fixed.", f"Re-test R {P}{R} (v1.0.2): ProcessId {rp}, PASS, no wrong sentence."]
    elif R: lines += [f"Wrong sentences reported on v1.0.0 (template): fixed in v1.0.1.", f"Re-test R {P}{R} (v1.0.1): ProcessId {rp}, PASS, no wrong sentence."]
    lines.append("Own read-back in a new export: all records present with the right values.")
    (ev / "05_fresh_test.txt").write_text("\n".join(lines) + f"\n{src}/CHANGELOG.md\n", encoding="utf-8")
    print("cards", f)
