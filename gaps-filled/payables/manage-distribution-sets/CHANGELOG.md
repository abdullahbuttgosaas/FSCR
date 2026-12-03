# CHANGELOG - Manage Distribution Sets

## 2026-11-26 (sitting 2, batch 04)
- Export (ProcessId 100004743460607): AP_DISTRIBUTION_SET.csv 19, AP_DISTRIBUTION_SET_LINE.csv 40.
- Try 1 FSCRT_AK_GF_DSET1 (100% line, no EnterpriseId): ProcessId 100004743461156 refused, AP_AT_LEAST_ONE_CHILD
  "You must define at least 1 detail record" (the line was not attached). Nothing created (later exports).
- Try 2 round trip of an existing one-line skeleton set as FSCRT_AK_GF_DSET2 (EnterpriseId kept): ProcessId
  100004743461178, OK; compare set 19 -> 20, line 40 -> 41, removed/changed 0.
- Try 3 FSCRT_AK_GF_DSET3 = try 1 + EnterpriseId (one change): ProcessId 100004743461221, OK; compare 20 -> 21,
  41 -> 42; REST payablesDistributionSets percentage 100. Cause proven: EnterpriseId required.
- Fresh test F: FSCRT_AK_GF_DSET1F, ProcessId 100004743460909, PASS (21 -> 22, 42 -> 43, REST 1 item).
- Fix after F (tester, wrong sentence): "segment values separated by line breaks" -> each of the 30 slots is
  FOLLOWED by a line break (30 in total); copy the cell with a script.
- Retest R: FSCRT_AK_GF_DSET1R, ProcessId 100004743457590, PASS (22 -> 23, 43 -> 44, REST 1 item), no wrong sentence.
- Tester suggestions not applied: say "skip sign-in if the export works"; note "Total Objects Processed" 2;
  inspect_export --grep prints the file total in "showing N of M".
