# CHANGELOG: Manage Item Transaction Defaults

## 2026-12-04 (sitting 5, batch 09)
- Read-only export: INV_ITEM_LOCATOR_DEFAULT.csv; 13 defaults before.
- Own test default of test item FSCRT_HF_GF_ITM2 (storage subinventory, type 2): ProcessId 100004743574233, 0 failed objects; after-export 14 defaults, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Try 1 (item ITM1 not enabled for transactions) refused: INV_MATRX_ITEM_NOTTRANSACTABLE, ProcessId 100004743573259. Created FSCRT_HF_GF_ITM2 with MaterialTransactionEnabledFlag (REST). Try 2 (a disabled subinventory) refused: INV_INSTP_ACTIV_STRG_SUB, ProcessId 100004743571877. Exports after each refusal confirmed nothing created. Try 3 with an active storage subinventory: ProcessId 100004743574233, OK.
- Fresh test F (FSCRT_HF_GF_ITD1F, ProcessId 100004743571926): PASS. Reported: organization choice, the subinventory read placed after the prerequisite, check output overwritten, the worked example did not name the try-3 item. Fixed.
- Fresh test R (FSCRT_HF_GF_ITD1R, ProcessId 100004743571980): PASS. Reported wrong sentence: 'one row per organization, item and default type' (existing rows also vary by locator). Fixed; plus the shared Order fix.
- Fresh test R2 (FSCRT_HF_GF_ITD1R2, ProcessId 100004743575560): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): the meaning of DefaultType values stays GUESS; SubinventoryType comes back as a string; add a limit to the prefix-item lookup.
