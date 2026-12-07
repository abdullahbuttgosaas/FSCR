# CHANGELOG: Manage Contract Interaction Standard Lookups

## 1.0.0 (2026-12-07, AA)
- First version (tested lookup skill `manage-source-applications` (`scripts/gen/gen_s10_lookups.py`)). Own test `FSCRT_AA_GF_CI1`, ProcessId 100004744569287: PASS.
- Fresh F: `FSCRT_AA_GF_CIF`, ProcessId 100004743601887: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Step 1 says 3 files but the count command lists only the 2 CSV files; say the XML is not counted.
- Add a later-run example row (before 1 + N rows, compare shows 1 added).
- Say lookup_type_row.py prints nothing on success (its output goes into TYPEROW).
