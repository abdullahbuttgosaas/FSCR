# Receivables batch 07 result (AB, sitting 4, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR7_*`. Route: FSCR task-level FSM CSV export and import; read back by REST (note types) and a second export.

## Time log
| Item | Time |
|---|---|
| Start (reading rules, cards, tracker) | 01:40 |
| Sign-in (cached sign-in, waiting time) | 01:48 |
| Exports and own live tests | 01:49 - 02:04 |
| Skills written | 02:00 - 02:06 |
| Fresh tests (2 at a time, Sonnet) | 02:06 - 02:16 |
| Finish (cards, tracker, evidence) | 02:30 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| AR_MANAGE_RECEIVABLES_NOTE_TYPE | tested | 9 | 4 | GAPFILL_AB_AR7_NT1, GAPFILL_AB_AR7_NT2F (codes of ZMM_NOTE_TYPE) | 100004743592114, 100004744563776 |
| IEX_MANAGE_COLLECTIONS_NOTE_TYPE | tested | 7 | 4 | GAPFILL_AB_AR7_CNT1, GAPFILL_AB_AR7_CNT2F | 100004743592195, 100004744559897 |
| AR_MANAGE_RECEIVABLES_NOTE_TYPE_MAPPING | tested | 15 | 5 | objects GAPFILL_AB_AR7_OB1, _OB2F + mappings to GAPFILL_AB_AR7_NT1 | 100004744563643, 100004744559882 |
| IEX_MANAGE_COLLECTIONS_NOTE_TYPE_MAPPING | tested | 8 | 5 | objects GAPFILL_AB_AR7_COB1, _COB2F + mappings to GAPFILL_AB_AR7_CNT1 | 100004743590998, 100004743593035 |
| **Total** | 4 tested | **39** | **18** | 8 records sets | |

All 4 fresh tests (F) passed without help on the first try. Tester notes were only notes (mkdir RUN, a Bash line for the meaning, counts drift, use the new folder name after a NO ZIP re-run); they were added as notes, so no re-test was needed (CHANGELOG of each skill).

## Findings
- Receivables and Collections note types are codes of the shared lookup type `ZMM_NOTE_TYPE` (same as Revenue Management and Project note types). The tested Revenue Management recipe worked unchanged.
- Both mapping tasks export the same objects and mappings (scope web application `Receivables`, mapping type `ZMM_NOTE_TYPE`). A NEW own object row (`ORA_OBJECT_LOOKUP`, ModuleId read from the export) can be loaded together with its mapping in one package, so no existing object's note types change and no test object slot is used up.
- The network dropped twice (`WinError 10060`) after the import had started; the imports finished in Oracle. The log was fetched with `get_setup_task_csv_import_result.py`; nothing was imported twice. One after-export made no ZIP and was run again.

## What is left
Batch 08 (4 flexfield tasks) in this sitting; then 35 open tasks for later sittings (see MODULE_RESULT.md).
