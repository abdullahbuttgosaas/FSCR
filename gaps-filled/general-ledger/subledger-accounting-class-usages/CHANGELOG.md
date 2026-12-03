# CHANGELOG - subledger-accounting-class-usages
- 01/12/2026 Own test try 1 FSCRT_SS_GF_CU1 (child rows only, under an existing class usage): ProcessId 4504075 reported Succeeded but the log shows 0 rows processed ("Parent row is missing"); compare CHECK, nothing created or changed.
- 01/12/2026 Own test try 2 FSCRT_SS_GF_CU2 (whole new class usage): ProcessId 4504094, Succeeded; read back 02/12: compare PASS (4 rows, 0 changed).
- 02/12/2026 Skill written from the run files. Fresh test FSCRT_SS_GF_CU3F: ProcessId 4507114, Succeeded 3/3, compare PASS (4 rows, 0 changed). No wrong sentence.
- Small fix: full path for inspect_export.py in the read back. Suggestions not applied: separate assignment code wording; name/description limits still GUESS.
