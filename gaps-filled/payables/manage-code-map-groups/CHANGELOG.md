# CHANGELOG - Manage Code Map Groups

## 2026-11-26 (sitting 2, batch 03)
- Export (ProcessId 100004743457358): group 2, field 2, translation 2, field value 4 rows (seeded BAI2 / EDIFACT groups).
- Own test FSCRT_AK_GF_CM1 (CE_BALANCE_CODE, 010 -> OPBD): import ProcessId 100004744435709, 1 row processed,
  0 failed. After export ProcessId 100004743459648: every CSV +1 (translation by Oracle), removed/changed 0.
- Fresh test F: FSCRT_AK_GF_CM1F, import ProcessId 100004743460618, PASS first try (group 3 -> 4, field 3 -> 4,
  value 5 -> 6, translation 3 -> 4, RESULT OK). No wrong sentence.
- Tester suggestions not applied (no wording change, so no retest needed): state the maximum code length
  (unknown; 16 works); make the uniqueness grep an exact match; move the uniqueness check after Export;
  add a sign-in validity check; list the normal "already processed" log lines; explain ReturnInputFlag;
  verify several value pairs; say that test groups stay (no delete route).
