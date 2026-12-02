# CHANGELOG: Manage Shipping Exceptions

## 28/11/2026 (sitting 2, batch 03)
- Read-only export: WSH_EXCEPTION_DEFINITION.csv; 33 definitions before.
- First try succeeded.
- Own test record FSCRT_HF_GF_EXC1: ProcessId 100004744442387, 0 failed objects; after-export 34 definitions, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (FSCRT_HF_GF_EXC1F, ProcessId 100004744442477): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): the package builder prints nothing or a lower-case "wrote" path line; --grep with no match prints only headers and counts; worked-example counts are historical; the ModuleId is also visible in the export (kept the REST read because ids are read live); shipping exceptions export has an extra empty ExceptionName column (left empty, VERIFIED loads).

## 01/12/2026 (sitting 3, batch 05)
- Known wrong sentence found by a batch 05 tester in the shared template: Step 4 said "No REST resource exists for this object (VERIFIED: the obvious resource names return HTTP 404)" while Rules says shippingExceptions exists (it holds logged exceptions). Step 4 now points to Rules.
- Fresh test R (FSCRT_HF_GF_EXC1R, ProcessId 100004743520335): PASS, no wrong sentence reported. Suggestions not applied: name the extra empty ExceptionName column; placeholder max length 30 is a GUESS.
