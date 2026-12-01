# CHANGELOG - journal-reversal-criteria-sets
- 26/11/2026 Own live test FSCRT_SS_GF_RV1: FSM ProcessId 4489747, Succeeded 2/2, compare PASS (157 rows: header + one line per category).
- Fresh test FSCRT_SS_GF_RV1F: ProcessId 4489799, PASS. Fixes: python3; full read-back commands; added_prefix_rows depends on the live category count (not fixed); "added other" explained (a category created by someone else in between adds a line to every set); method C marked VERIFIED as a stored value.
- Re-test FSCRT_SS_GF_RV1R: ProcessId 4489833, PASS. Wrong sentence reported: the name check (Prerequisite 3) used the export of a later section. Fixed: the name check now sits right after the export.
- Re-test FSCRT_SS_GF_RV2R: ProcessId 4489862, PASS, no wrong sentence.
- Earlier history (module test, 20/11/2026): ReversalPeriodCode/ReversalDateCode values we guessed were refused; NO_DEFAULT works.
- Tester suggestions not applied: redirect export console output (it prints the path with the environment name); give `--query "limit=500"` to count categories; explain HeaderFlag/SecurityFlag; category name vs key.
