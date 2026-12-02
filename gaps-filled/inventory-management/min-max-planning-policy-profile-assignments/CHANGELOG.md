# CHANGELOG: Manage Min-Max Planning Policy Profile Assignments

## 2026-12-01 (sitting 4, batch 06)
- Read-only export: min-max planning package (10 CSVs); 3 assignments before.
- Own test FSCRT_HF_GF_MMC1 + FSCRT_HF_GF_MMP1: ProcessId 100004744492041, 0 failed objects; after-export 5 assignments (with the sibling task's row), existing changed 0 when the export-noise column is left out, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Live compare first showed 2 'changed' rows in ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv: proven export noise (CategoryName of id-based criteria differs between two exports with no import in between). compare_fsm_exports.py got an --ignore-col option; the skill uses it for that one column.
- Fresh test F (MMC1F + MMP1F, ProcessId 100004743534801): PASS. Reported: no <org code> placeholder or way to choose an organization; sibling task named ambiguously; package list incomplete; duplicated bullets. Fixed.
- Fresh test R (MMC1R + MMP1F, ProcessId 100004744491776): PASS. Reported: the organization list command was only partly written. Fixed (full command).
- inspect_export.py fixed: --grep now lists EVERY matching row (it stopped at 3 before, which could hide an existing pair; reported by the sibling task's tester).
- Fresh test R2 (MMC1 + MMP1F, ProcessId 100004744492253): PASS, no wrong sentence reported.
- Prerequisite text extended (create a new own profile when every own profile is already paired; re-run Step 1 into an emptied export_before), reported by the sibling task's tester; Fresh test R3 (MMC1F + MMP1R, ProcessId 100004743535484): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): read the ProcessId from the 'Started setup task CSV import process' screen line; say how to pick a free profile in one line.
