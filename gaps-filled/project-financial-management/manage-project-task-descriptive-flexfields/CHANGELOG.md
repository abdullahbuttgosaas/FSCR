# Changelog: Manage Project Task Descriptive Flexfields

## 1.0.0 (2026-12-05, AB, batch 20)
- Written from the export of this task, REST and Oracle's answers. Own tries:
  - Try 1 ATTRIBUTE5: ProcessId 100004743573981, 3 rows, PASS (the export showed ATTRIBUTE1 and ATTRIBUTE2 already used by other contexts)
- Fresh tests: FSCRT_AB_GF_TKF (ProcessId 100004744543424, fresh F)
- Tester notes: Fresh F passed first run. Suggestions not applied (no failure, no wrong sentence): state the expected row counts of the Case B before-export; say plainly that two contexts may use the same column; grep -c exits 1 when it prints 0 (expected); the builder prints a mixed-slash path (cosmetic); give a ready variable block per step.
