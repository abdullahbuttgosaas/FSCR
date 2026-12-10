# CHANGELOG: Manage Project Foundation Descriptive Flexfields

## 1.0.0 (2026-12-10, AA)
- First version (template `scripts/gen/gen_s12_skills.py`, builder `scripts/dff_context_package.py`). Own test context `FSCRT_AA_GF_DPF1`, ProcessId 100004744594628: PASS.
- Fresh F: `FSCRT_AA_GF_DPF2F`, ProcessId 100004744597056: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Mention ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT_SEGMENT.csv (2 rows in this two-flexfield export; unchanged).
- Step 2: say what to expect when the chosen flexfield has no global segments (the list then shows only the other flexfield's rows).
- Tester used DFF PJF_TASK_STRUCTURE_DFF (the own test used PJF_PROJECTS_DESC_FLEX): both flexfields of the task are proven.
