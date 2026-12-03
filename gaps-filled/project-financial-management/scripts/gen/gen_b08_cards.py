"""Added by GoSaaS. Offline. Writes STATUS.md, CHANGELOG.md and evidence for one batch-08 task.
Usage: python -I gen_b08_cards.py <key>   (key: et | fp | ev)"""
import sys
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
D = "2026-12-01"
C = {
 "et": dict(folder="manage-expenditure-types", code="PJF_MANAGE_EXPENDITURE_TYPES", name="Manage Expenditure Types", w=6, t=8, wt=6,
   route="FSM CSV (PJF_PROJECT_EXPENDITURE_TYPE + LINKAGE + _ST + TRANSLATION + BU), round trip of a working expenditure type; read-back by second export (no REST resource used)",
   dep="an expenditure category, a revenue category (PJF_REVENUE_CATEGORY), a unit of measure and set COMMON: all inherited from a working expenditure type (SOURCE)",
   recs="FSCRT_AA_GF_ET1 (100004743530570, own test); FSCRT_AA_GF_ETF (100004743530884, fresh F (v1.0.0))",
   found="Read-only export: 5 CSV files; 8 types, 9 linkage rows, 9 set rows, 8 translations, 0 BU tax rows. Round trip: an existing labor type (classes OT and ST, set COMMON) copied under a new PREFIX name.",
   own="Own test FSCRT_AA_GF_ET1: ProcessId 100004743530570; 4 objects processed, 0 failed, IMPORT PASS. Export compare: type +1, linkage +2, set +1, translation +1; removed 0, changed 0: RESULT PASS.",
   fresh="Fresh F FSCRT_AA_GF_ETF (v1.0.0): ProcessId 100004743530884, IMPORT PASS, RESULT PASS (type 9->10, linkage 11->13, set 10->11, translation 9->10), no wrong sentence. Own read-back in a new export: ET1 and ETF present, 2 linkages each.",
   notes="PFM batch 08 (sitting 4, AA). Own test PASS on the first try (round trip of a working type, start date and description changed). Fresh F PASS on v1.0.0 with no wrong sentence. Own read-back: ET1 and ETF in a new export with 2 linkages each.",
   change="## 1.0.0 (2026-12-01, AA)\n- First version. Own test `FSCRT_AA_GF_ET1`, ProcessId 100004743530570: PASS.\n- Fresh F `FSCRT_AA_GF_ETF`, ProcessId 100004743530884: PASS, no wrong sentence.\n\n## Tester suggestions (not applied)\n- Suggest a known-good SOURCE; names with trailing or double spaces are risky to pass as `--source`.\n- The log reader prints the '1 rows processed' line under the Tax Code object; say it is expected.\n- Warn not to pick an earlier test record as SOURCE.\n"),
}

C["fp"] = dict(folder="manage-financial-plan-types", code="PJO_MANAGE_FINANCIAL_PLAN_TYPES", name="Manage Financial Plan Types", w=6, t=12, wt=8,
   fpass="fresh_claude_pass: yes (fresh F PASS v1.0.0; worked-example count and primary-forecast flags fixed; fresh R PASS v1.0.1, no wrong sentence)",
   route="FSM CSV (PJO_FINANCIAL_PLAN_TYPE + TRANSLATION + PJO_PLAN_OPTION_GEN_OPT + EXCEL_OPT + SET_ASMT; 3 more files empty), round trip of a non-default plan type; read-back by second export",
   dep="a working non-default financial plan type (SOURCE) and reference set COMMON",
   recs="FSCRT_AA_GF_FP1 (100004743530678, own test); FSCRT_AA_GF_FPF (100004744488636, fresh F (v1.0.0)); FSCRT_AA_GF_FPR (100004744490779, re-test R (v1.0.1))",
   found="Read-only export: 8 CSV files; 6 standard plan types with translation, planning option, Excel option and set rows; currency, rate schedule and budgetary control files empty. Round trip: a cost-only forecast type copied under a new PREFIX name with default, approved and primary flags N.",
   own="Own test FSCRT_AA_GF_FP1: ProcessId 100004743530678; 7 objects processed, 0 failed, IMPORT PASS. Export compare: +1 row in 5 files; removed 0, changed 0: RESULT PASS.",
   fresh="Fresh F FSCRT_AA_GF_FPF (v1.0.0): ProcessId 100004744488636, RESULT PASS. Reported: worked-example count '6 plan types' is out of date after earlier runs; suggestion: primary-forecast flag stays Y. Both applied in v1.0.1 (count note; Step 3 sets PrimaryCostForecastFlag/PrimaryRevForecastFlag N).\nFresh R FSCRT_AA_GF_FPR (v1.0.1): ProcessId 100004744490779, RESULT PASS, no wrong sentence; the export shows FPR with default, approved and primary flags all N.\nOwn read-back in a new export: FP1, FPF, FPR present.",
   notes="PFM batch 08 (sitting 4, AA). Own test PASS on the first try. Fresh F PASS v1.0.0; one out-of-date sentence (worked-example count) fixed and Step 3 now also sets the primary-forecast flags to N (v1.0.1); fresh R PASS v1.0.1 with no wrong sentence. Own read-back: FP1, FPF, FPR in a new export; FPR flags all N. FP1 and FPF keep the source's PrimaryCostForecastFlag Y (4 standard forecast types already have it Y; they are not default or approved).",
   change="## 1.0.1 (2026-12-01, AA)\n- Worked example: the before-count grows by one per earlier run (reported by the fresh F tester).\n- Step 3, Prerequisites and Rules: also set PrimaryCostForecastFlag and PrimaryRevForecastFlag to N (tester suggestion, applied for safety).\n- Re-test R `FSCRT_AA_GF_FPR`, ProcessId 100004744490779: PASS, no wrong sentence.\n\n## 1.0.0 (2026-12-01, AA)\n- First version. Own test `FSCRT_AA_GF_FP1`, ProcessId 100004743530678: PASS.\n- Fresh F `FSCRT_AA_GF_FPF`, ProcessId 100004744488636: PASS.\n\n## Tester suggestions (not applied)\n- Name the worked example's SOURCE in Step 2.\n- Step 2's row filter also matches the GEN_OPT `Name` column (a period name); match child files only on `PJO_FINANCIAL_PLAN_TYPE.Name`.\n")
