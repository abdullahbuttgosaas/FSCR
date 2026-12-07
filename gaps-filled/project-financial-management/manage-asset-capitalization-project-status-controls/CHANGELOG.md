# CHANGELOG: Manage Asset Capitalization Project Status Controls

## 1.0.0 (2026-12-07, AA)
- First version (template `scripts/gen/gen_s10_skills.py` + `s10_tasks.py`). Own test `FSCRT_AA_GF_STA1`, ProcessId 100004744569225: PASS.
- Fresh F: `FSCRT_AA_GF_STAF`, ProcessId 100004744569375: PASS; reported wrong sentence: DESC was used in Step 3 but not defined under Placeholders; Step 2 did not say which of several user statuses to prefer.

## 1.0.1 (2026-12-07, AA)
- Fixed: DESC added under Placeholders; Step 2 now says to prefer a non-test user status (not a record of an earlier run).
- Fresh R: `FSCRT_AA_GF_STAR`, ProcessId 100004743599925: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Say in Step 1 that the before-export already lists records of earlier runs.
- R tester: add a tie-break when two user DRAFT statuses match (e.g. prefer Suspended).
- R tester: say the 'A total of 1 rows' line sits under Project Next Allowable Status.
