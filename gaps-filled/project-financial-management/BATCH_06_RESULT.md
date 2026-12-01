# Project Financial Management, batch 06 result (AB, sitting 3)

5 tasks: burden cost codes, project class categories, enterprise project codes, enterprise task codes (one shared package) and cross project comparison graph types (a system-level lookup: test-and-restore by REST). Prefix `GAPFILL_AB_PF6_`. All 5 tested.

## Time log

Batch 06 ran side by side with batch 05; the shared time log is in `BATCH_05_RESULT.md` (sitting 3, 19:40 to 20:25). Batch 06 own tests: 19:52 to 20:01; Enterprise Task Codes after Enterprise Project Codes (same package and export scope), fresh tests in the same order.

## Table

| Task | Status | Route | Own test (ProcessId) | Fresh test | Write / test / wait min |
|---|---|---|---|---|---|
| PJF_MANAGE_BURDEN_COST_CODES | tested | FSM CSV PJF_IND_COST_CODE (export compare) | GAPFILL_AB_PF6_BC1 (100004744485833) | BC2F (100004744487374) PASS | 3 / 4 / 4 |
| PJF_MANAGE_CLASS_CATEGORIES | tested | FSM CSV PJF_PROJECT_CLASS_CATEGORY + translation (export compare) | GAPFILL_AB_PF6_CC1 (100004744484669) | CC2F (100004743527617) PASS | 4 / 4 / 4 |
| PJT_MANAGE_ENTERPRISE_PROJECT_CODES | tested | FSM CSV enterprise code, slot TEXT_ATTR02, ObjectType PJF_STRUCTURES, disabled | GAPFILL_AB_PF6_EP1 (100004743527423) | EP2F slot TEXT_ATTR04 (100004744486420) PASS | 5 / 5 / 5 |
| PJT_MANAGE_ENTERPRISE_TASK_CODES | tested | FSM CSV enterprise code, slot TEXT_ATTR03, ObjectType PJF_TASKS, disabled | GAPFILL_AB_PF6_ET1 (100004743527546) | ET2F slot TEXT_ATTR05 (100004743527652) PASS | 4 / 4 / 4 |
| PJS_MANAGE_CROSS_PROJECT_COMPARISON_GRAPH_TYPES | tested | REST PATCH test-and-restore of one seeded code's Description (CSV refused) | TIMECARDS + marker GT1, restored (CSV tries 100004744486066, 100004743527509 refused) | F GT2F (NONBILLABLE_COST) PASS, 1 wrong sentence fixed; R GT3R (EFFORT) on v1.0.1 PASS | 10 / 10 / 8 |
| | | | | **Total** | **26 / 27 / 25** |

## Problems and findings

- **Class categories:** the import log lists 3 business objects; its last count line is "0 rows" (the empty code files), so `read_import_log.py` prints a false `IMPORT: FAIL` while `Total Objects Failed: 0`. The export compare is the proof (as for Expenses audit rules). The skill says so; the fresh tester saw the same and passed.
- **Class category kept invisible:** every flag N and `AllTypesValidFlag=N`, so no project type and no project sees it.
- **Enterprise project and task codes share one package and one list of slots** (both exports give the same files and rows). `ObjectType` decides the kind (log: Project Code vs Project Task Code). Each test takes one TEXT slot for good (disabled, no CSV delete): own tests used TEXT_ATTR02 and 03, fresh testers TEXT_ATTR04 and 05, so TEXT_ATTR04 and 05 are proven to exist. Testers running at the same time could pick the same slot: run these two one after the other (done here).
- **First after-export of enterprise project codes gave no ZIP;** the re-run worked (read-only rule).
- **Graph types (level S):** the CSV cannot change any code of this system type. Try 1: the type row unchanged from REST (`RestAccessSecured=AUTH`, which imports fine on level E/U types) gave `FND-7103 ... value AUTH for attribute REST Access Secured is invalid`. Try 2: the same with that column empty gave `ORA-01407 cannot update ... to NULL`. Both processed 0 rows; a REST check after try 1 proved nothing changed. Try 3 (route change): REST PATCH of `lookupCodes/TIMECARDS` Description worked (HTTP 200); restored about one minute later; new helper `restore_check.py` proved only TIMECARDS changed and all 10 codes and the type row match the first read. The fresh F tester found one wrong sentence (`.out` "ends with" HTTP 200: it is the second-last line); fixed in v1.0.1 and the R re-test passed with no wrong sentence. Final own REST read: all 10 codes equal the first read.
- No REST resource for burden cost codes, class categories or enterprise codes (HTTP 404 on 7 names): export compare is the proof.

## What is left

Nothing in this batch. All 5 tasks are tested; no retest is pending.
