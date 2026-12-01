# CHANGELOG - intercompany-transaction-types
- 26/11/2026 Own live test FSCRT_SS_GF_IT1 (15 characters, disabled): FSM ProcessId 4489804, Succeeded 1/1, compare PASS.
- Fresh test FSCRT_SS_GF_IT1F: ProcessId 4489832, FAILED: JBO-27040 "Value ... for field TrxTypeCode exceeds the maximum length allowed" (16 characters). Nothing was created (compare added 0). Cause: the skill wrongly said 16 characters loaded. Fix: limit stated as 15 (VERIFIED), example shortened, build uses --max-len 15; name check moved after the export.
- Re-test FSCRT_SS_GF_ITR (15 characters): ProcessId 4489864, PASS, no wrong sentence.
- Tester suggestions not applied: mask user-name columns in read-back (inspect_export.py now hides them); full script path in the ZIP check line; export console output prints the environment name.
