# Order Management - gap fill result

## Cumulative counts (all sittings)
| Status | Count |
|---|---:|
| tested | 18 |
| written (unsafe to test) | 7 |
| failed | 1 |
| screen-only | 9 |
| left (open) | 0 |
| **Missing tasks in total** | **35** |

## Sitting 3 - 2026-12-03 (batches 05-06), filled by AK
Counts this sitting: tested 1, written-unsafe 5 new (+2 re-opened and judged again, still unsafe), failed 0, screen-only 0,
left 0. That is 6 tasks that changed status, under the sitting limit of 10, and no task is left.

| Task | Status | Working min | Waiting min |
|---|---|---:|---:|
| Manage Orchestration Process Definitions | tested | 22 | 9 |
| Manage Product Transformation Rules (re-judged) | written (unsafe) | 12 | 4 |
| Manage Pretransformation Defaulting Rules | written (unsafe) | 5 | 1 |
| Manage Pretransformation Rules for Sales Orders | written (unsafe) | 4 | 1 |
| Manage Posttransformation Defaulting Rules | written (unsafe) | 4 | 1 |
| Manage External Integration Routing Rules for Sales Orders | written (unsafe) | 5 | 1 |
| Manage Process Assignment Rules for Sales Orders | written (unsafe) | 5 | 1 |
| Manage Pricing Process Assignments (re-judged) | written (unsafe) | 4 | 1 |
| **Total** | | **61** | **19** |

Plus about 1 minute of sign-in waiting (one sign-in).

**Unsafe (written, not loaded).** All six rule-dictionary tasks each export one seeded, shared Oracle Business Rules
dictionary that every order uses: ProdTransform, PreDefault (shared by two of the tasks), PostDefault, EILRouting and
AssignLaunch.
- No PREFIX record is possible, because the rules are XML inside that one record.
- Restore is impossible, proven live: an **unchanged** re-import of ProdTransform (import 100004743566145) came back
  **not identical**, because Oracle rewrote two internal UpdateNumber counters.
- Pricing Process Assignments: REST now shows one seeded assignment for each of the 8 operations. A load re-points a
  shared operation, no algorithm of one's own can be made, and the import has no delete.

**Side effect, reported.** The ProdTransform round trip changed only those two internal counters of the seeded
dictionary. Its rules and content are unchanged.

Failed tasks: none this sitting. Still failed from sitting 2: Manage Upstream and Fulfillment Source Systems (cause
and next step in its card).

Left for the next sitting: nothing.

Test records created this sitting (all new, nothing existing edited or deleted except the counter side effect above):
- Draft orchestration processes FSCRT_AK_GF_OP1, FSCRT_AK_GF_OPF and FSCRT_AK_GF_OPR, with their own rule
  dictionaries FSCRT_AK_GF_OP1D, _OPFD and _OPRD. Status NEW, never released or deployed.

Helpers:
- New: `common-features/scripts/rule_dictionary_tool.py`, `common-features/scripts/log_lines.py` and
  `orchestration-process-definitions/scripts/copy_process.py`.
- Changed: the CSV field limit is raised in `inspect_export.py`, `compare_fsm_exports.py` and `build_fsm_package.py`.
- No FSCR file was changed.

## Sitting 2 - 2026-12-01 (batches 03-04), filled by AK
Counts this sitting: tested 7, written-unsafe 2, failed 1 (10 of the 10-task sitting limit), screen-only 0, left 6.

| Task | Status | Working min | Waiting min |
|---|---|---:|---:|
| Manage Jeopardy Thresholds | tested | 12 | 5 |
| Manage Task Status Conditions | tested | 15 | 8 |
| Manage Constraint Entities | tested | 11 | 5 |
| Manage Processing Constraints | tested | 16 | 6 |
| Manage Upstream and Fulfillment Source Systems | failed | 15 | 9 |
| Manage Order Attributes That Identify Change | tested | 15 | 6 |
| Manage Order Descriptive Flexfields | tested | 15 | 5 |
| Manage Pricing Descriptive Flexfields | tested | 11 | 5 |
| Manage Product Transformation Rules | written (unsafe) | 7 | 1 |
| Manage Pricing Process Assignments | written (unsafe) | 6 | 1 |
| **Total** | | **123** | **51** |

Plus sign-in waiting about 8 minutes (two sign-ins) and about 112 minutes waiting for the user's decisions (not task time).

