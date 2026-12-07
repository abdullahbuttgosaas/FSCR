# CHANGELOG: Manage Burden Schedules

## 1.0.0 (2026-12-07, AA)
- First version (template of sitting 7 (`scripts/gen/gen_s9_skills.py` + `s9_tasks.py`)). Own test `FSCRT_AA_GF_BSC3`, ProcessId 100004744568387: PASS. Earlier tries: FSCRT_AA_GF_BSC1 (100004744567958, no hierarchy columns: PJF_IRS_INVALID_ORG_HIERARCHY, nothing created); FSCRT_AA_GF_BSC2 (100004744567988, hierarchy without start organization: PJF_IRS_INVALID_START_ORG, nothing created).
- Fresh F: `FSCRT_AA_GF_BSCF`, ProcessId 100004744568436: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Say which structure to pick when Step 2 lists several test structures (your own; any one).
- Say the before-export may already hold the worked-example schedule.
