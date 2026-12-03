# CHANGELOG - Manage Payables Profile Options

## 2026-11-26 (sitting 2, batch 04)
- Export (ProcessId 100004743462063): option 1, value 1, levels 3 (one user-defined Payables option).
- Judged against the unsafe rule: changing an existing value would affect everyone; the safe way is a NEW
  PREFIX option. Done that way.
- Own test FSCRT_AK_GF_PO1 (SITE value Y; ModuleId read live by REST genericLookups): ProcessId
  100004743457728, 3 rows processed, 0 failed; compare option 1 -> 2, value 1 -> 2, level 3 -> 6 (PRODUCT and
  USER added by Oracle, disabled), removed/changed 0; REST profileOptions 1 item.
- Fresh test F: FSCRT_AK_GF_PO1F, ProcessId 100004743462285, PASS first try (2 -> 3, 2 -> 3, 6 -> 9, REST 1
  item). No wrong sentence.
- Tester suggestions not applied: the log calls the object "Application Profile Value"; say counts rise by
  1/1/3 instead of fixed numbers.
