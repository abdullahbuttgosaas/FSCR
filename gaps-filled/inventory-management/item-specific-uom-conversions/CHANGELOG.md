# CHANGELOG: Manage Item-Specific UOM Conversions

## 2026-12-04 (sitting 5, batch 09)
- Read-only export: INV_UNIT_OF_MEASURE_INTERCLASS_CONVERSION.csv, INV_UNIT_OF_MEASURE_INTRACLASS_CONVERSION.csv; 11 interclass rows before.
- Own test interclass conversion of test item FSCRT_HF_GF_ITM1 (EA to Doz): ProcessId 100004743575338, 0 failed objects; after-export 12 interclass rows, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (item FSCRT_HF_GF_UC1F, ProcessId 100004743575449): PASS. Reported wrong sentence: 'EA (class EA) to Doz (class Dozens)' mixed up class name and code (class name Quantity, code Dozens). Fixed with the exact column values; plus the shared organization fixes.
- Fresh test R (FSCRT_HF_GF_UC1R, ProcessId 100004743573472): PASS. Reported: the export has no organization column for the 'earlier prefix record' hint; order of export vs item creation. Fixed (shared).
- Fresh test R2 (FSCRT_HF_GF_UC1R2, ProcessId 100004744542662): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): add a limit to the prefix-item lookup; grep the target UOM code (e.g. Doz) to keep the listing short.
