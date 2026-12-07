# Receivables batch 13 result (AB, sitting 6, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR13_*`. Route: FSCR task-level FSM CSV export and import; read back by export and REST.

## Time log
| Item | Time |
|---|---|
| Start: read-only exports of the 4 tasks | 04:36 - 04:41 |
| Collections task default profile option: build, load, REST, export | 05:05 - 05:12 |
| Fresh test F | 05:18 - 05:22 |
| Collections methods, preferences, Bill Management options: judged and written (unsafe) | 05:20 - 05:27 |
| Finish (cards, tracker, evidence) | 05:28 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| IEX_MANAGE_COLLECTIONS_TASK_DEFAULT_PROFILE_OPTION | tested | 10 | 8 | options GAPFILL_AB_AR13_PO3, _PO6F (no value) | 100004744564390, 100004743592980 (F) |
| ORA_IEX_MANAGE_COLLECTIONS_METHODS | written (unsafe to test) | 5 | 2 | none | none |
| IEX_MANAGE_COLLECTIONS_PREFERENCES | written (unsafe to test) | 5 | 2 | none | none |
| ORA_ARB_SETUP_BILL_MANAGEMENT_SYSTEM_OPTIONS | written (unsafe to test) | 5 | 2 | none | none |
| **Total** | 1 tested, 3 written | **25** | **14** | | |

## Problems and findings
- **Collections profile option:** same helper and template as batch 12; Collections module id from REST flexfield `IEX_BANKRUPTCIES_FLEX` (695). F passed first try; notes only after.
- **Collections methods and preferences (unsafe):** both tasks export the same `IEX_APP_PREFERENCE.csv`, 37 fixed global rows of set `COMMON` (the method is row `IEX_COLLECTIONS_METHOD`). No own record is possible; a test would overwrite a live global setting.
- **Bill Management system options (unsafe):** one `GLOBAL` options row; preference items act per real business unit; provisionable roles open existing roles to self-service users.
