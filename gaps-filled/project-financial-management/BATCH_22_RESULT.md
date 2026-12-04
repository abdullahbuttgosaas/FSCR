# Project Financial Management, batch 22 result (AB, sitting 9)

Prefix `no new record` (no new records: one USER value for an own test user, or a SITE value changed and put back). Profile option tasks of the FND profile package.

## Time log (2026-12-05, PC)

| Step | Minutes |
|---|---|
| Writing, own tests and fresh tests (working; estimates by batch share) | 40 |
| Waiting (exports, imports, sub-agent runs; sign-in not counted) | 45 |

Sign-in 01:38 (browser page finished at the PC), valid for the whole sitting.

## Table

| Task | Status | Skill folder | Own test ProcessIds |
|---|---|---|---|
| Specify Default Expenditure Item Date for Supplier Cost Transactions | tested | `default-expenditure-item-date-supplier-costs` | SITE POTRNSDT->INVTRNSDT->POTRNSDT 100004744543541 / 100004744543581 |
| Specify Number of Days to Display People with Terminated Assignments | tested | `days-to-display-terminated-people` | SITE 0->1->0 100004743576133 / 100004744543622 |
| Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables | tested | `uom-invoice-lines-receivables` | SITE EA->BX->EA 100004744549495 / 100004744547224 |
| Derive Billable Status of Expenditure Items from Work Type | tested | `derive-billable-status-from-work-type` | SITE N->Y->N 100004744547206 / 100004743576158 |
| Derive Work Type for Project Expenditure Items | tested | `derive-work-type-expenditure-items` | SITE N->Y->N 100004744543607 / 100004744549519 |
| Total | 5 tested | | |

## Problems and findings
- All 5 tasks use the same package (`FND_APP_PROFILE_OPTION`, `ORA_FND_APP_PROFILE_OPTION_LEVEL`, `FND_APP_PROFILE_VALUE`). The task export is empty until a first value is imported; the option row (the parent) is then built from REST (`profile_value_package.py`).
- Only `PJC_ALLOW_ACCOUNT_OVERRIDE` has the USER level enabled and updatable: tested as one USER value for an own test user (REST read-back, SITE untouched). The others are SITE-only: tested by test-and-restore (change, REST proves it, restore, REST and the whole option row prove the old state; the value differs for about a minute).
- Fresh tests ran three rounds (F v1.0.0, R v1.0.1, R2 v1.0.2). Wording faults found and fixed: export row counts after an earlier import, builder line wording, the example `change:N restore:Y` (reversed for other options), Step 5 must not run in parallel with Step 4, a `#` comment that cut the SCIM command (USER skill). R2 found no wrong sentence. Testers' suggestions left unapplied are listed in each CHANGELOG.
- Option names come from the export's metadata scope (`profileOptionName`). The unit-of-measure task has a second option (`ORA_PJB_AR_INVOICE_LABOR_UOM_HOURS`, no SITE value) that was not touched.

## What is left
See `MODULE_RESULT.md` (sitting 9).
