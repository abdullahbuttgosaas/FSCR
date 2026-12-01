# CHANGELOG - autopost-criteria-sets
- 26/11/2026 Own live test FSCRT_SS_GF_AP1 (disabled): FSM ProcessId 4489748, Succeeded 2/2, compare PASS.
- Fresh test FSCRT_SS_GF_AP1F: ProcessId 4489795, PASS. Fixes: python3; full read-back commands; name-check wording ("no `row:` line"); ZIP check before import; "1 rows" in the log vs 2 loaded explained.
- Re-test FSCRT_SS_GF_AP1R: ProcessId 4489830, PASS, no wrong sentence. Name check then moved after the export (ordering error found in the reversal-set skill, same pattern here) -> wording change -> re-test.
- Re-test FSCRT_SS_GF_AP2R: ProcessId 4489863, PASS, no wrong sentence.
- Tester suggestions not applied: leave out LastUpdateLogin too (inspect_export.py now hides it); one ZIP per folder assumed; --stamp-now dates differ from server dates; name limit unchecked beyond 16.
