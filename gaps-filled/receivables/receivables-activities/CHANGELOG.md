# CHANGELOG: Manage Receivables Activities (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Notes added after the fresh test: a business unit name can end with a space (copy exactly); command for DAY; later runs see more rows. Notes only; the F test had passed, so no re-test.
- Tester suggestion not applied: Step 4 reuses Step 1's extract line, which is harmless.

## 1.0.0 (2026-12-07, AB, batch 09)
- Written from the task export (AR_RECEIVABLES_ACTIVITY.csv 178 rows, ORA_LE_RECEIVABLE_ACTIVITY_LEGAL_ENTITY.csv 0 rows).
- Own test: GAPFILL_AB_AR9_RA1 (ADJUST, non-accounting, inactive): ProcessId 100004743594666, 1 row processed, 0 failed; compare 178 -> 179, added 1, removed or changed 0.
- Fresh test (Sonnet, F): GAPFILL_AB_AR9_RA2F on another business unit: ProcessId 100004744564082, PASS first try; read back by AB (179 -> 180, own row only).
