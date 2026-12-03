# CHANGELOG - subledger-journal-line-rules
- 01/12/2026 Own live test FSCRT_SS_GF_JL1: FSM ProcessId 4503461, Succeeded 3/3, compare PASS (26 rows, 0 changed).
- 01/12/2026 Fresh test FSCRT_SS_GF_JL1F: ProcessId 4503509, PASS; tester found 1 wrong sentence (the condition file has no JournalLineRuleCode), fixed.
- 01/12/2026 Re-test FSCRT_SS_GF_JL1R: import completed (log: 3/3 objects) before the stop.
- 02/12/2026 JL1R read back: compare `added_prefix_rows=26 removed_or_changed_existing_rows=0 -> PASS`.
