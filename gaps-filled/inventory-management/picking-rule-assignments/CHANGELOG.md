# CHANGELOG: Manage Picking Rule Assignments

## 2026-12-01 (sitting 4, batch 06)
- Read-only export: ORA_INV_RULE.csv, ORA_INV_RULE_TRANSLATION.csv, INV_RULE_SELECTION_CRITERION.csv; 18 assignments before.
- Own test assignment of FSCRT_HF_GF_PR1 (seq 901, disabled): ProcessId 100004743533439, 0 failed objects; after-export 19 assignments, rules changed 0, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (rule FSCRT_HF_GF_PR1F, ProcessId 100004743533522): PASS. Reported: the example sequence 901 was already used; no way given to list all assignments of an organization; organization choice unclear; duplicated rule bullets. Fixed (inspect_export.py now lists every --grep match; skill gives the listing command and the choice rule).
- Fresh test R (rule FSCRT_HF_GF_PR1R, ProcessId 100004744491754): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): merge the repeated name-check text; read the ProcessId from the 'Started setup task CSV import process' screen line.
