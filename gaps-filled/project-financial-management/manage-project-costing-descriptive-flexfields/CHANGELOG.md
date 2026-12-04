# Changelog: Manage Project Costing Descriptive Flexfields

## 1.0.0 (2026-12-05, AB, batch 19)
- Written from the export of this task, REST and Oracle's answers. Own tries:
  - Try 1 ATTRIBUTE15: ProcessId 100004744546343, refused FND-2637 (not a registered column), nothing created
  - Try 2 ATTRIBUTE10: ProcessId 100004743573964, 3 rows, PASS
- Fresh tests: FSCRT_AB_GF_CSF (ProcessId 100004744543441, fresh F)
- Tester notes: Fresh F passed first run. Suggestions not applied (no failure, no wrong sentence): state the expected row counts of the Case B before-export; say plainly that two contexts may use the same column; grep -c exits 1 when it prints 0 (expected); the builder prints a mixed-slash path (cosmetic); give a ready variable block per step.
