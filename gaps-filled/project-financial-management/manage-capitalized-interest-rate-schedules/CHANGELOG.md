# CHANGELOG: Manage Capitalized Interest Rate Schedules

## 1.0.0 (2026-12-07, AA)
- First version (template `scripts/gen/gen_s10_skills.py` + `s10_tasks.py`). Own test `FSCRT_AA_GF_CIS1`, ProcessId 100004744568913: PASS.
- Fresh F: `FSCRT_AA_GF_CISF`, ProcessId 100004743603003: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Say the one 'A total of 1 rows were processed' line sits under the Multiplier object even though it got 0 rows.
- ProcessIds are not issued in order on this environment (the tester thought the example id was a typo).
- Note that a shared environment already shows rows of earlier runs.
