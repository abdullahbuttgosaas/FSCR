# CHANGELOG - Manage Interest Rates

## 2026-11-26 (sitting 2, batch 03)
- Export (ProcessId 100004743460346): AP_INTEREST_PERIOD.csv 1 row (StartDate, EndDate, AnnualInterestRate;
  no name/code column). REST probe payablesInterestRates: error (no resource).
- Judged against the unsafe rule: a new period cannot carry the FSCRT_AK_ name (no text column) and becomes a
  permanent row of the single global rate table (no delete allowed), so it cannot be put back;
  test-and-restore does not apply (it adds, it does not change an existing value). Nothing loaded.
- SKILL.md written in full from the export and Oracle's docs (build/import/read-back labelled GUESS).
