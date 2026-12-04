# Project Financial Management, batch 20 result (AB, sitting 8)

Prefix `GAPFILL_AB_PF20_`. Descriptive flexfield tasks (one new disabled context with one text segment each).

## Time log (2026-12-05, PC)

| Step | Minutes |
|---|---|
| Writing, own tests and fresh tests (working; estimates by batch share) | 60 |
| Waiting (exports, imports, sub-agent runs; sign-in not counted) | 35 |

Sign-in came back at once (cached browser session), so no sign-in time. Fresh tests ran as sub-agents.

## Table

| Task | Status | Flexfield | Test records / ProcessIds |
|---|---|---|---|
| ORA_PJT_MANAGE_TASK_DESCR_FLEX | tested | PJF_TASK_STRUCTURE_DFF | PF20_TK 100004743573981; fresh TKF 100004744543424 |
| ORA_PJR_MANAGE_DESCRIPTIVE_FLEXFIELDS | tested | PJR_RESOURCE_REQUEST_DFF (ATTRIBUTE_CHAR columns) | PF20_RM 100004744543359; fresh RMF 100004744545865 |
| PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD | failed | PROJECTS_STD_COST_COLLECTION | 3 tries refused FND-2637: 100004744546382, 100004744547022, 100004744544967 |
| PJC_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD_EXPENSES | failed | PROJECTS_STD_COST_COLLECTION | 100004744546411, 100004744546428, 100004744548048 |
| ORA_GMS_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD | failed | PROJECTS_STD_COST_COLLECTION | 100004744544648, 100004744544743, 100004744545583 |
| Total | 2 tested, 3 failed | | |

## Problems and findings
- The 3 standard cost collection tasks all load into one flexfield, `PROJECTS_STD_COST_COLLECTION`. Oracle refused 7 different columns (ATTRIBUTE10, ATTRIBUTE1, ATTRIBUTE5, ATTRIBUTE_CHAR1, ATTRIBUTE_CHAR2, ATTRIBUTE_CHAR5, PJC_ATTRIBUTE1) with FND-2637 'not a registered column'; nothing was created. Oracle's docs and the REST describe do not name its columns. Next step: one person makes one context with one segment on the screen, exports, and copies the segment's `ColumnName`; then Steps 3 to 5 of the three skills (written in full) can be run. The other 3 tasks of the family (Inventory, Payables, Purchasing) will hit the same blocker.
- A ZIP built from another task's export is refused with HTTP 400 (my own slip once: nothing imported, no try used).
- Task DFF and Foundation DFF share `PJF_TASK_STRUCTURE_DFF`; each has its own test context.

## What is left
The Inventory, Payables and Purchasing standard cost collection tasks (same blocker).
