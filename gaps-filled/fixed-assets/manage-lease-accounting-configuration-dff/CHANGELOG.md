# Changelog

- 2026-12-02 v1.0.0 written and tested by AB (batch 02).
- Own try 1: ProcessId 100004744500128 refused, FND-2637 (ATTRIBUTE15 not a column of the lease table); nothing created.
- Own try 2 GAPFILL_AB_F2_CX2 / SG2 on ATTRIBUTE_CHAR1: ProcessId 100004744500187, 3 rows 0 failed; compare RESULT PASS; DEPLOYED unchanged.
- Fresh test GAPFILL_AB_F2_CX2F: ProcessId 100004743540755, RESULT PASS. No wrong sentence.
- Tester suggestions not applied (no wrong sentence): say a column already used by a segment of another context may be reused (VERIFIED accepted); describe the second-run case (DFF already in the export: no taken-from line, parent and context-segment files added 0); pre-import check of new.zip key fields; mark --parent-json as used only when the export has no row for DFF; print the new segment ColumnName and ValueSetCode in Step 4; note the segment row is EnabledFlag Y while the context is N.
