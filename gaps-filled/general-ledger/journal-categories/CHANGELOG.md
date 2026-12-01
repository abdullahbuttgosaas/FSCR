# CHANGELOG - journal-categories
- 26/11/2026 Own live test FSCRT_SS_GF_JC1: FSM ProcessId 4489746, Succeeded 1/1, compare PASS, REST journalCategoriesLOV found it.
- 26/11/2026 Fresh test FSCRT_SS_GF_JC1F: ProcessId 4489802, PASS.
- Fixes after JC1F (tester reports): python -> python3; sign-in only when no valid token; export file name pattern `<RUN>/before/*.zip` and its environment-name warning; full read-back commands with the exact PASS line; N -> N+1 instead of fixed counts; new side effect noted (a new category adds a line to every reversal criteria set, VERIFIED by the reversal-set fresh test).
- 26/11/2026 Re-test FSCRT_SS_GF_JC1R: ProcessId 4489831, PASS. Tester claim "the ZIP check printed only row counts" was checked and is not true (the command prints the `row:` lines); no change.
- Helper change: inspect_export.py now hides CreatedBy/LastUpdatedBy/LastUpdateLogin values.
- Tester suggestions not applied (no error): REST output shows `DisallowMjeFlag: null`; name/description length limits still GUESS; add a command to check the reversal-set side effect.
- Records read back by the filler with REST (FSCRT_SS_GF_JC1, JC1F, JC1R: count 3).
