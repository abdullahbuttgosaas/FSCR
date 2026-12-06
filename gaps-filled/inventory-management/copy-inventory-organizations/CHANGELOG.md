# CHANGELOG: Copy Inventory Organizations

## 1.0.1 (2026-12-07)
- Fixed sentence: what plant_row.py changes (also the Kanban card prefix <NEW>- and 3 flags), in "What it is" and Step 2.
- Notes from tester F: the compare code list names <NEW> and <NEW>- and rows added counts changed own rows too; after-export retry as in Step 1; three other detail objects with 0 rows are normal.
- Re-test R (Sonnet): PASS, GAPFILL_AB_IN8_C1R from GAPFILL_AB_IN6_O5, ProcessId 100004743590840, no wrong sentence.
- Tester suggestions not applied: file order of the row counts in Step 1; long row: lines; log dates a day behind local time; export wait times.

## 1.0.0 (2026-12-07, AB, sitting 8, batch 15)
- Own test: GAPFILL_AB_IN8_C1 from GAPFILL_AB_IN6_O1, ProcessId 100004744557943, first try OK; REST count 1, own master; export compare PASS (37 -> 38); subinventories not copied (4 -> 0).
- Fresh test F (Sonnet): PASS, GAPFILL_AB_IN8_C1F from O3, ProcessId 100004744559822 (its first after-export failed with a call error, re-run OK).
