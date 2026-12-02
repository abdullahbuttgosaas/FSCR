# CHANGELOG: Manage Min-Max Planning Classification Groups

## 01/12/2026 (sitting 3, batch 05)
- Read-only export: min-max planning package (10 CSVs); 4 classifications before.
- First try succeeded.
- Own test record FSCRT_HF_GF_MMC1: ProcessId 100004743518951, 0 failed objects; after-export 5 classifications, Default group changed 0, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (FSCRT_HF_GF_MMC1F, ProcessId 100004744477555): PASS. A wrong sentence shared with other skills of this batch was fixed: Step 4 said no REST resource exists (VERIFIED 404) while Rules said none was checked; Step 4 now points to Rules.
- Fresh test R (FSCRT_HF_GF_MMC1R, ProcessId 100004744480396): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): show the full build command with both --keep-parent options; CriteriaValue may be a category code or a numeric id in existing rows; inspect_export shows only 3 sample rows.

## 2026-12-01 (sitting 4, batch 06): fix and re-test
- Same fix as the policy profiles skill: compare command now uses `--ignore-col ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv:CategoryName` (proven export noise of the shared package); "(leave those empty)" reworded to "(send no rows for them)".
- Fresh test R2 (FSCRT_HF_GF_MMC1R2, ProcessId 100004743533806): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): say that CriteriaValue holds a category code for operator 1 and a numeric category id for operator 2; put the --keep-parent options into the build command block; add the script path to the inspect command in the name check.