Failed: **Manage Upstream and Fulfillment Source Systems**. Cause: the task-level CSV import does not create source
systems. Two tries (child row only; then with the seeded destination row re-sent unchanged, approved by the user)
created 0 rows and changed nothing; both logs show business object "Planning Instance" Data Load Pending ("Total
Objects for External Loading: 1"). Next step: create the test source system in the Setup and Maintenance page and read
it back by export.

Unsafe (written, not loaded): **Manage Product Transformation Rules** (overwrites the one shared rule dictionary
used by every order; no PREFIX record; restore not proven) and **Manage Pricing Process Assignments** (changes the
algorithm of a shared seeded pricing operation for everyone; the import cannot remove it). Each SKILL.md says what
would make it safe.

Left for the next sitting (6, easiest first): Manage Orchestration Process Definitions; Manage Posttransformation
Defaulting Rules; Manage Pretransformation Defaulting Rules; Manage Pretransformation Rules for Sales Orders; Manage
Process Assignment Rules for Sales Orders; Manage External Integration Routing Rules for Sales Orders. Note: the
defaulting/transformation rule tasks may share the rule-dictionary package found unsafe in batch 04 (check their export first).

Test records created this sitting (all new, FSCRT_AK_GF_ names or own 7-character codes; nothing existing edited or deleted):
- Jeopardy thresholds FSCRT_AK_GF_JT1, _JTF
- Task status lists and conditions on task types FSCRT_AK_GF_TT1, _TTF, _TTR
- Constraint entities FSCRT_AK_GF_CE1, _CEF
- Processing constraints FSCRT_AK_GF_PC1 (record set AKGFRS1, template AKGFVT1), FSCRT_AK_GF_PCF (AKGFRSF, AKGFVTF), disabled
- Change attributes DOO_ORDER_HEADERS_V / PartialShipAllowedFlag on FSCRT_AK_GF_TT1, _TTF, _TTR
- Flexfield contexts FSCRT_AK_GF_C1, _CF, _CR on DOO_PROCESS_DEFS_ADD_INFO and on QP_COST_LIST_CHARGES_FLEX (disabled, not deployed)

Helper change: `build_fsm_package.py` got `--own-code` (user-approved short codes that cannot hold the prefix). No
FSCR file was changed.

## Sitting 1 - 2026-11-26 (batches 01-02), filled by AK
Counts this sitting: tested 10, written-unsafe 0, failed 0, screen-only 9 (checks, not counted), left 16.

| Task | Status | Working min | Waiting min |
|---|---|---:|---:|
| Manage Status Values | tested | 10 | 6 |
| Manage Task Types | tested | 10 | 6 |
| Manage Jeopardy Priorities | tested | 10 | 6 |
| Manage Channel Program Types | tested | 10 | 6 |
| Manage Pricing Matrix Types | tested | 10 | 6 |
| Manage Pricing Results Presentations | tested | 10 | 5 |
| Manage Pricing Totals | tested | 10 | 5 |
| Manage Time Unit Mappings | tested | 12 | 5 |
| Manage External Service Details for Algorithms | tested | 12 | 6 |
| Manage Order Attachment Categories | tested | 12 | 6 |
| **Total** | | **106** | **57** |

Plus sign-in waiting 2 minutes and about 6 working minutes for the 9 screen-only checks (not task time).

Failed tasks: none. Unsafe tasks: none.

Screen-only (9, `screen-only.csv`): Manage Channel Messages; Run Migrate Pending Approvals to BPM Workflow Process;
Collect Order Reference Data; Generate Bucket Sets for Business Rules; Load Order Reference Data from Flat Files;
Manage External Interface Transformation Style Sheets; Manage Integration with Oracle Fusion Distributed Order
Orchestration; Publish Extensible Flexfield Attributes; Review Collected Order Reference Data. Each: Oracle's CSV
export returns no ProcessId and no REST resource exists (GET 404); 5 are scheduled processes, not setup records.

Left for the next sitting (16, easiest first in my_gaps.csv): Manage Constraint Entities; Manage Jeopardy Thresholds;
Manage Task Status Conditions; Manage Processing Constraints; Manage Upstream and Fulfillment Source Systems; Manage
Order Attributes That Identify Change; Manage Pricing Process Assignments; Manage Product Transformation Rules; Manage
Orchestration Process Definitions; Manage Order Descriptive Flexfields; Manage Pricing Descriptive Flexfields; Manage
Posttransformation Defaulting Rules; Manage Pretransformation Defaulting Rules; Manage Pretransformation Rules for
Sales Orders; Manage Process Assignment Rules for Sales Orders; Manage External Integration Routing Rules for Sales
Orders. Ready prerequisites: test task types FSCRT_AK_GF_TT1/_TTF/_TTR and status codes FSCRT_AK_GF_ST1/_STF/_STR (for
Jeopardy Thresholds and Task Status Conditions).

Test records created (all new, FSCRT_AK_GF_ names; nothing existing edited or deleted):
- Status codes FSCRT_AK_GF_ST1, _STF, _STR (+ translations)
- Task types FSCRT_AK_GF_TT1, _TTF, _TTR (+ Create/Inbound services, translations)
- Jeopardy priorities FSCRT_AK_GF_JP1 (1000-1010), _JPF (1020-1030), _JPR (1040-1050)
- Channel program types FSCRT_AK_GF_PT1, _PTF, _PTR (Draft, + 2 qualifiers each)
- Pricing matrix types FSCRT_AK_GF_MT1, _MTF, _MTR (inactive)
- Pricing results presentations FSCRT_AK_GF_RP1, _RPF, _RPR
- Pricing totals FSCRT_AK_GF_TOA, _TOF (not enabled for transactions)
- Units of measure ZK1 (FSCRT_AK_GF_U1), ZKF (FSCRT_AK_GF_UF); time unit mappings FSCRT_AK_GF_TU1, _TUF
- External services FSCRT_AK_GF_WS1, _WSF (no URL)
- Attachment categories FSCRT_AK_GF_AC2, _ACF on the order header; FSCRT_AK_GF_AC1 (outside the DOO module)

Shared helpers written: `gaps-filled/common-features/scripts/` (export_task.sh, import_task.sh, read_import_log.py,
build_fsm_package.py, compare_fsm_exports.py, inspect_export.py, rest_read.py, rest_write.py, gf_tracker.py,
write_card.py). No FSCR file was changed.
