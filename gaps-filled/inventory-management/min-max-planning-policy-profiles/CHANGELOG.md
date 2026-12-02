# CHANGELOG: Manage Min-Max Planning Policy Profiles

## 01/12/2026 (sitting 3, batch 04)
- Read-only export: min-max planning package (10 CSVs); 5 profiles before.
- First try succeeded.
- Own test record FSCRT_HF_GF_MMP1: ProcessId 100004743514361, 0 failed objects; after-export 6 profiles, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (FSCRT_HF_GF_MMP1F, ProcessId 100004743516320): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): the package builder prints nothing or a lower-case "wrote" path line; "StatusCode: (no result yet)" progress lines are normal; the compare lists the parent code next to a child code.

## 2026-12-01 (sitting 4, batch 06): fix and re-test
- A tester of Policy Profile Assignments found that this skill's compare lacked the export-noise column of the shared min-max package (ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv CategoryName differs between two exports with no import in between), so the compare could FAIL with no real change. Fixed: compare command now uses `--ignore-col ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv:CategoryName` with an explanation; "(leave those empty here)" reworded to "(send no rows for them)".
- Fresh test R2 (FSCRT_HF_GF_MMP1R2, ProcessId 100004743535426): PASS, no wrong sentence reported.
- Also used as a prerequisite by a tester: FSCRT_HF_GF_MMP1R (ProcessId 100004744492281), PASS.
- Tester suggestions not applied (not errors): the import log shows only the assignment detail line with 0 rows for a profile load (the export compare is the proof); 18-character names load; list all ten package CSVs.
