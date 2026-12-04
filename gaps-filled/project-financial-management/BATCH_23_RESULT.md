# Project Financial Management, batch 23 result (AB, sitting 10)

Prefix `GAPFILL_AB_PF23_` (one new code); the two option tasks create no record (test-and-restore). Sitting 10 judged **7 of the 10 planned tasks**; the other 3 were not started (see "What is left").

## Time log (2026-12-05, PC)
| Step | Minutes (estimate) |
|---|---|
| Working (skills, own tests, fresh tests) | 55 |
| Waiting (exports, imports, sub-agents; sign-in not counted) | 40 |
Sign-in of the earlier sitting (01:38) was still valid; no new sign-in was needed. Work ran 02:10 to 02:35.

## Table
| Task | Status | Skill folder | ProcessIds |
|---|---|---|---|
| Manage Project Requirement Statuses | tested (F, R PASS) | `manage-project-requirement-statuses` | own 100004744550036; F 100004743577161; R 100004743578291 |
| Manage Project Resource Management Implementation Options | tested (F PASS) | `manage-project-resource-management-implementation-options` | own 100004744550049 / 100004743578227; F 100004743579165 / 100004743577245 |
| Manage Program Options | tested (F PASS) | `manage-program-options` | own 100004744550063 / 100004743577193; F 100004743578278 / 100004744547595 |
| Configure Project Accounting BF: Borrowed and Lent Options | failed | `configure-project-accounting-borrowed-lent-options` | refused 100004744550150, 100004744550165 |
| Configure Project Accounting BF: Overtime Calculation Indicator | failed | `configure-project-accounting-overtime-calculation-indicator` | refused 100004743578268 |
| Configure Project Accounting BF: Retirement Processing Indicator | failed | `configure-project-accounting-retirement-processing-indicator` | refused 100004743578253 |
| Configure Project Numbering | failed | `configure-project-numbering` | 6 refused (see card) |
| Total | 3 tested, 4 failed | | |

## Problems and findings
- Requirement Statuses lookup type is `PJT_REQMT_STATUS` (found only in the export metadata; REST name searches by "REQUIREMENT" find nothing).
- Both option tasks restored: the whole row compared equal to the first export (changed 0), by own test and by the fresh tester. Each test value lived about 2 minutes.
- **PJF_INSTALLATION tasks (3) and Project Numbering fail for one reason:** Oracle says "You must assign a valid legal entity to the business unit before you can configure this project accounting business function", even for own unit BU3 that has a legal entity association. Next step (GUESS): set the legal entity and Project Accounting function on the unit on the Manage Business Units page, then resend. Numbering also needs coded values: MethodCode A and NumberType N pass the type check; then SourceCode and DeterminantValueId are required (the unit is not resolved as a project unit). Failure protocol: 3 tries done on Borrowed and Lent (2) and Numbering (6, over the limit; diagnosed after each change); Overtime and Retirement had one try each with the same sibling cause.
- Overtime's first export made no ZIP and was repeated.
- Evidence screenshots/txt for batch 23 were not made (sitting ended on the sign-in window); the run folders are in the work folder (outside the repo). Scan of the new folders: no secrets written.

## What is left
3 planned tasks not started: Manage Project Management Implementation Options (export has header only: no existing row, so a load would create the one enterprise row for good: judge unsafe/written), Grants Management Business Unit Implementation Options (empty export, needs a unit with grants setup; likely same blocker as above), Billing RBS Intercompany Indicator (6-file RBS package, needs an own RBS). Also open: Customer Contract Management BF properties x3, Project Unit reporting options, parallel cost programs option (not updatable) and the 3 standard cost collection tasks; then ease 3.
