# CHANGELOG - suspense-accounts
- 01/12/2026 Own live test (source FSCRT_SS_GF_JS1, category FSCRT_SS_GF_JC1): FSM ProcessId 4504073, Succeeded 1/1, compare PASS (1 row, 0 changed). Session stopped before the skill was finished.
- 02/12/2026 Skill finished. Fresh test SU1F (JS1F/JC1F): ProcessId 4507101, Succeeded 1/1, compare PASS.
- Fixes after SU1F: inspect_export needs --rows/--match to show rows (wrong sentence); copy the ledger's Other/Other default row explicitly (code took the first row); --match is a substring match; wording of the "never keep Other/Other" rule; CcidSegments description.
- 02/12/2026 Re-test SU1R (JS1R/JC1R): ProcessId 4507129, Succeeded 1/1, compare PASS (1 row, 0 changed). No wrong sentence. Suggestions not applied: name the ledger (kept generic), import time 1-2 minutes.
