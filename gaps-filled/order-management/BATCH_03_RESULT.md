# Batch 03 - Order Management gap fill (sitting 2, 2026-12-01)

## Time log
| Step | Start | End | Kind |
|---|---|---|---|
| Sign-in (browser, second attempt) | 17:20 | 17:26 | waiting |
| Read-only exports (5 tasks, parallel) | 17:27 | 17:28 | waiting |
| Jeopardy threshold + status conditions try 1, diagnosis, status list prerequisite, try 2, read-back | 17:28 | 17:33 | working 4 / waiting 3 |
| 2 skills written, fresh tests F (parallel) | 17:33 | 17:40 | working |
| Constraint entity + processing constraint try 1, read-back | 17:35 | 17:37 | working 2 / waiting 2 |
| Processing constraint try 2: stopped by the session's permission check (not run) | 17:38 | 17:39 | - |
| Constraint entity skill, fresh test F; source system try 1 + read-back | 17:40 | 17:45 | working 4 / waiting 3 |
| Status conditions wording fixes, re-test R, cards | 17:45 | 17:52 | working |
| Waiting for the user's decisions (processing constraints, source systems) | 17:52 | 19:44 | waiting (user) |
| Processing constraint try 2 with own 7-character names, read-back, skill, fresh test F, card | (between decisions) | | working 16 / waiting 6 |
| Sign-in again (token expired), source system try 2, read-back, diagnosis, skill, card | 19:44 | 19:49 | working 9 / waiting 6 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | Own-test import ProcessId |
|---|---|---:|---:|---|---|
| Manage Jeopardy Thresholds | tested | 12 | 5 | FSCRT_AK_GF_JT1, _JTF | 100004743513593 |
| Manage Task Status Conditions | tested | 15 | 8 | conditions + status lists on FSCRT_AK_GF_TT1, _TTF, _TTR | 100004744470918 (try 1 100004743514144 refused) |
| Manage Constraint Entities | tested | 11 | 5 | FSCRT_AK_GF_CE1, _CEF | 100004743516077 |
| Manage Processing Constraints | tested | 16 | 6 | FSCRT_AK_GF_PC1 (AKGFRS1, AKGFVT1), FSCRT_AK_GF_PCF (AKGFRSF, AKGFVTF); all disabled | 100004743519623 (try 1 100004743514304 partly refused) |
| Manage Upstream and Fulfillment Source Systems | failed | 15 | 9 | none created | try 1 100004743516265, try 2 100004744482857 |

Every read-back: only FSCRT_AK_GF_ rows added, 0 existing rows changed or missing.

## Problems and findings
- Task Status Conditions: rows are refused (JBO-25072 LOV_SourceTaskStatusCode) until the task type has a status list
  in Manage Status Values (`ORA_DOO_PROCESS_TASK_STATUS`). Proven by loading the list and re-importing the same package.
- Processing Constraints: record-set and validation-template short names are at most 7 characters
  (DOO_CNTRS_SHRT_NAME_LENGTH), so they cannot hold the FSCRT_ prefix. With the user's approval, own 7-character codes
  were used (build_fsm_package.py got `--own-code` for that). Try 2 import 100004743519623 passed, after-export
  100004744475513: only own rows added, 0 changed. Fresh test F passed (import 100004744478005).
- Source Systems: FAILED. Try 2 (user approved) re-sent the seeded destination row unchanged as parent: it was
  processed (1 row, 0 failed) and stayed unchanged, but 0 source system rows were created (after-export
  100004744482874). Both logs show business object "Planning Instance" Data Load Pending / "Total Objects for External
  Loading: 1": the CSV import does not create source systems. Next step: create it in the Setup and Maintenance page.

## What is left
Batch 03 is finished: 4 tested, 1 failed. 11 open tasks remain (see MODULE_TRACKER.csv).
