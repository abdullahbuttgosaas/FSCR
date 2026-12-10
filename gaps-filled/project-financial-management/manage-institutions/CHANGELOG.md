# CHANGELOG: Manage Institutions

## 1.0.0 (2026-12-08, AA)
- First version (template `scripts/gen/gen_s11_skills.py`). Own test `FSCRT_AA_GF_IN2`, ProcessId 100004743605156: PASS. Earlier tries: FSCRT_AA_GF_IN1 (100004743605023, refused GMS_NO_INSTLOCATION, nothing created).
- First fresh test (stopped session, did not finish, not counted): FSCRT_AA_GF_INF (100004743603638).
- Fresh F: `FSCRT_AA_GF_IN2F`, ProcessId 100004743613765: PASS; reported wrong sentence: no wrong sentence reported by the tester; the owner found Step 4's 'VERIFIED in other tasks of this module' inaccurate (try 1 of this task proved it) and fixed it, so the skill was re-tested.

## 1.0.1 (2026-12-08, AA)
- Fixed: Step 4 now says the refused-row claim was proven by this task's own try 1 (the after-export showed only the final record), not 'in other tasks of this module'.
- Fresh R: `FSCRT_AA_GF_IN2R`, ProcessId 100004744580994: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Send rest_call.py console output to a file in Step 2.
- Step 5: also check StartDateActive=<START> on the location row.
- Use one wait time after a dropped connection (skill 10 minutes, module rule 2).
- R tester: choose a location that existing institutions already use (list them from the before-export).
- R tester: give one bash variable header for every block.
