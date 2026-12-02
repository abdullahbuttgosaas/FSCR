# Cost Management, batch 02 result (AB, sitting 1)

Prefix `GAPFILL_AB_CM2_` (cost elements from batch 01 reused as prerequisites). Five next-easiest tasks: two stand-alone records (cost books, routes), one with an attribute rule (valuation structures), two with a prerequisite I made myself (overhead cost element groups on an own cost element; cost profiles on an own valuation structure).

## Time log (2026-12-03, PC)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Exports were made with batch 01 (02:41-02:42) | | | |
| Own tests: 4 imports (2 refused, diagnosed, retried), cost profile, after-exports, compares, REST | 02:48 | 02:52 | 6 working + 4 waiting |
| Diagnosis: cost organization grants of the account (dataSecurities, no names printed) | 02:49 | 02:50 | 1 working |
| Helper `cost_org_access.py`, 5 skills written | 02:52 | 02:53 | 4 working |
| Fresh tests F (4 in parallel, then cost profiles), 3 import logs fetched by ProcessId | 02:53 | 03:02 | 5 working + 6 waiting (Oracle read timeouts) |
| Overhead groups fix v1.0.1 + re-test R | 02:58 | 03:01 | 3 working |
| Cards, evidence, tracker, report | 03:01 | 03:05 | 4 working |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| CST_MANAGE_COST_BOOKS | tested | FSM CSV | 6 | 3 | BK1 (100004743560021); fresh BK2F (100004744525218) PASS |
| CST_MANAGE_VALUATION_STRUCTURES | tested | FSM CSV | 9 | 3 | VS1 try 1 refused (100004744525175), try 2 (100004744521707); fresh VS2F (100004744521725) PASS |
| ORA_CML_SET_UP_ROUTES | tested | FSM CSV + REST read-back | 6 | 3 | RO1 (100004744521674); fresh RO2F (100004743559672) PASS |
| CST_MANAGE_OVERHEAD_COST_ELEMENT_GROUPS | tested | FSM CSV | 15 | 4 | OG1 try 1 refused (100004744524864), try 2 (100004743560139); fresh OG2F (100004743560231) PASS with a wrong sentence; R OG3R v1.0.1 (100004743560253) PASS |
| CST_MANAGE_COST_PROFILES | tested | FSM CSV | 7 | 2 | CP1 (100004744525193); fresh CP2F (100004743560263) PASS |
| Total | 5 tested | | 43 | 15 | |

Minutes are batch shares; sign-in is not counted. All names start with `GAPFILL_AB_CM2_`.

## Problems and findings
- **Valuation structures:** the attribute set (mode, type, structure instance, key flexfield) must be new within the reference data set: `CST_VSTRC_DUPLICATE_STRUCT_E`. The same set in another reference data set is allowed. The skill tells the tester to pick an unused combination from the export.
- **Cost organization rows need the account's data grant:** an overhead group row for a cost organization the signed-in account has no grant on is refused with `FND_CMN_INVALID_ATTRB_API_SERV` ("CostOrganizationId isn't valid"; the id itself resolves). The account has one Cost Accountant grant on a cost organization (read by REST `dataSecurities`, no names printed). New helper `scripts/cost_org_access.py` lists the account's cost organizations. Expect the same for the remaining cost organization tasks (default and item cost profiles, valuation units, relationships).
- **Oracle read timeouts:** 3 fresh imports (books, valuation structures, routes) lost FSCR's status poll with "The read operation timed out" (exit 1, no process log). Each tester followed the skill (no second import, waited, went to Step 4) and the compare proved the record. I fetched each log later by ProcessId with FSCR's `get_setup_task_csv_import_result.py`: all Completed successfully, 0 failed.
- **Wrong sentence fixed:** the overhead groups skill said a new cost element can be checked in the task's own export; it lists only elements already in a group. v1.0.1 checks it in the cost elements export; R re-test PASS.
- **Tester suggestions not applied** (all 10 skills share the wording; each change would need a re-test): Step 3 should say that a dropped connection leaves no process log and how to fetch it by ProcessId (raised by 3 testers); give the export command when a prerequisite is checked in another task's export; `--rows` with `--grep` prints no sample rows; Step 1 row counts read as fixed. Suggested as one wording pass with re-tests in the next sitting.

## What is left
Nothing in this batch. 20 tasks of the module are left for later sittings (see `MODULE_RESULT.md`).
