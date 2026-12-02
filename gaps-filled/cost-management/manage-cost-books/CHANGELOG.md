# CHANGELOG

- 2026-12-03 v1.0.0 written by AB from the live export and own test GAPFILL_AB_CM2_BK1, ProcessId 100004743560021.
- 2026-12-03 fresh test F: GAPFILL_AB_CM2_BK2F, ProcessId 100004744525218, PASS.
- Notes: fresh import poll ended in a read timeout (no log saved); log fetched later by ProcessId: Completed successfully, 0 failed.
- Tester suggestions not applied (each would need a re-test): Step 3 does not say that a dropped connection leaves no process log (check_import_log.py then fails on the glob) or how to fetch the log by ProcessId; Step 4 should repeat the 'export again into a new folder' rule; counts in Step 1 read as fixed.
