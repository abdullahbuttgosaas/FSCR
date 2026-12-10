# Batch 25 result (Project Financial Management, sitting 13, AA, 2026-12-10)

## Time log
| Time | Step |
|---|---|
| 01:43 to 01:47 | REST search for the cost collection flexfield; sign-in renewed (waiting) |
| 01:45 to 01:51 | Main task: try 1 refused (FND-2637), try 2 PASS |
| 01:52 to 03:29 | Expenses and Grants own tests; exports dropped repeatedly; sign-in renewed at 02:51 (waiting) |
| 04:45 to 06:04 | (batch 26 own tests); skills written for 5 tasks (`scripts/gen/gen_s13_skills.py`) |
| 06:37 to 08:17 | Fresh test of the main task: first export dropped after 30 min, the second hung after the sign-in expired; stopped before import |

## Tasks
| Task | Code | Status | Own record (ProcessId) | Fresh test | Working / waiting min |
|---|---|---|---|---|---|
| Manage Project Standard Cost Collection Flexfield | PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD | open (skill written, own PASS) | FSCRT_AA_GF_DSC2 (100004744596886); try 1 DSC1 refused (100004744596869) | not finished (DSC3F stopped before import) | 8 / 110 |
| ...: Expenses | PJC_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD_EXPENSES | open (skill written, own PASS) | FSCRT_AA_GF_DEX1 (100004744592751) | not run | 4 / 60 |
| ...: Grants Management | ORA_GMS_PROJECT_STANDARD_COST_COLLECTION_DESC_FLEXFIELD | open (skill written, own PASS) | FSCRT_AA_GF_DGS1 (no ProcessId: connection dropped; proven by REST and export) | not run | 4 / 60 |

## Problems and findings
- The project standard cost collection flexfield is the seeded DFF `PROJECTS_STD_COST_COLLECTION` (application 10036, "Project Costing Details"), found by REST `descriptiveFlexfields` with `Name LIKE '%Project%'` (a PJC% code search misses it). All six cost collection tasks export and import this one flexfield.
- Its export is empty until someone imports into it, so the first package takes the flexfield row from REST (`dff_context_package.py --parent-json`). After that first import, the export lists all 14 seeded contexts and their segments.
- Try 1 (`FSCRT_AA_GF_DSC1`, ProcessId 100004744596869) was refused as a whole: FND-2637, "RESERVED_ATTRIBUTE2 is not a registered column". The after-export was still empty, so nothing was created. Fix: use the registered column `BILLABLE_FLAG` with its seeded value set `PJC_YES_NO_LOOKUP`.
- REST read-back over the whole sitting: 14 seeded contexts, unchanged; only the five own disabled contexts were added (DSC2, DEX1, DGS1, DIV1, DPY1).
- **Oracle instability (cause of the open fresh tests):** exports of this flexfield ran 10 to 70 minutes and often ended with `Remote end closed connection without response` and no ZIP. Small exports of other tasks took about 20 seconds. Two imports lost their connection: Grants returned no ProcessId (the context exists: not imported again), and Payables returned no log (recovered later: 3 rows, 0 failed). The sign-in had to be renewed 4 times. The fresh test of the main task (DSC3F) never got past its first export and was stopped before its import, so nothing was created.

## What is left
Fresh tests of the five written skills (one at a time), then the cards. Purchasing: own test and skill. See MODULE_RESULT.md (sitting 13).
