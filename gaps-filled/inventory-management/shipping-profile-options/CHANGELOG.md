# CHANGELOG: Manage Shipping Profile Options

## 2026-12-04 (sitting 5, batch 08)
- Read-only export: FND_APP_PROFILE_OPTION.csv, ORA_FND_APP_PROFILE_OPTION_LEVEL.csv, FND_APP_PROFILE_VALUE.csv; 4 options before.
- Own test FSCRT_HF_GF_SPO1: ProcessId 100004743571619, 0 failed objects; after-export 5 options (+3 level rows, +1 value), only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Judged safe: a NEW profile option of my own; existing options and values are never sent.
- Fresh test F (FSCRT_HF_GF_SPO1F, ProcessId 100004743574132): PASS. Reported wrong sentence: 'rows added 1' (the level CSV adds 3). Fixed.
- Fresh test R (FSCRT_HF_GF_SPO1R, ProcessId 100004743573220): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): pass the run folder to the ModuleId one-liner as an argument; add the expected 1/3/1 build output.
