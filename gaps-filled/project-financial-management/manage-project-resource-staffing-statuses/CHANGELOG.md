# CHANGELOG: Manage Project Resource Staffing Statuses

## 1.0.0 (2026-12-04, AA)
- First version (template of sitting 7, `scripts/gen/gen_s7_skills.py` + `s7_tasks.py`). Own test `FSCRT_AA_GF_SS1`, ProcessId 100004743570535: PASS.
- Fresh F: `FSCRT_AA_GF_SSF`, ProcessId 100004743571381: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Say near the top that a shared environment's export already holds earlier test rows (the 'Counts grow' note covers it).
- Filter long listings by PREFIX; send rest_call.py console output to a file.
- List the CSV columns in the export's own header order.
