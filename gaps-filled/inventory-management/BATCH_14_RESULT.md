# Batch 14 result: Inventory Management (sitting 7, AB, prefix GAPFILL_AB_)

## Time log (UTC, 2026-12-07)
| Time | Step |
|---|---|
| 19:42-19:52 | Own tests of the 4 batch-14 tasks (inventory document import: network time-out, result fetched by ProcessId), after-exports, REST checks |
| 19:52-20:00 | SKILL.md written, helper doc_pref_rows.py, fresh tests F (2 at a time) |
| 20:00-20:04 | Read backs, note fixes (attribute configuration 1.0.1), cards |

## Tasks
| Task | Status | Working min | Waiting min | Own test (ProcessId) | Fresh test (ProcessId) |
|---|---|---|---|---|---|
| INV_MANAGE_LOT_AND_SERIAL_ATTRIBUTES_MAPPING | tested | 6 | 3 | GAPFILL_AB_IN6_O1 category mapping (100004744557725) | F O3 (100004744557812) |
| ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES | tested | 6 | 6 | GAPFILL_AB_IN6_O1 / GFAB1 line (100004744562473, fetched by ProcessId) | F O3 (100004744557826) |
| ORA_MANAGE_SHIPPING_DOCUMENT_OUTPUT_PREFERENCES | tested | 5 | 3 | GAPFILL_AB_IN6_O1 line, packing slip job (100004744557758) | F O3 (100004744557845) |
| ORA_INVENTORY_ATTRIBUTE_CONFIGURATION | tested | 8 | 4 | GAPFILL_AB_IN6_O1 under ITEM_EXPIRATION_DATE (100004743590500) | F O3 (100004744557861) |

## Problems and findings
- Document output preferences (inventory and shipping share the same CSV pair): a new line for an own organization under an existing header; the header goes in unchanged with `--keep-parent` and the compare shows it changed 0. New helper `scripts/doc_pref_rows.py` (lists jobs; only a job with exactly one open header is used). Lines are per organization: not a shared setting.
- Inventory document import: FSCR lost the connection after the ProcessId; not imported again; result fetched by ProcessId: OK.
- Attribute configuration: Oracle keys the header by ApplicabilityCode inside one file; sending 2 organization-specific headers gave a duplicate-key warning and the row went to the first. The skill sends only the chosen header (`--keep-parent ColumnName=`); the fresh test confirmed it. No new attribute header is created (no permanent slot used).

## What is left
See BATCH_13_RESULT.md: 4 open tasks for the next sitting.
