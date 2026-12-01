# CHANGELOG: Manage Statement Cycles

- 2026-11-30 written; own test FSCRT_AM_GF_SC1, import ProcessId 100004743474598: 1 row processed, 0 failed; after-export 1 added, 0 removed or changed.
- 2026-11-30 fresh test 1 (FSCRT_AM_GF_SC1F): FAIL. ProcessId 100004743474614: "Value ... for field Name exceeds the maximum length allowed" (16 characters). Nothing created (after-export 0 added).
  Fixes: Name limit 15 written in the skill and `--max-len Name=15` added to the build step; compare_fsm_exports.py now fails when no row was added.
- 2026-11-30 retest R (FSCRT_AM_GF_SCR): PASS, ProcessId 100004744444277. Tester notes applied: process log holds a user name (new scripts/log_summary.py prints only safe lines); "interval codes" corrected to the IntervalName column; how to find the export file name; python vs python3.
- 2026-11-30 retest R2 (FSCRT_AM_GF_S2R): PASS, ProcessId 100004743489758. Wrong sentence reported and fixed: the Statement Cycle Date object shows "already processed", not 0 rows.
- 2026-11-30 retest R3 (FSCRT_AM_GF_S3R): PASS, ProcessId 100004743468872, no wrong sentence reported.
- Suggestions not applied: mention the metadata XML file in the package list; note that log_summary prints an early "In progress" line; a naming pattern for the 3 free characters; mention rest_read.py (no REST resource exists for this object).
