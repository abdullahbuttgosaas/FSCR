# CHANGELOG: Manage Contract Party Role and Contact Sources

## 1.0.0 (2026-12-07, AA)
- First version (template `scripts/gen/gen_s10_skills.py` + `s10_tasks.py`). Own test `FSCRT_AA_GF_PR1`, ProcessId 100004743601696: PASS.
- Fresh F: `FSCRT_AA_GF_PRF`, ProcessId 100004744570016: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Redirect the Step 2 rest_call.py output to a file and check rc=0, like the other calls.
- Say the before-export already lists sources of earlier runs.
- ProcessIds are not issued in order on this environment (the tester read the example ids as a mistake).
- Prerequisite skill: also list the Total Objects lines.
