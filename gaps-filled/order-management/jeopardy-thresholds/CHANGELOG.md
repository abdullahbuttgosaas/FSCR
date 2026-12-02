# CHANGELOG - Manage Jeopardy Thresholds (DOO_MANAGE_JEOPARDY_THRESHOLDS)

## 2026-12-01 (sitting 2, batch 03)
- Skill written from the live export; own test FSCRT_AK_GF_JT1 (task type FSCRT_AK_GF_TT1, range 0 MINUTES-2 DAYS, score 1005): export 100004743514130, import 100004743513593 (1 row, 0 failed), after-export 100004743506955: 4 new rows, 0 existing changed.
- Fresh test F: FSCRT_AK_GF_JTF (task type FSCRT_AK_GF_TTF, score 1025): task-type check export 100004743514241, export 100004744470994, import 100004743513712, after-export 100004743515684: 4 new rows, 0 changed. PASS, no wrong sentence.
- Tester suggestions, not applied (no wrong step): say the tt/ export folder is separate from before/after; check the --find hit is in the TaskType column; say to replace placeholders in rows.json; 15 chars is the tested length, not a limit; optional check of score/range values in the after-export; keep raw logs private (already said in Notes).
