# Project Financial Management, batch 21 result (AB, sitting 9)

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
| Allow Account Updates on Project-Related Distributions | tested | `allow-account-updates-project-distributions` | USER value Y for own test user (U1) 100004744549325; fresh U2F 100004744546766, U3R 100004744547361, U4R 100004743577027 |
| Allow Cost Transactions with Zero Quantity as Nonbillable | tested | `allow-zero-quantity-nonbillable-costs` | SITE N->Y->N 100004744548859 / 100004744543505 |
| Allow People with Future Effective Start Dates as Project Members | tested | `allow-future-dated-people-project-members` | SITE Y->N->Y 100004744546544 / 100004744546559 |
| Require Task Managers to be Project Team Members | tested | `require-task-managers-project-members` | SITE N->Y->N 100004744543556 / 100004744546595 |
| Specify Allocation Method for Zero-Basis Amounts | tested | `allocation-method-zero-basis-amounts` | SITE ERROR->SPREAD_EVENLY->ERROR 100004744548969 / 100004744549000 |
| Total | 5 tested | | |

## Problems and findings
- All 5 tasks use the same package (`FND_APP_PROFILE_OPTION`, `ORA_FND_APP_PROFILE_OPTION_LEVEL`, `FND_APP_PROFILE_VALUE`). The task export is empty until a first value is imported; the option row (the parent) is then built from REST (`profile_value_package.py`).
- Only `PJC_ALLOW_ACCOUNT_OVERRIDE` has the USER level enabled and updatable: tested as one USER value for an own test user (REST read-back, SITE untouched). The others are SITE-only: tested by test-and-restore (change, REST proves it, restore, REST and the whole option row prove the old state; the value differs for about a minute).
- Fresh tests ran three rounds (F v1.0.0, R v1.0.1, R2 v1.0.2). Wording faults found and fixed: export row counts after an earlier import, builder line wording, the example `change:N restore:Y` (reversed for other options), Step 5 must not run in parallel with Step 4, a `#` comment that cut the SCIM command (USER skill). R2 found no wrong sentence. Testers' suggestions left unapplied are listed in each CHANGELOG.
- Option names come from the export's metadata scope (`profileOptionName`). The unit-of-measure task has a second option (`ORA_PJB_AR_INVOICE_LABOR_UOM_HOURS`, no SITE value) that was not touched.

## What is left
See `MODULE_RESULT.md` (sitting 9).
