# CHANGELOG: Manage Milestones

## 1.0.0 (2026-12-07, AA)
- First version (tested lookup skill `manage-source-applications` (`scripts/gen/gen_s10_lookups.py`)). Own test `FSCRT_AA_GF_MS1`, ProcessId 100004744569269: PASS.
- Fresh F: `FSCRT_AA_GF_MSF`, ProcessId 100004744569338: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Print the CustomizationLevel in Step 2 (lookup_type_row.py checks it silently).
- Say to run the code-count command in the same Bash call as the variables.
- Add a final clean-up check (no FSCR processes, port 8765 free).
