# CHANGELOG: Policy Profile Assignments

## 2026-12-01 (sitting 4, batch 06)
- Read-only export: min-max planning package (10 CSVs, same as the Manage task); 3 assignments before.
- Own test FSCRT_HF_GF_MMC1R + FSCRT_HF_GF_MMP1: ProcessId 100004743535116, 0 failed objects; after-export 5 assignments (with the sibling task's row), existing changed 0 when the export-noise column is left out, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Same package as Manage Min-Max Planning Policy Profile Assignments; tests ran one after the other.
- Fresh test F (MMC1F + MMP1, ProcessId 100004743533728): PASS. Reported wrong sentence: '--grep <text> lists every row containing that text' (the helper stopped at 3 rows). Fixed in inspect_export.py (now prints every match plus a count line).
- Fresh test R (MMC1R + MMP1R, ProcessId 100004744492301; created prerequisite profile FSCRT_HF_GF_MMP1R, ProcessId 100004744492281): PASS. Reported: no branch for 'every own profile already paired', 're-run Step 1' leaves two zips; the profile and classification skills' compare lacked the noise column. Fixed here and in those two skills (both re-tested R2: PASS).
- Fresh test R2 (MMC1 + MMP1R2, ProcessId 100004743533876): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): read the ProcessId from the 'Started setup task CSV import process' screen line; the shared prefix means other testers' prefix records also show up.
