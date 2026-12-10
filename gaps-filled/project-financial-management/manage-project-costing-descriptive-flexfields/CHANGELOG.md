# CHANGELOG: Manage Project Costing Descriptive Flexfields

## 1.0.0 (2026-12-10, AA)
- First version (template `scripts/gen/gen_s12_skills.py`, builder `scripts/dff_context_package.py`). Own test context `FSCRT_AA_GF_DCS1`, ProcessId 100004744593174: PASS.
- Fresh F: `FSCRT_AA_GF_DCS2F`, ProcessId 100004744596682: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Mention ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT_SEGMENT.csv (1 row, the flexfield's context segment; sent header only, unchanged).
- Add a closing step that checks nothing the skill started is still running.
