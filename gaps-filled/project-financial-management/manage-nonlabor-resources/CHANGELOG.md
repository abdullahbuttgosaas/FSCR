# CHANGELOG: Manage Nonlabor Resources

## 1.0.0 (2026-12-04, AA)
- First version (template of sitting 7, `scripts/gen/gen_s7_skills.py` + `s7_tasks.py`). Own test `FSCRT_AA_GF_NL2`, ProcessId 100004743571336: PASS. Earlier tries: FSCRT_AA_GF_NL1 (100004743568602, try 1: PJF_NLR_EXP_TYPE_NOT_USAGES, type had classes OT/ST, nothing created); prerequisite FSCRT_AA_GF_ETU1 (100004743569773, refused: PJF_EXPTYPE_AT_LEAST_ONE_SET, source had no COMMON set, nothing created); prerequisite FSCRT_AA_GF_ETU2 (100004743570448, class USG, created).
- Fresh F: `FSCRT_AA_GF_NLF`, ProcessId 100004743572222: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Say near the top that a shared environment's export already holds earlier test rows (the 'Counts grow' note covers it).
- Filter long listings by PREFIX; send rest_call.py console output to a file.
- List the CSV columns in the export's own header order.
- Say that read_import_log.py exits with code 1 when it prints the false IMPORT: FAIL.
