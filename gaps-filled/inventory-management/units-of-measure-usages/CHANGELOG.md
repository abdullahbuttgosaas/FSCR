# CHANGELOG: Manage Units of Measure Usages

## 2026-12-04 (sitting 5, batch 09)
- Read-only export: ORA_UNIT_OF_MEASURE_USAGE.csv; 3 usages before.
- Own test usage of test item FSCRT_HF_GF_ITM1: ProcessId 100004744542244, 0 failed objects; after-export 4 usages, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Prerequisite: test item FSCRT_HF_GF_ITM1 created by REST itemsV2 POST in the item master and the test organization (HTTP 201 each; 'Each' as UOM was refused with EGP-2776160, the code EA worked).
- Fresh test F (item FSCRT_HF_GF_UU1F, ProcessId 100004743574289): PASS. Reported (shared by the 5 item skills): no way to choose an organization; unused <TODAY> placeholder. Fixed.
- Fresh test R (FSCRT_HF_GF_UU1R, ProcessId 100004743575475): PASS. Reported (shared): the hint 'an organization used by an earlier prefix record in the export' cannot be followed in the written order (export comes later) and some exports have no organization column. Fixed: prefix-item REST lookup and an explicit Order note (run Step 1 first).
- Fresh test R2 (FSCRT_HF_GF_UU1R2, ProcessId 100004744543036): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): add &limit=200 to the prefix-item lookup (default page 25); move the Order note to the top of Prerequisites; say why storage subinventories are asked for (only the defaults and consumption skills need them).
