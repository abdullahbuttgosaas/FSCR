# CHANGELOG - subledger-sources
- 01/12/2026 Own live test FSCRT_SS_GF_SO1: FSM ProcessId 4504074, Succeeded 1/1, compare PASS (2 rows, 0 changed). Session stopped before the skill was finished.
- 02/12/2026 Skill finished. Fresh test FSCRT_SS_GF_SO1F: ProcessId 4507105, Succeeded 1/1, compare PASS (2 rows, 0 changed).
- Fixes after SO1F: false sentence "The export holds no customer-owned sources" (loaded test sources look like seeded ones) replaced; full path for inspect_export.py in read back step 3.
- Suggestions not applied (no error): --match is a substring match; 30-character limit still GUESS.
- 02/12/2026 Re-test FSCRT_SS_GF_SO1R: ProcessId 4507135, Succeeded 1/1, compare PASS (2 rows, 0 changed). Tester found 2 factual slips that did not affect any step (CST is Cost Management; 'Custom sources' not 'Customer sources'), fixed. Suggestions not applied: placeholder filling, name convention.
