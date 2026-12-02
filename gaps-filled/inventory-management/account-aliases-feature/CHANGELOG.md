# CHANGELOG: Account Aliases

## 2026-12-01 (sitting 4, batch 07)
- Read-only export: INV_ACCOUNT_ALIAS.csv (same package as Manage Account Aliases); 6 aliases before.
- Own test alias B in an existing test organization, Description FSCRT_HF_GF_AA2: ProcessId 100004744494008, 0 failed objects; after-export 7 aliases, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Same package as Manage Account Aliases; tests ran one after the other.
- Try 1: alias A in an organization on another chart of accounts refused (FND_VS_VAL_NOT_IN_LIST on the company segment and DistributionAccount required, ProcessId 100004743536509); export confirmed nothing created. Try 2: alias B in an organization whose existing alias gives a valid account: ProcessId 100004744494008, OK.
- Skill written with the fixes already found by the Manage Account Aliases testers.
- Fresh test F (alias C, Description FSCRT_HF_GF_AA2F, ProcessId 100004743535947): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): which account to copy when an organization's aliases use different accounts (either worked); list values without printing raw REST JSON. Free (organization, value) pairs in the two organizations used are now all taken.
