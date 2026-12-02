# CHANGELOG: Manage Ship Confirm Rules

## 28/11/2026 (sitting 2, batch 03)
- Read-only export: WSH_SHIP_CONFIRM_RULE.csv; 7 rules before.
- First try succeeded.
- Own test record FSCRT_HF_GF_SCR1: ProcessId 100004743468045, 0 failed objects; after-export 8 rules, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (FSCRT_HF_GF_SCR1F, ProcessId 100004744444031): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): the package builder prints nothing or a lower-case "wrote" path line; --grep with no match prints only headers and counts; worked-example counts are historical; the ModuleId is also visible in the export (kept the REST read because ids are read live); shipping exceptions export has an extra empty ExceptionName column (left empty, VERIFIED loads).
