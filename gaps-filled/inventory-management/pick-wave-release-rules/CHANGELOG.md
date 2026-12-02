# CHANGELOG: Manage Pick Wave Release Rules

## 2026-12-01 (sitting 4, batch 06)
- Read-only export: WSH_PICKING_RULE.csv; 27 rules before.
- Own test FSCRT_HF_GF_PWR1: ProcessId 100004743535106, 0 failed objects; after-export 28 rules, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (FSCRT_HF_GF_PWR1F, ProcessId 100004743535144): PASS. Reported wrong sentence: 'Check your own rule names live; each command must return count 1' (the only command checks the organization). Fixed. Also clarified how to choose the organization, the start date (server one day behind), AutodetailPrFlag default, duplicated rule bullets removed.
- Fresh test R (FSCRT_HF_GF_PWR1R, ProcessId 100004743535195): PASS. Reported: an organization's rule may have an empty staging subinventory (org 002); the 16-character length note was outdated (17 loaded). Fixed.
- Fresh test R2 (FSCRT_HF_GF_PWR1R2, ProcessId 100004743535281): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): say whether rule names seen on an earlier pick wave rule are enough without checking their own exports; mention the package builder's lower-case 'wrote <path>' line in the privacy note.
