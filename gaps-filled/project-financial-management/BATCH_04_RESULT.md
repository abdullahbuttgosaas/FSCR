# Project Financial Management, batch 04 result (AB, sitting 2)

5 tasks: 4 standard lookups (Grants award types; Project Foundation burden cost base types, revenue categories, service types) and 1 table with a translation row (expenditure categories). Prefix `GAPFILL_AB_PF4_`. All 5 tested.

## Time log

Batch 04 ran side by side with batch 03; the shared time log is in `BATCH_03_RESULT.md` (sitting 2, 19:05 to 19:24).

## Table

| Task | Status | Route | Own test (ProcessId) | Fresh F (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| ORA_GMS_MANAGE_AWARD_TYPES | tested | FSM CSV standard lookup ORA_GMS_AWARD_TYPE + REST read | GAPFILL_AB_PF4_AT1 (100004744483669) | AT2F (100004744485423) PASS | 2 / 4 / 4 |
| PJF_MANAGE_BURDEN_COST_BASE_TYPES | tested | FSM CSV standard lookup PJF_COST_BASE_TYPE + REST read | GAPFILL_AB_PF4_BT1 (100004744482406) | BT2F (100004744483874) PASS | 2 / 4 / 4 |
| PJF_MANAGE_REVENUE_CATEGORIES | tested | FSM CSV standard lookup PJF_REVENUE_CATEGORY + REST read | GAPFILL_AB_PF4_RV1 (100004743527224) | RV2F (100004744484568) PASS | 2 / 4 / 4 |
| PJF_MANAGE_SERVICE_TYPES | tested | FSM CSV standard lookup PJF_SERVICE_TYPE + REST read | GAPFILL_AB_PF4_ST1 (100004743527185) | ST2F (100004744482578) PASS | 2 / 4 / 4 |
| PJF_MANAGE_EXPENDITURE_CATEGORIES | tested | FSM CSV PJF_EXPEND_CATEGORY + translation (export compare) | GAPFILL_AB_PF4_EC1 (100004743527248) | EC2F (100004744485437) PASS | 4 / 4 / 4 |

No R re-tests were needed: every fresh tester passed and reported suggestions only, no wrong sentence.

## Problems and findings

- **Empty seeded types:** `ORA_GMS_AWARD_TYPE` and `PJF_SERVICE_TYPE` had 0 codes (level E); a first new code was accepted, like award purpose codes in batch 02.
- **`PJF_COST_BASE_TYPE`** seeded codes contain a space (`INDIRECT COST`); the skill says so. Our codes use underscores.
- **Expenditure categories** (`PJF_EXPEND_CATEGORY` + `_TRANSLATION`) imported on the first try with `StartDateActive`. The export already held records of other people (one name ends with a space). No REST resource found (`expenditureCategories`, `projectExpenditureCategories`, `expenditureCategoriesLOV`: HTTP 404).

## What is left

Nothing in this batch. All 5 tasks are tested.
