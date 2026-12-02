# Changelog

- 2026-12-02 v1.0.0 written and tested by AB (batch 02). Builder profile_user_value_package.py extended with --option-json and --levels-json (parent row and levels from REST when the export has none).
- Own test: ORA_FA_ENABLE_GASB34 USER=Y for GAPFILL_AB_B11_U1, ProcessId 100004744497317, 2 rows 0 failed; REST user values 0 -> 1, SITE [] unchanged.
- Fresh test v1.0.0 GAPFILL_AB_B11_U2F: ProcessId 100004744500303, PASS (1 -> 2). Tester reported wrong sentences: export said to hold no option (it holds 1 option + 3 level rows after an import); Step 2 expected line; builder docstring about audit columns.
- v1.0.1: both export cases described, Step 2 expected line conditional, full levels list, docstring fixed. R re-test GAPFILL_AB_B11_U3R: ProcessId 100004744497726, PASS (2 -> 3). Tester reported: n was never printed; approval sentence asked for a record name (none here); builder error output not masked.
- v1.0.2: Prerequisite 3 prints the count n; own approval sentence (OPTION, USER, VALUE); Step 2 pipe 2>&1 | sed. Own test user GAPFILL_AB_B11_U4R created (no roles, reserved example.com address) for the next re-test.
- R re-test v1.0.2 GAPFILL_AB_B11_U4R: ProcessId 100004743540956, PASS (user values 3 -> 4, SITE [] unchanged). No wrong sentence.
- Tester suggestions not applied: send every rest_call.py output to a file; print hasMore after; say PRODUCT shows enabled N; builder could print "parent row copied from export"; date formats differ between export and REST (2015/08/31 vs 2015-08-31).
