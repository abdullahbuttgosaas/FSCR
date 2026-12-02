# Batch 04 - Order Management gap fill (sitting 2, 2026-12-01)

## Time log
| Step | Start | End | Kind |
|---|---|---|---|
| Read-only exports (5 tasks, parallel) | 19:49 | 19:50 | waiting |
| Change attribute own test, read-back; skill | 19:50 | 19:53 | working 4 / waiting 2 |
| Flexfield contexts (2 tasks) own tests, read-back; 2 skills | 19:53 | 19:56 | working 6 / waiting 3 |
| Fresh tests F (3, parallel), wording fixes, re-tests R (3) | 19:54 | 20:01 | working (testers) |
| 2 unsafe skills and cards, tracker, cards | 19:55 | 20:02 | working |

## Tasks
| Task | Status | Working min | Waiting min | Test records | Own-test import ProcessId |
|---|---|---:|---:|---|---|
| Manage Order Attributes That Identify Change | tested | 15 | 6 | change attribute on FSCRT_AK_GF_TT1, _TTF, _TTR | 100004743528074 |
| Manage Order Descriptive Flexfields | tested | 15 | 5 | disabled contexts FSCRT_AK_GF_C1, _CF, _CR (DOO_PROCESS_DEFS_ADD_INFO) | 100004743527493 |
| Manage Pricing Descriptive Flexfields | tested | 11 | 5 | disabled contexts FSCRT_AK_GF_C1, _CF, _CR (QP_COST_LIST_CHARGES_FLEX) | 100004743528090 |
| Manage Product Transformation Rules | written (unsafe to test) | 7 | 1 | none | not loaded (export 100004744484648) |
| Manage Pricing Process Assignments | written (unsafe to test) | 6 | 1 | none | not loaded (export 100004743528063) |

Every read-back: only FSCRT_AK_GF_ rows added, 0 existing rows changed or missing. The flexfield rows re-sent as
parents were proven unchanged by the after-exports. No flexfield was deployed.

## Problems and findings
- Flexfield contexts load only with their flexfield row in the same package (copied unchanged as parent).
- Product Transformation Rules: the package holds one shared rule dictionary (ProdTransform) as XML in one cell, in 4
  CSVs; an import overwrites it for every order. No PREFIX record possible; restore not proven. Unsafe.
- Pricing Process Assignments: an assignment re-points a shared, seeded pricing operation to another algorithm for
  everyone, and the CSV import cannot remove it (export: 0 rows, nothing to restore). Unsafe.
- Fresh tests: Order Attributes F found 2 unclear sentences, flexfields F found 1 wrong sentence (CSV print order) and
  unclear ones; all fixed and re-tested R with no wrong sentence.

## What is left
The sitting limit (10 tasks) is reached. 6 open tasks remain (see MODULE_TRACKER.csv).
