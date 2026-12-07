# CHANGELOG: Manage Default Interest Rate Schedule on Project Types

## 1.0.0 (2026-12-07, AA)
- First version (template `scripts/gen/gen_s10_skills.py` + `s10_tasks.py`). Own test `FSCRT_AA_GF_PTI1`, ProcessId 100004744569318: PASS.
- Fresh F: `FSCRT_AA_GF_PTIF`, ProcessId 100004744570097: PASS; reported wrong sentence: the export was said to list only capital project types (it lists every type, so 'listed' does not prove a capital type); '17 rows, all empty' and 'no other type has a schedule' read as fixed facts; the worked example said 'NAME free' and Step 4 said 'try again with a NEW name' (copied from the create template).

## 1.0.1 (2026-12-07, AA)
- Fixed: the export lists every project type (not only capital ones); Step 2 now checks the capital flag in the Capitalization Options export; counts and 'no other type changed' worded as growing facts; worked example 'NAME listed' and Step 4 'import the same row again'.
- Fresh R: `FSCRT_AA_GF_PTIR`, ProcessId 100004743603160: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Check the capital flag against the Capitalization Options export (applied in v1.0.1).
- R tester: list the builder's first line (RateSchName '' -> '<SCHED>') in Step 3.
- R tester: say which values to use when making NAME (grouping ALL, cost type R) and that Step 2 adds two exports.
