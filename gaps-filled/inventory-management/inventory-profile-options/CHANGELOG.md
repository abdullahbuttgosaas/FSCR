# CHANGELOG: Manage Inventory Profile Options

## 2026-12-04 (sitting 5, batch 08)
- Read-only export: FND_APP_PROFILE_OPTION.csv, ORA_FND_APP_PROFILE_OPTION_LEVEL.csv, FND_APP_PROFILE_VALUE.csv; 46 options before.
- Own test FSCRT_HF_GF_IPO1: ProcessId 100004743573072, 0 failed objects; after-export 47 options (+3 level rows, +1 value), only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Judged safe: a NEW profile option of my own that no program reads; existing options and values are never sent (test-and-restore not needed).
- Fresh test F (FSCRT_HF_GF_IPO1F, ProcessId 100004743571804): PASS. A sibling tester reported a wrong sentence shared by all batch 08 skills: '<NAME> must appear ... after `rows added 1`' (the level CSV adds 3). Fixed in the generator ('rows added N'); also the verified name length (16/17, not 15) and the business object name in the log.
- Fresh test R (FSCRT_HF_GF_IPO1R, ProcessId 100004743571851): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): the build helper also prints a lower-case 'wrote <path>' line; read the ProcessId from the 'Started setup task CSV import process' line; check load.zip with inspect_export.py before importing; the placeholder's 'max N characters' is an instruction to stay within the length named in Rules and limits, not a verified Oracle limit.
