# CHANGELOG - Manage Disbursement System Options

## 2026-12-07 (sitting 3, batch 06)
- Export before (ProcessId 100004743596694): IBY_INTERNAL_PAYER.csv 1 row (enterprise, BuName empty).
- Judged: a new BU-level row would change that BU's payments and cannot be removed; the enterprise row is
  shared and has no name -> test-and-restore (old value known, the change creates no other record).
- Builder/compare used with --prefix-exempt IBY_INTERNAL_PAYER.csv (the row has no name).
- Own test: round trip ProcessId 100004743597814 (added 0, changed 0); change SavePaymentFileInDb N -> Y
  ProcessId 100004744567262 (export shows Y); restore -> N ProcessId 100004743597838 (export shows N;
  compare with the first export added 0, removed/changed 0). Window 20:17-20:18.
- Fresh test F: round trip 100004743596749, change 100004744567431 (Y), restore 100004743598077 (N); final
  compare added 0, removed/changed 0. PASS first try, no wrong sentence. Window about 2 minutes.
- Own read-back (final export): SavePaymentFileInDb N, row equal to the first export.
- New helper scripts/test_restore_rows.py (written after this skill; used by the tax reporting options skill).
- Tester suggestions not applied: name test_restore_rows.py in step 2; list the columns the row sends;
  a one-line check of the sign-in time left; mark exit code 1 as expected in step 5 too; the window is
  1-2 minutes (each import/export takes 40-60 s).
