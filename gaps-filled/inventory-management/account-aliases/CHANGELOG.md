# CHANGELOG: Manage Account Aliases

## 2026-12-01 (sitting 4, batch 07)
- Read-only export: INV_ACCOUNT_ALIAS.csv; 5 aliases before.
- Own test alias A in an existing test organization, Description FSCRT_HF_GF_AA1: ProcessId 100004743533974, 0 failed objects; after-export 6 aliases, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Try 1: alias value FSCRT_HF_GF_AA1 refused (FND_VS_VAL_NOT_IN_LIST, ProcessId 100004743533931); export confirmed nothing created. Diagnosis: the alias segment is validated against the alias key flexfield's value set (found by a read-only export of INV_MANAGE_INVENTORY_ACCOUNT_ALIAS_KEY_FLEXFIELD: value set of the enabled structure instance), which has a 10-character maximum, so a prefix value cannot exist. Try 2: an existing value (A) not yet used in that organization, prefix in Description: ProcessId 100004743533974, OK.
- Fresh test F (alias C, Description FSCRT_HF_GF_AA1F, ProcessId 100004744492398): PASS. Reported: instance vs structure value set unclear; rows with Segment1 text and empty AliasConcatenatedSegments; free pairs may run out; whose 'today'. Fixed (value-set source, which column counts, run-out advice; generic: server date note, compare list wording, name-check count line, ProcessId on screen).
- Fresh test R (alias B, Description FSCRT_HF_GF_AA1R, ProcessId 100004743535913): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): say to ignore the structure-level EnabledFlag; skip organizations whose aliases have no account; check StartDateActive/EndDateActive of the values. Free (organization, value) pairs in the two organizations used are now all taken: the next tester needs another organization.
