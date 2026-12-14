# CHANGELOG - Manage Tax Reporting and Withholding Tax Options

## 2026-12-07 (sitting 3, batch 06)
- Export before (ProcessId 100004744566184): AP_SYSTEM_PARAMETER.csv 21 BU rows (124 columns),
  ZX_CONFIGURATION_OWNER_TAX_OPTIONS.csv 7 rows. No REST resource.
- Judged: the BU options rows exist and have no name; a new BU would be a long chain -> test-and-restore
  on one BU (old values known; the change creates no other record).
- New helper scripts/test_restore_rows.py (round trip / change / restore rows from the export; --also for
  paired columns).
- Own test (BU 1): round trip 100004744567388 (0/0).
  - try 1 CombinedFilingFlag Y alone, ProcessId 100004743598067: refused AP_DEPENDENT_MANDATORY_PTO; restore
    100004744567476; compare 0/0.
  - try 2 IncomeTaxRegionFlag Y alone, ProcessId 100004743598095: refused AP_DEPENDENT_DISABLE_TAX; restore
    100004743596785; compare 0/0.
  - try 3 both Y, ProcessId 100004744567615 (export Y, Y); restore 100004743598168 (N, N); final compare
    0/0.
- Fresh test F (BU 2): round trip 100004743598187 (0/0); change 100004744567700 REFUSED
  AP_PMT_TERM_SETUP_INCOMPLETE "The set assignment for payment term Immediate isn't complete for this
  business unit"; restore 100004743597970; final compare 0/0. FAIL caused by BU 2's data. Tester reported
  WRONG sentences: "Both Y together is accepted." (depends on the BU) and that the round trip "proves" the
  row is updated (an unchanged row skips the full validation).
- Fixes: prerequisite 2 now says "accepted on a BU with complete reference data"; new prerequisite 3 (full
  validation runs only on a real change; the known refusal; use another BU); step 3 says the round trip does
  not prove the change will pass; step 4 says a refused change still needs restore and step 5 (FAIL).
- Retest R (BU 1): round trip 100004743598247, change 100004744568031 (Y, Y), restore 100004744566342
  (N, N); final compare 0/0. PASS, no wrong sentence.
- Own read-back (final export): all AK BUs N, N, region empty; both CSVs equal to the first export.
- Tester suggestions not applied: a way to check the sign-in time left; read ProcessIds from
  <label>_processid.txt; check "0 failed" in step 4; add IncomeTaxRegion to the --cols lists.