C["ev"] = dict(folder="manage-event-types", code="PJF_MANAGE_EVENT_TYPES", name="Manage Event Types", w=5, t=10, wt=8,
   fpass="fresh_claude_pass: yes (fresh F PASS v1.0.0; Step 1 wording fixed; fresh R PASS v1.0.1, no wrong sentence)",
   route="FSM CSV (PJF_PROJECT_EVENT_TYPE + TRANSLATION; TAX_CODE empty), rows written in full; revenue category read by REST standardLookups/PJF_REVENUE_CATEGORY; read-back by second export (REST projectEventTypes: 404)",
   dep="an enabled revenue category code (PJF_REVENUE_CATEGORY; seeded ORA_OTHER used; manage-revenue-categories can add one)",
   recs="FSCRT_AA_GF_EV1 (100004743531526, own test); FSCRT_AA_GF_EVF (100004743531761, fresh F (v1.0.0)); FSCRT_AA_GF_EVR (100004744489453, re-test R (v1.0.1))",
   found="Read-only export: 3 CSV files, 0 rows (seeded event types are not exported). Rows written in full: name, description, start date, invoice/revenue flags Y, revenue category read live, other flags N. No REST resource (projectEventTypes: HTTP 404).",
   own="Own test FSCRT_AA_GF_EV1: ProcessId 100004743531526; 2 objects processed, 0 failed, IMPORT PASS. Export compare: type +1, translation +1; removed 0, changed 0: RESULT PASS.",
   fresh="Fresh F FSCRT_AA_GF_EVF (v1.0.0): ProcessId 100004743531761, RESULT PASS. Wrong sentence reported: Step 1 said all files hold 0 rows; on a shared environment earlier test types are listed. Fixed in v1.0.1 (Step 1 and Step 5).\nFresh R FSCRT_AA_GF_EVR (v1.0.1): ProcessId 100004744489453, RESULT PASS, no wrong sentence.\nOwn read-back in a new export: EV1, EVF, EVR present.",
   notes="PFM batch 08 (sitting 4, AA). Own test PASS on the first try with rows written in full. Fresh F PASS v1.0.0; one wrong sentence (Step 1: export is empty) fixed in v1.0.1 with Step 5; fresh R PASS v1.0.1 with no wrong sentence. Own read-back: EV1, EVF, EVR in a new export.",
   change="## 1.0.1 (2026-12-01, AA)\n- Step 1: on a shared environment the export lists event types from earlier imports (reported by the fresh F tester as a wrong sentence). Step 5 wording to match.\n- Re-test R `FSCRT_AA_GF_EVR`, ProcessId 100004744489453: PASS, no wrong sentence.\n\n## 1.0.0 (2026-12-01, AA)\n- First version. Own test `FSCRT_AA_GF_EV1`, ProcessId 100004743531526: PASS.\n- Fresh F `FSCRT_AA_GF_EVF`, ProcessId 100004743531761: PASS.\n\n## Tester suggestions (not applied)\n- List `Total Objects Succeeded: 2` in Step 4.\n- Redirect the Step 2 `rest_call.py` output to a file like the other steps.\n")
k = sys.argv[1]
c = C[k]
d = MOD / c["folder"]
(d / "STATUS.md").write_text("\n".join([
    f"task_code: {c['code']}", f"task_name: {c['name']}", "module: Project Financial Management", "status: tested",
    "filled_by: AA", f"date: {D}", f"minutes_to_write: {c['w']}", f"minutes_to_test: {c['t']}", f"waiting_minutes: {c['wt']}",
    c.get("fpass", "fresh_claude_pass: yes (fresh F PASS v1.0.0, no wrong sentence)"),
    f"route: {c['route']}", f"depends_on: {c['dep']}", f"test_records: {c['recs']}", f"notes: {c['notes']}"]) + "\n", encoding="utf-8")
(d / "CHANGELOG.md").write_text(f"# CHANGELOG: {c['name']}\n\n{c['change']}", encoding="utf-8")
ev = MOD / "evidence" / "batch-08" / c["code"]
ev.mkdir(parents=True, exist_ok=True)
src = "Source: gaps-filled/project-financial-management/" + c["folder"]
(ev / "01_missing.txt").write_text(f"{c['name']} ({c['code']})\nCoverage: route only (FSM CSV route, no FSCR skill). Tracker status before this sitting: open.\n{src}\n", encoding="utf-8")
(ev / "02_found.txt").write_text(c["found"] + f"\n{src}/SKILL.md\n", encoding="utf-8")
(ev / "03_skill.txt").write_text(f"SKILL.md written: {c['folder']}/SKILL.md (placeholders, sign-in, prerequisites, export, build, import, read-back, rules, worked example).\n{src}/SKILL.md\n", encoding="utf-8")
(ev / "04_test_result.txt").write_text(c["own"] + f"\n{src}/STATUS.md\n", encoding="utf-8")
(ev / "05_fresh_test.txt").write_text(c["fresh"] + f"\n{src}/CHANGELOG.md\n", encoding="utf-8")
print("cards", c["folder"])
