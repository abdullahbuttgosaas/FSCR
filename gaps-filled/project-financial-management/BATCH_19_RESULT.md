# Project Financial Management, batch 19 result (AB, sitting 8)

Prefix `GAPFILL_AB_PF19_`. Descriptive flexfield tasks (one new disabled context with one text segment each).

## Time log (2026-12-05, PC)

| Step | Minutes |
|---|---|
| Writing, own tests and fresh tests (working; estimates by batch share) | 55 |
| Waiting (exports, imports, sub-agent runs; sign-in not counted) | 30 |

Sign-in came back at once (cached browser session), so no sign-in time. Fresh tests ran as sub-agents.

## Table

| Task | Status | Flexfield | Test records / ProcessIds |
|---|---|---|---|
| ORA_GMS_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS | tested | GMS_AWARD_HEADERS_DFF | PF19_GM 100004744544181; fresh FSCRT_AB_GF_GMF 100004744548419 |
| PJB_MANAGE_PROJECT_BILLING_DESCRIPTIVE_FLEXFIELDS | tested | PJB_INVOICE_HEADERS_FLEX | PF19_BL 100004744545188; fresh BLF 100004744545882 |
| PJO_MANAGE_PROJECT_CONTROL_DESCRIPTIVE_FLEXFIELDS | tested | PJO_PROJECT_PROGRESS_DFF | PF19_PC 100004743573935; fresh PCF 100004744548402 |
| PJC_MANAGE_PROJECT_COSTING_DESCRIPTIVE_FLEXFIELDS | tested (try 2) | PJC_EXP_ITEMS_DESC_FLEX | try 1 ATTRIBUTE15 refused FND-2637 (100004744546343); PF19_CS2 100004743573964; fresh CSF 100004744543441 |
| PJF_MANAGE_PROJECT_NOTE_DESCRIPTIVE_FLEXFIELDS | tested | ZMM_NOTE_DFF | PF19_NT 100004744543324; fresh NTF 100004744547091 |
| Total | 5 tested | | |

## Problems and findings
- The task exports of Grants, Billing, Control and Costing are empty (0 rows): the flexfield's own row is read by REST (`descriptiveFlexfields`) and passed to `dff_context_package.py --parent-json`. In Git Bash set `MSYS_NO_PATHCONV=1` for `rest_call.py`, else it fails with 'Invalid HTTPS authority'.
- A column must be registered for the flexfield: ATTRIBUTE15 is refused for `PJC_EXP_ITEMS_DESC_FLEX` (FND-2637, nothing created); ATTRIBUTE10 works.
- Each task covers several flexfields; one flexfield per task was used and proved by the read-back export.
- Fresh testers' suggestions (not applied, none caused a failure) are on each CHANGELOG.

## What is left
Nothing in this batch. Next: see MODULE_RESULT.md.
