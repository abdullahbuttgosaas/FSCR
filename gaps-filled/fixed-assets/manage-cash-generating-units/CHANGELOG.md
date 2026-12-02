# Changelog

- 2026-12-02 v1.0.0 written and tested by AB (batch 04).
- Own test GAPFILL_AB_F4_CG1 (first meant as a proof try for a missing book): ProcessId 100004744498671, 1 row 0 failed; compare 0 -> 1, RESULT PASS. Oracle does not validate BookTypeCode.
- Fresh test GAPFILL_AB_F4_CG1F: ProcessId 100004744499796, RESULT PASS (1 -> 2). Tester reported a wrong sentence: the shared line said the export CSV holds CreatedBy / LastUpdatedBy (this file has only 4 columns).
- v1.0.1: that line replaced for this task; Prerequisite 1 names the FA_MANAGE_ASSET_BOOK export and its 3 book files. the generator got a task-specific replace line.
- R re-test GAPFILL_AB_F4_CG2R: ProcessId 100004744497840, RESULT PASS (2 -> 3). No wrong sentence.
- Tester suggestions not applied: full asset book export command; print Description in Step 4; say n is whatever Step 1 printed; one-line check that CGU is not in the export; exit-code checks; note each test leaves a lasting disabled CGU.
