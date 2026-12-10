# CHANGELOG: Manage Reporting Resource Breakdown Structures

## 1.0.0 (2026-12-08, AA)
- First version (template `scripts/gen/gen_s11_skills.py`). Own test `FSCRT_AA_GF_RBS1`, ProcessId 100004744570401: PASS.
- First fresh test (stopped session, did not finish, not counted): FSCRT_AA_GF_RBSF (100004743605354).
- Fresh F: `FSCRT_AA_GF_RBS2F`, ProcessId 100004743613710: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Step 2: filter out earlier PREFIX records and personal 'Default - ...' RBSs automatically.
- Write the one-line Python checks with single quotes inside, or as helper scripts.
- Use one wait time after a dropped connection; ProcessIds are not issued in order (the tester read the example id as a typo).
