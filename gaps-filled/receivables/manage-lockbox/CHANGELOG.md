# CHANGELOG: Manage Lockbox (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Notes after the fresh test F: the compare prints 'Status': 'I'; counts grow with earlier tests. Notes only, no re-test.

## 1.0.0 (2026-12-07, AB, batch 11)
- Try 1 GAPFILL_AB_AR11_LB1 (number, BU, status only): refused JBO-27014 for 4 required values (ProcessId 100004743595186); export: not created.
- Try 2 GAPFILL_AB_AR11_LB2 with an existing automatic receipt source, SetCode COMMON, bank origination number, billing location flag N, Status I: ProcessId 100004743592959 PASS; export 0 -> 1 only prefix rows.
- Fresh test F GAPFILL_AB_AR11_LB3F: ProcessId 100004744564461 PASS first try.
