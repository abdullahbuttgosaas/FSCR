# CHANGELOG - Create Payment Process Request Templates

## 2026-12-07 (sitting 3, batch 05)
- Export before (ProcessId 100004743597400): 4 templates; currency group 1, source group 1, other groups 0.
  REST paymentProcessRequestTemplates: 404.
- Own test FSCRT_AK_GF_PPR1 (copy of a minimal existing template, all selections ALL): ProcessId
  100004744564951, 1 row processed, 0 failed, first try. Compare: 4 -> 5, other CSVs +0, removed/changed 0.
- Fresh test F: FSCRT_AK_GF_PPR1F, import ProcessId 100004744564970, PASS first try (5 -> 6, RESULT OK).
  No wrong sentence.
- Own read-back (final export): PPR1 and PPR1F present, all selections ALL; nothing else changed.
- Tester suggestions not applied: ship a copy script; a source-row rule when several qualify (skip rows with
  InactiveDate); note that "ProcessCompletedFlag: True" is normal; give the maximum name length.
