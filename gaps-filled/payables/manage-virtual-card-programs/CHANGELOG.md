# CHANGELOG - Manage Virtual Card Programs

## 2026-12-07 (sitting 3, batch 06)
- Export before (ProcessId 100004744565995): programs 0, usages 0. REST virtualCardPrograms: not found.
- Lookups read live: issuer BANK; card type SINGLE_USE (MULTI_USE disabled); purpose SUP_INV_PMT.
- Own test FSCRT_AK_GF_VC1 (BANK, SINGLE_USE, an existing US bank, header only): ProcessId
  100004744566263, 1 row processed, 0 failed, first try. Compare: 0 -> 1, usage 0, removed/changed 0.
  BankName and HomeCountry empty in the export after.
- Fresh test F: FSCRT_AK_GF_VC1F, import ProcessId 100004744567712, PASS first try (1 -> 2, RESULT OK).
  No wrong sentence.
- Own read-back (final export): VC1 and VC1F present (BANK, SINGLE_USE).
- Tester suggestions not applied: add --cols to the read-back inspect (who-columns are already hidden by
  inspect_export.py); write the counts as "before N, after N+1"; say the Usage object's "already processed"
  log line and "Total Objects Processed: 2" are normal; --grep matches substrings.
