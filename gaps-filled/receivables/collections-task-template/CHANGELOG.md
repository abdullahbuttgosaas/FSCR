# CHANGELOG: Manage Collections Task Template (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Notes added after the fresh test: 0 or more templates in the export is normal; rename the .out file too for the second export. Notes only; the F test had passed, so no re-test.
- Tester suggestions not applied: show the full compare line in the Pass text (cosmetic).

## 1.0.0 (2026-12-07, AB, batch 10)
- Try 1 GAPFILL_AB_AR10_TT1 (no ConflictId): refused JBO-27014 ConflictId required (ProcessId 100004743594874); export: nothing created.
- Try 2 GAPFILL_AB_AR10_TT2 (ConflictId 0, one task row with lead time 0): header PASS (ProcessId 100004743592460), export 0 -> 1, REST count 1; task row dropped without a message.
- Try 3 REST POST of a task to TT2: refused HTTP 400 'You must enter a positive number'; nothing created.
- Try 4 GAPFILL_AB_AR10_TT3 (task lead time 1): header PASS (ProcessId 100004744564218), export 1 -> 2; task row dropped again. Skill limited to the header, limit written as VERIFIED.
- Fresh test F: GAPFILL_AB_AR10_TT5F, ProcessId 100004743593896, PASS first try; read back by AB by REST (count 1, inactive).
