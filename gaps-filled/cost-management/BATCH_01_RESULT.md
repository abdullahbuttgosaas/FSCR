# Cost Management, batch 01 result (AB, sitting 1)

Prefix `GAPFILL_AB_CM1_`. The module owner had not started; no earlier cards. Picked the 5 easiest of the 30 gaps: new stand-alone records with an FSM CSV route and no prerequisite. Each task has its own export package, so they ran in parallel.

## Time log (2026-12-03, PC)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Read context, gap index, Manufacturing helpers; plan the 10 | 02:30 | 02:40 | 10 working (sitting share) |
| Sign-in (not counted in any task) | 02:40 | 02:41 | 1 waiting |
| 10 read-only exports (both batches) | 02:41 | 02:42 | 1 working + 1 waiting |
| Own tests: 5 imports, after-exports, compares, REST read-backs | 02:42 | 02:45 | 4 working + 3 waiting |
| 5 skills written (one generator, one spec per task) | 02:45 | 02:47 | 5 working |
| Fresh tests F (5 in parallel) | 02:47 | 02:50 | 3 working (sub-agents ran in parallel) |
| Cards, evidence, tracker, report | 02:53 | 02:57 | 4 working |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| CST_MANAGE_COST_ELEMENTS | tested | FSM CSV | 6 | 2 | CE1 (100004743559600); fresh CE2F (100004743560046) PASS |
| CST_MANAGE_COST_ANALYSIS_GROUPS | tested | FSM CSV | 6 | 2 | AG1/AC1 (100004744524731); fresh AG2F/AC2F (100004743559632) PASS |
| ORA_CML_SET_UP_CHARGE_NAMES | tested | FSM CSV + REST read-back | 6 | 2 | CH1 (100004744519937); fresh CH2F (100004744524908) PASS |
| ORA_CML_SET_UP_REFERENCE_TYPES | tested | FSM CSV + REST read-back | 6 | 2 | RT1 (100004744521647); fresh RT2F (100004744525184) PASS |
| ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES_LOOKUPS | tested | FSM CSV + REST read-back | 6 | 2 | LK1/LC1 (100004744525138); fresh LK2F/LC2F (100004743560068) PASS |
| Total | 5 tested | | 30 | 10 | |

Minutes are batch shares; sign-in is not counted. All names start with `GAPFILL_AB_CM1_`.

## Problems and findings
- All 5 own tests passed first try; all 5 fresh tests passed with no wrong sentence. No R re-test needed (no wording change after the fresh tests).
- REST resources exist for landed cost objects: `landedCostCharges`, `landedCostReferenceTypes`, `landedCostRoutes` (filter `q=Code=` / `q=RouteCode=`). Cost accounting objects (`costElements`, `costAnalysisGroups`, `costBooks`, `valuationStructures`, `costProfiles`) give HTTP 404: the export compare is the proof.
- `ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES_LOOKUPS` exports the same scope as the Inventory task Manage SCM Common Lookups (user lookups with the SCM common ModuleId): run their tests one after the other.
- Tester suggestions (not applied, listed in each CHANGELOG): show how to read `<SET>` from the export (`--grep ORA_` or `--rows`), the import log counts child rows under the parent object, Step 1 row counts read as fixed.

## What is left
Nothing in this batch. Batch 02 followed in this sitting (BATCH_02_RESULT.md).
