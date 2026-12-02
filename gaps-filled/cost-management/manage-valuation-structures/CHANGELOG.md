# CHANGELOG

- 2026-12-03 v1.0.0 written by AB from the live export and own test GAPFILL_AB_CM2_VS1 (COMMON, BOTH, EXPENSE, COST_ORG_INV_ORG, VALU), ProcessId 100004744521707.
- 2026-12-03 fresh test F: GAPFILL_AB_CM2_VS2F (COMMON, AUTO, EXPENSE, COST_ORG_INV_ORG, VALU), ProcessId 100004744521725, PASS.
- Notes: own try 1 (type ASSET, ProcessId 100004744525175) refused CST_VSTRC_DUPLICATE_STRUCT_E (same attributes as an existing structure; nothing created), try 2 with type EXPENSE passed; fresh import poll ended in a read timeout (no log saved); log fetched later by ProcessId: Completed successfully, 0 failed.
- Tester suggestions not applied (each would need a re-test): Step 3: say a dropped connection leaves no process log and how to fetch it by ProcessId; counts in Step 1 read as fixed.
