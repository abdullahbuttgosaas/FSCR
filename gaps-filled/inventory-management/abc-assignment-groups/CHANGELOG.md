# CHANGELOG: Manage ABC Assignment Groups

## 2026-12-01 (sitting 4, batch 06)
- Read-only export: ABC package (4 CSVs); 48 groups, 124 group classes before.
- Own test FSCRT_HF_GF_AAG1: ProcessId 100004744491673, 0 failed objects; after-export 49 groups, 125 group classes, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Fresh test F (FSCRT_HF_GF_AAG1F with set ACS1F and class ABC1F, ProcessId 100004744492166): PASS. Reported: no rule for choosing among several own classes/sets; compare list longer than the added-row count; ProcessId not at the very end of the log file name; duplicated rule bullets. Fixed (choice rule added; compare and ProcessId wording made exact; duplicates removed).
- Fresh test R (FSCRT_HF_GF_AAG1R with set ACS1 and class ABC1R, ProcessId 100004744491765): PASS, no wrong sentence reported (only unclear points, see suggestions).
- Tester suggestions not applied (not errors): say outright that one set may carry several groups (VERIFIED: R reused ACS1); the import log shows no separate class detail line; the import also prints the ProcessId on screen ('Started setup task CSV import process').
