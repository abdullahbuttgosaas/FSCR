# Batch 26 result (Project Financial Management, sitting 13, AA, 2026-12-10)

## Time log
| Time | Step |
|---|---|
| 03:29 to 04:45 | Inventory try stopped during its first export after the sign-in expired (nothing imported); sign-in renewed (waiting) |
| 04:45 to 04:59 | Inventory own test PASS |
| 04:59 to 05:53 | Payables: two exports dropped, the third worked; import started 05:36, log lost; chain stopped before Purchasing |
| 06:04 | Sign-in renewed; Payables proven by REST and its recovered log |

## Tasks
| Task | Code | Status | Own record (ProcessId) | Fresh test | Working / waiting min |
|---|---|---|---|---|---|
| ...: Inventory | PJC_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD_FOR_INV | open (skill written, own PASS) | FSCRT_AA_GF_DIV1 (100004744599094) | not run | 4 / 25 |
| ...: Payables | PJC_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD_PAY | open (skill written, own PASS) | FSCRT_AA_GF_DPY1 (100004744599122) | not run | 4 / 55 |
| ...: Purchasing | PJC_PROJECT_STD_CST_COLLECTION_DESC_FLEXFIELD_PO | open (not started) | none | none | 0 / 0 |

## Problems and findings
- The project standard cost collection flexfield is the seeded DFF `PROJECTS_STD_COST_COLLECTION` (application 10036, "Project Costing Details"), found by REST `descriptiveFlexfields` with `Name LIKE '%Project%'` (a PJC% code search misses it). All six cost collection tasks export and import this one flexfield.
- Its export is empty until someone imports into it, so the first package takes the flexfield row from REST (`dff_context_package.py --parent-json`). After that first import, the export lists all 14 seeded contexts and their segments.
- Try 1 (`FSCRT_AA_GF_DSC1`, ProcessId 100004744596869) was refused as a whole: FND-2637, "RESERVED_ATTRIBUTE2 is not a registered column". The after-export was still empty, so nothing was created. Fix: use the registered column `BILLABLE_FLAG` with its seeded value set `PJC_YES_NO_LOOKUP`.
- REST read-back over the whole sitting: 14 seeded contexts, unchanged; only the five own disabled contexts were added (DSC2, DEX1, DGS1, DIV1, DPY1).
- **Oracle instability (cause of the open fresh tests):** exports of this flexfield ran 10 to 70 minutes and often ended with `Remote end closed connection without response` and no ZIP. Small exports of other tasks took about 20 seconds. Two imports lost their connection: Grants returned no ProcessId (the context exists: not imported again), and Payables returned no log (recovered later: 3 rows, 0 failed). The sign-in had to be renewed 4 times. The fresh test of the main task (DSC3F) never got past its first export and was stopped before its import, so nothing was created.

## What is left
Fresh tests of the five written skills (one at a time), then the cards. Purchasing: own test and skill. See MODULE_RESULT.md (sitting 13).
