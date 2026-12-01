# Changelog: Manage Trend Indicators (GoSaaS gap fill)

- 1.0.0 (2026-12-01, AB): written after own test `GAPFILL_AB_PF5_TI1` ProcessId 100004744482927 (PASS on the first try). Fresh F `GAPFILL_AB_PF5_TI2F` ProcessId 100004744487420: PASS; READBACK PASS codes 6->7; compare PASS (added only TI2F); no wrong sentence.
- Tester suggestions not applied: first REST read timed out once (WinError 10060), re-run fixed it: add a retry line for REST reads; stop the Step 2 block when a read rc is not 0; show MEANING/DESC defaults as shell variables
