# Batch 18 result (Project Financial Management, sitting 9, AA, 2026-12-07)

## Time log
| Time | Step |
|---|---|
| 22:48-22:55 | Own tests: Expenses, Inventory, Receiving and Third-Party documents (one script, one after the other, same package and scope); Burden Schedules tries 1 and 2 refused, try 3 created |
| 22:57-22:59 | Burden Schedules after-export re-run (the first one was cut off when the earlier session stopped): only the new schedule, version and translation added, RESULT PASS |
| 22:57-23:00 | SKILL.md files (same template as batch 17) |
| 23:01-23:06 | Burden Schedules fresh F test (parallel with batch 17): PASS |
| 23:10-23:20 | Fresh F tests one after the other on v1.0.2: Expenses, Inventory, Receiving, Third-Party: all PASS, no wrong sentence |
| 23:25 | Cards, evidence, own read-back |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Burden Schedules | tested | FSCRT_AA_GF_BSC3 (100004744568387); tries BSC1 (100004744567958), BSC2 (100004744567988) refused | BSCF (100004744568436) | not needed | 4 / 12 / 8 |
| Manage Project Transaction Sources: Expenses Documents | tested | FSCRT_AA_GF_ED1 (100004743599150) | EDF (100004744568454) | not needed | 2 / 8 / 5 |
| Manage Project Transaction Sources: Inventory Documents | tested | FSCRT_AA_GF_ID1 (100004743598382) | IDF (100004743599479) | not needed | 2 / 8 / 5 |
| Manage Project Transaction Sources: Receiving Documents | tested | FSCRT_AA_GF_RD1 (100004744568344) | RDF (100004744568486) | not needed | 2 / 8 / 5 |
| Manage Project Transaction Sources: Third-Party Sources and Documents | tested | FSCRT_AA_GF_TP1 (100004743599198) | TPF (100004744568518) | not needed | 2 / 8 / 5 |
| **Total** | | | | | **12 / 44 / 28** |

## Problems and findings
1. **Burden schedules need the organization hierarchy of the business-unit options**: without the tree columns `PJF_IRS_INVALID_ORG_HIERARCHY` (BSC1); with the tree but no start organization `PJF_IRS_INVALID_START_ORG` (BSC2). The values (here the no-hierarchy setup, start organization `All Organizations`, 1951/01/01) are read from the read-only export of `PJF_UPDATE_PROJECT_BU_CROSS_CHARGE_IMPLEMENTATION_OPT`.
2. The burden schedule is firm, version not ready to compile, no multipliers: nobody's costs change.
3. The burden chain is now complete with own records (cost base CB1, structure BS1, schedule BSC3): **Manage Project Types: Burdening Options** can be retried next sitting with schedule `FSCRT_AA_GF_BSC3` on a new PREFIX project type.

## What is left
Sitting limit reached (10 tasks tested). 109 open tasks; see `MODULE_RESULT.md`.
