# CHANGELOG: Manage Regulatory Authority for Product Recall

## 28/11/2026 (sitting 2, batch 03)
- Read-only export: ORA_RECALL_REGULATORY_AUTHORITY.csv; 0 rows before.
- Try 1 ProcessId 100004743467199: FND_CMN_INVALID_ATTRB_API_SERV "The value of the attribute BusinessUnitId isn't valid" (BusinessUnitShortCode empty); nothing created. Fix: BusinessUnitShortCode = the business unit name, read by REST.
- Own test record FSCRT_HF_GF_RA1: ProcessId 100004743467217, 0 failed objects; after-export 1 row, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (FSCRT_HF_GF_RA1F): PASS after one refused try inside the test (ProcessId 100004744443333, SCH_PHONE_NUM_ERROR for a phone with a dash; nothing created), final ProcessId 100004744443346. Reported wrong sentences, fixed: Step 4 said no REST resource exists although recallRegulatoryAuthorities does; the Phone placeholder did not say digits only; the business unit query needed an org code the tester did not have.
- Fresh test R (FSCRT_HF_GF_RA1R, ProcessId 100004744442540): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): the package builder prints nothing or a lower-case "wrote" path line; --grep with no match prints only headers and counts; worked-example counts are historical; the ModuleId is also visible in the export (kept the REST read because ids are read live); shipping exceptions export has an extra empty ExceptionName column (left empty, VERIFIED loads).
