# CHANGELOG: Manage Financial Plan Types

## 1.0.1 (2026-12-01, AA)
- Worked example: the before-count grows by one per earlier run (reported by the fresh F tester).
- Step 3, Prerequisites and Rules: also set PrimaryCostForecastFlag and PrimaryRevForecastFlag to N (tester suggestion, applied for safety).
- Re-test R `FSCRT_AA_GF_FPR`, ProcessId 100004744490779: PASS, no wrong sentence.

## 1.0.0 (2026-12-01, AA)
- First version. Own test `FSCRT_AA_GF_FP1`, ProcessId 100004743530678: PASS.
- Fresh F `FSCRT_AA_GF_FPF`, ProcessId 100004744488636: PASS.

## Tester suggestions (not applied)
- Name the worked example's SOURCE in Step 2.
- Step 2's row filter also matches the GEN_OPT `Name` column (a period name); match child files only on `PJO_FINANCIAL_PLAN_TYPE.Name`.
