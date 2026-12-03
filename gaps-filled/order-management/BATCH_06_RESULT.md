# Batch 06 - Order Management gap fill (sitting 3, 2026-12-03)

## Time log
| Step | Start | End | Kind |
|---|---|---|---|
| Read-only exports (EILRouting, AssignLaunch; in parallel with batch 05 exports) | 18:06 | 18:07 | waiting |
| Unsafe judgment (reuses the batch 05 round-trip proof), 2 skills, 2 cards | 18:26 | 18:32 | working |
| Pricing Process Assignments re-judged: REST read and describe, skill update, card | 18:22 | 18:30 | working 4 / waiting 1 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| Manage External Integration Routing Rules for Sales Orders | written (unsafe to test) | 5 | 1 | none | export 100004744539116 |
| Manage Process Assignment Rules for Sales Orders | written (unsafe to test) | 5 | 1 | none | export 100004744538689 |
| Manage Pricing Process Assignments (re-judged) | written (unsafe to test), unchanged | 4 | 1 | none | REST GET only; export 100004743528063 |

## Problems and findings
- Both "... for Sales Orders" (visual information builder) tasks export one seeded shared rule dictionary each:
  EILRouting (9 active rules that route fulfillment requests) and AssignLaunch (the decision table that assigns
  orchestration processes to order lines). Same package type as Product Transformation Rules, so the batch 05 proof
  applies: an import rewrites the dictionary's internal counters (unchanged round trip not identical), so the old value
  cannot be put back. No PREFIX record possible. Not loaded.
- Pricing Process Assignments: REST resource `pricingProcessAssignments` exists (missed in sitting 2). It shows one
  seeded assignment for each of the 8 pricing operations, so any load re-points a shared operation; no algorithm of
  one's own can be made (REST 404; no CSV task in this module); the CSV import cannot remove it. Stays unsafe.

## What is left
Nothing open in this batch.
