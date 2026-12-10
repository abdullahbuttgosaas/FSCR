# CHANGELOG: Manage Project Task Descriptive Flexfields

## 1.0.0 (2026-12-10, AA)
- First version (template `scripts/gen/gen_s12_skills.py`, builder `scripts/dff_context_package.py`). Own test context `FSCRT_AA_GF_DTK1`, ProcessId 100004743628433: PASS.
- Fresh F: `FSCRT_AA_GF_DTK2F`, ProcessId 100004744592155: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Mention ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT_SEGMENT.csv (1 row, the flexfield's context segment; sent header only, unchanged).
- Step 2: say what to do when there are no global segments (any column the other test contexts use is safe).
