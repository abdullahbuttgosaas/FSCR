# Changelog

- 2026-12-02 v1.0.0 written and tested by AB (batch 01).
- Own try 1: ProcessId 100004744499070 refused, JBO-27040 (NO in UseLifeInPeriodsFlag / DisabledFlag, one-letter fields); nothing created.
- Own try 2 GAPFILL_AB_1 (life 60): ProcessId 100004744500045, 7 objects succeeded; compare methods 0 -> 1, RESULT PASS.
- Fresh test GAPFILL_AB_F: ProcessId 100004744497269, RESULT PASS (1 -> 2). No wrong sentence.
- Tester suggestions not applied: before-count grows; the 12-character limit leaves about 36 test codes per prefix; read_import_log exits 1 on the false alarm; NAME example differs from worked example (both are examples); no | or = in NAME; print-safe column check of the new row.
