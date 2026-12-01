# Project Financial Management, batch 05 result (AB, sitting 3)

5 tasks: 3 standard lookups of level U (Project Performance Reporting: KPI categories, status indicators, trend indicators) and 2 tables with a translation row (Project Execution: deliverable types, issue types). Prefix `GAPFILL_AB_PF5_`. All 5 tested.

## Time log (sitting 3, batches 05 and 06 ran side by side)

| Time | Step |
|---|---|
| 19:40 | start: read CONTEXT, MODULE_RESULT, cards; picked the 10 tasks suggested by sitting 2 |
| 19:43 to 19:44 | sign-in (waiting, not task time) |
| 19:44 to 19:45 | 10 read-only exports in parallel (all ZIP) |
| 19:46 to 19:47 | REST reads of the 4 lookup types (3 level U, graph types level S) and REST name probes for the tables (all HTTP 404) |
| 19:48 to 19:52 | batch 05: 5 own loads, REST read-back, after-exports, compares: all PASS on try 1 |
| 19:52 to 20:01 | batch 06 own loads (see `BATCH_06_RESULT.md`) |
| 20:01 to 20:05 | 10 skills written (9 generated from the tested templates, graph types by hand) |
| 20:05 | sign-in renewed (waiting) |
| 20:06 to 20:13 | fresh tests (9 in parallel, then Enterprise Task Codes F and Graph Types R), own read-back of every fresh record |
| 20:13 to 20:25 | cards, evidence, tracker, reports, index |

## Table

| Task | Status | Route | Own test (ProcessId) | Fresh F (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| PJS_MANAGE_KPI_CATEGORIES | tested | FSM CSV standard lookup PJS_PERF_KEY_AREAS + REST read | GAPFILL_AB_PF5_KC1 (100004743528040) | KC2F (100004743527631) PASS | 2 / 4 / 4 |
| PJS_MANAGE_STATUS_INDICATORS | tested | FSM CSV standard lookup PJS_PERF_INDICATORS + REST read | GAPFILL_AB_PF5_SI1 (100004743527383) | SI2F (100004743527604) PASS | 2 / 4 / 4 |
| PJS_MANAGE_TREND_INDICATORS | tested | FSM CSV standard lookup PJS_PERF_TREND_INDICATORS + REST read | GAPFILL_AB_PF5_TI1 (100004744482927) | TI2F (100004744487420) PASS | 2 / 4 / 4 |
| PJE_MANAGE_DELIVERABLE_TYPES | tested | FSM CSV PJT_PROJECT_DELIVERABLE_TYPE + translation (export compare) | GAPFILL_AB_PF5_DT1 (100004744482910) | DT2F (100004743527643) PASS | 4 / 4 / 4 |
| PJE_MANAGE_ISSUE_TYPES | tested | FSM CSV PJE_PROJECT_ISSUE_TYPE + translation (export compare) | GAPFILL_AB_PF5_IT1 (100004744484637) | IT2F (100004743527593) PASS | 4 / 4 / 4 |
| | | | | **Total** | **14 / 20 / 20** |

No R re-test was needed in this batch: every fresh tester passed and reported suggestions only.

## Problems and findings

- **Level U lookups:** the three performance lookups have CustomizationLevel `U` (not `E`) with 5 seeded codes each; the tested lookup template (`lookup_type_row.py` accepts E or U) worked unchanged. The export was empty before the first import, then listed the type and all codes (as in sittings 1 and 2).
- **`EnterpriseId` left empty** on deliverable and issue types: Oracle filled it as 1, like every other row, so the skill never copies an id.
- **Deliverable type class:** user-made types use `DOCUMENT`; the other classes in the export are seeded integration classes.
- No REST resource for deliverable or issue types (HTTP 404 on 4 names): the export compare is the proof.
- One fresh tester had a single REST read time out (WinError 10060); re-running that read fixed it (suggestion: add a retry line for REST reads).

## What is left

Nothing in this batch. All 5 tasks are tested.
