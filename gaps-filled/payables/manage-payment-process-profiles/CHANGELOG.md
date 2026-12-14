# CHANGELOG - Manage Payment Process Profiles

## 2026-12-07 (sitting 3, batch 06)
- Export before (ProcessId 100004744564912): 112 profiles (107 seeded, 5 not), 9 CSVs; usage 458 rows. A
  payment-method-specific usage row puts the code in ApplicableValueTo (seen on a working profile).
- New task script scripts/clone_ppp_rows.py (clone one profile, rename, usage = one payment method).
- Own test FSCRT_AK_GF_PPP1 (clone of a non-seeded printed profile, usage = FSCRT_AK_GF_PM1 only):
  ProcessId 100004744567148, 1 row processed, 0 failed, first try. Compare: 8 CSVs +1, usage +4,
  removed/changed 0. REST paymentProcessProfilesLOV: 1 item, PRINTED, Active.
- Fresh test F: FSCRT_AK_GF_PPP1F (usage FSCRT_AK_GF_PM1F), import ProcessId 100004743598048, PASS first
  try (113 -> 114, usage 462 -> 466, RESULT OK; REST 1 item Active). No wrong sentence. The tester's first
  read-only export hit "Connection reset by peer" and was simply rerun.
- Own read-back: REST lists PPP1 and PPP1F (PRINTED, Active).
- Tester suggestions not applied: add ProcessingType PRINTED to the source rule (electronic non-seeded
  profiles with custom formats were not tried); filter the prerequisite 3 listing to SeededFlag N; say an
  own earlier test profile is a fine source; say a dropped export may simply be rerun (read only); retry in
  gf_export.py on connection reset.
