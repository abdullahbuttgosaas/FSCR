# CHANGELOG: Manage Funds Capture Flexfields (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Note added after the fresh test: the export shows more contexts on later runs (earlier test contexts stay). Note only; the F test had passed, so no re-test.
- Tester suggestion not applied: set shell variables at the top of each call (the skill already says variables do not survive).

## 1.0.0 (2026-12-07, AB, batch 09)
- Written from the task export (13 CSVs, 2 IBY flexfields, 5 contexts of other tests) and the Receivables flexfield recipe.
- Own test: GAPFILL_AB_AR9_FCX1 + FSG1 (ATTRIBUTE1, Text 150, disabled) on IBY_PAYMENT_METHODS: ProcessId 100004744562840, 3 rows processed, 0 failed; after-export compare RESULT PASS.
- Fresh test (Sonnet, F): GAPFILL_AB_AR9_FCX2F + FSG2F: ProcessId 100004743592354, PASS first try, EnabledFlag N, DEPLOYED before and after. Read back by AB from the tester's export.
