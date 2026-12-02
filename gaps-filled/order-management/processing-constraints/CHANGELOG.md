# CHANGELOG - Manage Processing Constraints (DOO_MANAGE_PROCESS_CONSTRAINTS)

## 2026-12-01 (sitting 2, batch 03)
- Try 1 (FSCRT_AK_GF_PC1 with 15-character record set / rule set names): import 100004743514304. Header loaded (disabled); record set and rule set refused DOO_CNTRS_SHRT_NAME_LENGTH 'up to 7 characters'. After-export 100004743515612: 2 prefix rows (header + translation), 0 changed.
- A try 2 that referenced Oracle's seeded record set was stopped by the session's permission check before it ran; the user then chose own 7-character names.
- build_fsm_package.py: new --own-code option (user-approved short codes count as own rows; every other row still needs the prefix).
- Try 2: record set AKGFRS1, rule set AKGFVT1 (STATUS_CODE = FSCRT_AK_GF_ST1), PC1 header re-sent unchanged as parent: import 100004743519623 (3 detail objects, 0 failed); after-export 100004744475513: 9 prefix rows + 1 record-set column row vs the first export, 0 existing changed.
- Fresh test F: FSCRT_AK_GF_PCF / AKGFRSF / AKGFVTF in one package: status export 100004744476866, export 100004744476935, import 100004744478005 (12 objects, 0 failed), after-export 100004743519913: 9 prefix rows + 1 own column row, 0 changed; tester confirmed EnabledFlag N and one-day dates. PASS, no wrong sentence.
- Tester suggestions, not applied: other status CSVs also show 1 row on --find <ST>; import_task.sh interim lines are harmless; a full first package shows 12 objects; 15 chars is the tested length; how to check the base language; ProcessIds are not in time order; repeat the cleanup rule.
