# CHANGELOG - Manage Reporting Entities

## 2026-12-07 (sitting 3, batch 05)
- Export before (ProcessId 100004743597232): 1 entity, 2 balancing lines. No REST resource
  (payablesReportingEntities / reportingEntities fail).
- Helpers: build_fsm_package.py and compare_fsm_exports.py got an opt-in --prefix-exempt FILE.csv for child
  rows keyed only by a new parent's non-name key (the line rows here). Default behaviour unchanged.
- Own test FSCRT_AK_GF_RE1 (BU with an entity already, a different US location, balancing value 02 not used
  by that BU): ProcessId 100004744564854, 1 row processed, 0 failed, first try. Compare: 1 -> 2, 2 -> 3,
  removed/changed 0.
- Fresh test F: FSCRT_AK_GF_RE1F (another BU of the same ledger, location US NY Buffalo, balancing value 01),
  import ProcessId 100004744566155, PASS first try (2 -> 3, 3 -> 4, RESULT OK). No wrong sentence.
  Finding: the same balancing value under a different BU of the same ledger was accepted (VERIFIED by F).
- Own read-back (final export): entities 1 -> 3, lines 2 -> 4, existing entity unchanged.
- Tester suggestions not applied: mark the worked-example counts as "at that time"; add a snippet that
  counts balancing values; state the cross-BU reuse finding in the skill (kept here to avoid an untested
  wording change); rest_read --fields does not limit the saved file.
