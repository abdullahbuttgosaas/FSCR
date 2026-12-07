# Changelog: Manage Labor Costing Rules

## v1.0.0 (2026-12-05, AB, sitting 7)
- Skill written and tested live: tested.
- Own record: GAPFILL_AB_PF18_LC2 (ProcessId 100004743574260).
- Batch 18. Try 1 (CostingMethod only) was refused: 'You must provide a value for the CostingMethod attribute' (ProcessId 100004744542397); try 2 passed with the lookup columns LookupType, LookupCode, Meaning also filled.
- Earlier tries: try 1 refused (nothing created).
- Fresh test: yes (fresh F PASS, wording fixed, fresh R PASS) Records: GAPFILL_AB_PF18_LC1 (refused, 100004744542397); GAPFILL_AB_PF18_LCF (100004743574632, fresh F); GAPFILL_AB_PF18_LCR (100004744543156, fresh R). F found a confusing code-name sentence and a counts sentence: fixed, R passed. Suggestions not applied: '0 or more rule rows'; rest_call can run from any folder.
