# Cost Management, batch 03 result (AB, sitting 2)

Prefix `GAPFILL_AB_CM3_`. Five next-easiest tasks: new stand-alone records (expense pool, three supply chain financial orchestration objects) and one with a prerequisite already made in sitting 1 (cost component mapping on an own cost element).

## Time log (2026-12-03, PC)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Sign-in (not counted) | 04:30 | 04:31 | waiting |
| Read-only exports of all 10 sitting tasks, REST checks | 04:31 | 04:34 | 2 working + 1 waiting |
| Own tests: 5 imports (1 refused, diagnosed, retried), after-exports, compares, REST | 04:34 | 04:37 | 3 working + 2 waiting |
| Helper `ta_rule_set_rows.py`, 5 skills written | 04:37 | 04:38 | 4 working |
| Fresh tests F (5 in parallel) | 04:38 | 04:42 | 3 working + 4 waiting |
| Fixes v1.0.1 (mappings, rule sets) and R re-tests | 04:42 | 04:47 | 3 working + 2 waiting |
| (stopped by the usage limit 04:47 to 06:30; sign-in again 06:32 to 06:35, not counted) | | | |
| Rule sets v1.0.2 R2 re-test | 06:35 | 06:38 | 1 working + 2 waiting |
| Cards, evidence, report | 06:31 | 06:45 | 4 working |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| CST_MANAGE_COST_COMPONENT_MAPPINGS | tested | FSM CSV | 10 | 3 | MP1 refused (100004743559852, nothing created); MP2 (100004743559884); fresh MP4F (100004744521861) PASS; R MP5R v1.0.1 (100004744526510) PASS |
| CST_MANAGE_OVERHEAD_EXPENSE_POOLS | tested | FSM CSV | 6 | 2 | EP1 (100004744525262); fresh EP2F (100004744521842) PASS |
| ORA_FOS_MANAGE_TRADE_QUALIFIER | tested | FSM CSV + REST | 6 | 2 | QS1 (100004744521791); fresh QS2F (100004744526412) PASS |
| ORA_FOS_DEFINE_TRANSFER_PRICING_RULES | tested | FSM CSV | 6 | 2 | TP1 (100004744526306); fresh TP2F (100004744526402) PASS |
| ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES | tested | FSM CSV | 14 | 4 | TA1 (100004743560289); fresh TA2F (100004744521822) PASS; R TA3R v1.0.1 (100004744527028) PASS with one wrong sentence; R2 TA4R v1.0.2 (100004744526544) PASS |
| Total | 5 tested | | 42 | 13 | |

Minutes are batch shares; sign-in and the usage-limit stop are not counted. All names start with `GAPFILL_AB_CM3_`.

## Problems and findings
- **Cost component mappings need `ObjectVersionNumber` 1 on every row.** Without it the whole import fails with "Insufficient data received from the service" for all three objects (generic message; nothing created, proved by the compare). Try 2 with only that change passed.
- **Financial orchestration qualifiers have a REST resource** (`financialOrchestrationQualifiers`, read only here; shows `RuleText` and `FlowCount`). Transfer pricing rules, documentation and accounting rules, expense pools and component mappings have none found.
- **Documentation and accounting rule sets** are best copied from an existing rule set (12 document lines each). New helper `scripts/ta_rule_set_rows.py` (`--list` to pick the source; leaves out `LastUpdatedBy`, which holds user names). The import log counts 2 objects (rule set and its Document object, which says "already processed"); only the compare proves the 12 lines.
- **Wording fixes after fresh tests:** mappings v1.0.1 (command to see the predefined component codes; `--grep` hides them), rule sets v1.0.1 (`--list`), v1.0.2 (wrong sentence on the log's objects). Each re-tested in this sitting; no retest pending.
- **Tester suggestions not applied** (listed in each CHANGELOG): counts in Step 1 read as fixed, `MSYS_NO_PATHCONV=1` in the Windows note, empty columns that stay empty on purpose, a column-only list of component codes.

## What is left
Nothing in this batch.
