# CHANGELOG: Manage Expenditure Types

## 1.0.0 (2026-12-01, AA)
- First version. Own test `FSCRT_AA_GF_ET1`, ProcessId 100004743530570: PASS.
- Fresh F `FSCRT_AA_GF_ETF`, ProcessId 100004743530884: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Suggest a known-good SOURCE; names with trailing or double spaces are risky to pass as `--source`.
- The log reader prints the '1 rows processed' line under the Tax Code object; say it is expected.
- Warn not to pick an earlier test record as SOURCE.
