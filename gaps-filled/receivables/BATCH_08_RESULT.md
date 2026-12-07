# Receivables batch 08 result (AB, sitting 4, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR8_*`. Route: FSCR task-level FSM CSV export and import (descriptive flexfield package); read back by a second export and REST (`descriptiveFlexfields`).

## Time log
| Item | Time |
|---|---|
| Start (exports of the 4 flexfield tasks, run during batch 07) | 01:52 |
| Own live tests | 02:08 - 02:25 |
| Sign-in expired, new sign-in (waiting time) | 02:25 - 02:35 |
| Skills written | 02:20 - 02:36 |
| Fresh tests F (2 at a time, Sonnet), fix, re-test R | 02:37 - 03:05 |
| Finish (cards, tracker, evidence) | 03:10 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| AR_MANAGE_RECEIVABLES_NOTE_DESCRIPTIVE_FLEXFIELDS | tested | 8 | 4 | contexts GAPFILL_AB_AR8_NCX1, _NCX2F (+ segments NSG1, NSG2F) on ZMM_NOTE_DFF, disabled | 100004743592273, 100004744562765 |
| IEX_MANAGE_COLLECTIONS_NOTE_DESCRIPTIVE_FLEXFIELDS | tested | 7 | 12 | contexts GAPFILL_AB_AR8_CNCX1, _CNCX2F (+ CNSG1, CNSG2F) on ZMM_NOTE_DFF, disabled | 100004743594181, 100004744564003 |
| AR_MANAGE_RECEIVABLES_DESCRIPTIVE_FLEXFIELDS | tested | 17 | 7 | contexts GAPFILL_AB_AR8_CX1, _CX3R (+ SG1, SG3R) on AR_STATEMENT_CYCLES, disabled; F try refused, nothing created | 100004743592223, 100004744562782 (refused), 100004744562823 |
| ORA_IEX_MANAGE_COLLECTIONS_DESCRIPTIVE_FLEXFIELDS | tested | 8 | 4 | contexts GAPFILL_AB_AR8_CCX1, _CCX2F (+ CSG1, CSG2F) on IEX_PROMISE_DETAILS, disabled | 100004744559855, 100004743592302 |
| **Total** | 4 tested | **40** | **27** | | |

Extra waiting time, not counted per task: the second sign-in, about 10 minutes.

## Problems and findings
- **Wrong sentence found and fixed:** the Receivables flexfield skill said any of ATTRIBUTE1 to ATTRIBUTE15 can be used. The F tester's ATTRIBUTE11 was refused (`FND-2637`, not a registered column of `AR_STATEMENT_CYCLES`; nothing created, proved by the after-export). Version 1.0.1 names ATTRIBUTE10 (verified) and gives a command to read the FND message code, because `read_import_log.py` does not print it. The one re-test (R) passed with no wrong sentence.
- The two module-scoped tasks (Receivables = module `AR`, Collections = module `IEX`) export nothing until a context is imported on one of the module's flexfields (Case A). The flexfield is chosen by REST (`descriptiveFlexfields q=ApplicationId=222` or `695`). After the first load the export lists the flexfield (Case B).
- In Case A the server date of the new rows was one day behind local time; the skill reads DAY from the row itself.
- The two note tasks share `ZMM_NOTE_DFF` with the Revenue Management, Project and Resource note tasks (one package); tests ran one after the other.
- The sign-in expired about 40 minutes after the first one (the cached sign-in was older). The import had finished; the after-export waited for a browser sign-in and was run again after the new sign-in. Nothing was imported twice.
- All test contexts are disabled; no flexfield was deployed (`DEPLOYED` before and after).

## What is left
35 open tasks (see MODULE_RESULT.md and my_gaps.csv). This sitting's limit of 8 tasks is reached.
