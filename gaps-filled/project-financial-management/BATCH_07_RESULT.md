# Batch 07 result (Project Financial Management, sitting 4, AA, 2026-12-01)

## Time log
| Time | Step |
|---|---|
| 21:27 | Sign-in (waiting, not task time) |
| 21:28-21:30 | Read-only exports of the 7 attachment-category tasks (all 0 rows) and the 2 global attachment-category tasks (working rows of other modules) |
| 21:31-21:32 | PJF try 1 (ModuleId empty): 0 failed in the log, nothing created (proven by two exports) |
| 21:33-21:36 | ModuleId per product read from the standard lookup types by REST; PJF try 2 with ModuleId: created, READBACK PASS |
| 21:36-21:38 | Own tests of the other 6 tasks in parallel (batch 08's PJT and PJR included): all READBACK PASS |
| 21:38-21:40 | Helpers and the 7 SKILL.md files (one template) |
| 21:40-21:43 | 7 fresh F tests in parallel: all PASS; 2 wrong sentences reported (same in all skills) |
| 21:43 | Fixed in v1.0.1 |
| 21:43-21:47 | 7 fresh R tests in parallel: all PASS, no wrong sentence |
| 21:48-21:49 | Own read-back of every own, F and R record in a new export per module: all present |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Grants Management Attachment Categories | tested | FSCRT_AA_GF_GMA1 (100004743530461) | GMAF (100004743531410) | GMAR (100004744488488) | 2 / 9 / 6 |
| Manage Project Billing Attachment Categories | tested | FSCRT_AA_GF_PBA1 (100004744488253) | PBAF (100004743530552) | PBAR (100004744489340) | 2 / 9 / 6 |
| Manage Project Control Attachment Categories | tested | FSCRT_AA_GF_POA1 (100004744490113) | POAF (100004743530520) | POAR (100004744490457) | 2 / 9 / 6 |
| Manage Project Costing Attachment Categories | tested | FSCRT_AA_GF_PCA1 (100004744489092) | PCAF (100004744490291) | PCAR (100004743531572) | 2 / 9 / 6 |
| Manage Project Foundation Attachment Categories | tested | FSCRT_AA_GF_PFA2 (100004744489075); try 1 PFA1 (100004744490045) created nothing | PFAF (100004743530535) | PFAR (100004744490476) | 6 / 12 / 10 |
| **Total** | 5 tested | | | | **14 / 48 / 34** |

Tasks ran in parallel, so the wall clock was about 21 minutes for batches 07 and 08's attachment tasks together.

## Problems and findings
1. **All 7 attachment-category exports are empty**, so there was no working record to copy. The global "Manage Attachment Categories" export showed that every category carries a 32-character `ModuleId`; the module-scoped task lists only categories with its module's ModuleId.
2. **Empty ModuleId = silent no-op.** PJF try 1 (ModuleId empty) logged "1 rows processed, 0 failed" and "Total Objects Failed: 0", yet the category was in neither this task's export nor the global export. Cause proven by try 2: the same row with the module's ModuleId was created.
3. **ModuleId source (generic, read live):** every standard lookup type of a product carries its module's ModuleId; the GMS, PJB, PJC, PJF, PJO, PJR and PJT lookup types each agree on one value. `scripts/module_id_from_lookups.py` stops if they disagree.
4. `read_import_log.py` prints a false `IMPORT: FAIL` (and exits 1) for this object, as in sitting 3 (second "0 rows" line). The skills say to judge by `Total Objects Failed: 0` and the export read-back.
5. Fresh testers' wrong sentences (fixed in v1.0.1, R re-tests passed): the Step 4 success-line order and the exit code; Step 1 said both CSVs list earlier categories (the entity CSV stays 0).
6. No REST resource is used for attachment categories (FSCR's attachments reference forbids it); the export is the proof.

## Test records (all new, nothing existing changed)
Attachment categories (description "GoSaaS gap fill test attachment category", no entity mapping): GMS `FSCRT_AA_GF_GMA1`, `GMAF`, `GMAR`; PJB `PBA1`, `PBAF`, `PBAR`; PJO `POA1`, `POAF`, `POAR`; PJC `PCA1`, `PCAF`, `PCAR`; PJF `PFA2`, `PFAF`, `PFAR`.

## What is left
Batch 08 (PJT and PJR attachment categories, Expenditure Types, Financial Plan Types, Event Types), then the sitting limit is reached.
