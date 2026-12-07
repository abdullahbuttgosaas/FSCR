# CHANGELOG: Manage Revenue Contingency Assignment Rules (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Corrected after the fresh test: the import log lists 8 'Completed successfully' objects, not four (our log reader showed 4). Number only; the F test had passed, so no re-test. Note added that later runs list earlier test rows.

## 1.0.0 (2026-12-07, AB, batch 10)
- Written from the task export (9 CSVs under the seeded context AR_REVENUE_DEFERRAL_REASONS; 0 query groups, 0 queries). New helper scripts/rule_rows.py (copies the context row unchanged, adds one group and one disabled query, stops on a used name).
- Own test: GAPFILL_AB_AR10_QG1 + GAPFILL_AB_AR10_Q1 (EnabledFlag N): ProcessId 100004743593877, 8 objects, 0 failed; compare: group +1, query +1, context changed 0, all else unchanged.
- Fresh test (Sonnet, F): GAPFILL_AB_AR10_QG2F + GAPFILL_AB_AR10_Q2F: ProcessId 100004744564242, PASS first try; read back by AB (group 1 -> 2, query 1 -> 2, context unchanged).
- Tester suggestions not applied: show before/after counts in the Pass text.
