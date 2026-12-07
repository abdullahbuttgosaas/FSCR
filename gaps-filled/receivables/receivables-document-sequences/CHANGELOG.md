# CHANGELOG: Manage Receivables Document Sequences (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- After the fresh test F: added the one-liner that lists export rows (to copy from) and the one that reads the module id when the export is empty; Step 4 runs only after IMPORT: PASS. Re-test R passed. Notes after R: missing space fixed, 'only if the export is empty', Step 4B repeats only the export command (no re-test needed).

## 1.0.0 (2026-12-07, AB, batch 11)
- Own test GAPFILL_AB_AR11_DS1: ProcessId 100004744564262, 1 row 0 failed; REST 1 row (AR, A, 1); export 0 -> 1 only prefix rows.
- Fresh test F GAPFILL_AB_AR11_DS2F: ProcessId 100004743595323, PASS.
- Re-test R GAPFILL_AB_AR11_DS3R: ProcessId 100004744565229, PASS.
