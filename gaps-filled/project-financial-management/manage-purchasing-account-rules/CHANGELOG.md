# Changelog: Manage Purchasing Account Rules

## v1.0.0 (2026-12-05, AB, sitting 7)
- Skill written and tested live: tested.
- Own record: GAPFILL_AB_PF17_PO1 (ProcessId 100004743574186).
- Batch 17. First import attempt failed before any process started (HTTP 400): the ZIP had been built from the export of the Payables sister task. Rebuilt from this task's own export: passed (ProcessId 100004743574186).
- Earlier tries: HTTP 400 on the first attempt (ZIP built from a sister task export), nothing created.
- Fresh test: yes (fresh F PASS, no wrong sentence) Records: GAPFILL_AB_PF17_PO1F (100004743575828, fresh F). Suggestions not applied: grep exit code note; note that earlier test rules show as 'no'.
