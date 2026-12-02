# Changelog

- 2026-12-02 v1.0.0 written and tested by AB (batch 02); builder dff_context_package.py copied from cash-management.
- Own test GAPFILL_AB_F2_CX1 / SG1 on FA_BONUS_RULES ATTRIBUTE15: ProcessId 100004743540053, 3 rows 0 failed; compare context and segment added 1, RESULT PASS; deployment DEPLOYED unchanged.
- Fresh test GAPFILL_AB_F2_CX1F: ProcessId 100004744500284, RESULT PASS (second-run path: DFF already in the export). No wrong sentence.
- Tester suggestions not applied (no wrong sentence): say a column already used by a segment of another context may be reused (VERIFIED accepted); describe the second-run case (DFF already in the export: no taken-from line, parent and context-segment files added 0); pre-import check of new.zip key fields; mark --parent-json as used only when the export has no row for DFF; print the new segment ColumnName and ValueSetCode in Step 4; note the segment row is EnabledFlag Y while the context is N.
