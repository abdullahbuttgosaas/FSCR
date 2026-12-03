# CHANGELOG - Manage Transmission Configurations

## 2026-11-26 (sitting 2, batch 03)
- Export (ProcessId 100004743458964): 27 protocols, 261 parameters, 36 configurations, 176 values (+ translations).
- Own test FSCRT_AK_GF_TC1 (FILE_PULL, FULL_FILE_PATH): import ProcessId 100004743459617, 0 failed (log counts
  the copied protocol). After export ProcessId 100004743460401: configuration +1, translation +1, values +1,
  protocol/parameters changed 0.
- Fresh test F: FSCRT_AK_GF_TC1F, import ProcessId 100004743459951, PASS first try (37 -> 38, values
  177 -> 178, RESULT OK). No wrong sentence.
- Tester suggestions not applied: give the exact sign-in command and a validity check; quote the whole builder
  output line (it also ends with "; all other CSVs header only"); say the 6 other FILE_PULL parameters are
  optional; add --cols to inspect examples; say which start date to use; state the maximum name length
  (unknown; 16 works); say "status (unknown)" is normal.
