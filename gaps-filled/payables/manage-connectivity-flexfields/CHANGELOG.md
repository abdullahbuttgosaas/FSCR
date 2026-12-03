# CHANGELOG - Manage Payment System Connectivity Flexfields

## 2026-11-26 (sitting 2, batch 04)
- Export (ProcessId 100004743457372): 13 CSVs, all EMPTY (no IBY flexfield configured). Read-only export of
  FND_MANAGE_DESCRIPTIVE_FLEXFIELDS (100004743461234): 56 flexfields, no IBY one. REST descriptiveFlexfields
  lists 13 IBY flexfields (application 673) with name, description and delimiter.
- New helper scripts/dff_parent_from_rest.py: puts the parent row, built only from the REST values, into the package.
- Own test IBY_BEPINFO / FSCRT_AK_GF_CTX3 (path B): ProcessId 100004743457637, 2 rows processed, 0 failed.
  After export (100004743460000): context +1; parent and Context Data Element rows appear (created 2021,
  last updated before today = seeded, unchanged); REST name/description/delimiter/LastUpdateDate identical.
- Finding: this task and Manage Disbursement Flexfields export the same scope (all configured IBY flexfields).
- Finding: the import deploys the flexfield (DeploymentDate 14:10:18 = import minute). Skill written with that
  (EnabledFlag N for tests) before the fresh test.
- Fresh test F: FSCRT_AK_GF_CTX3F (EnabledFlag N), path A, ProcessId 100004743462384, PASS (contexts 3 -> 4,
  RESULT OK, EnabledFlag N). No wrong sentence.
- Tester suggestions not applied: note that after one path-B run the flexfield is in scope (path A);
  older test contexts CTX2, CTX2F, CTX3 are enabled (left as found: never edit existing records).
