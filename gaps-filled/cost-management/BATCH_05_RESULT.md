# Cost Management, batch 05 result (AB, sitting 3)

Prefix `GAPFILL_AB_CM5_`. Five cost organization tasks. The own cost organization `GAPFILL_AB_CM4_CO1` could not get a book (see relationships), so the three profile and unit tests use the one cost organization the signed-in account already has a Cost Accountant grant on (as the overhead groups in sitting 1), each with an OWN key that no real item or profile uses: own valuation structure, own item, own empty category.

## Time log (2026-12-03, PC)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Re-judge the written card; read-only exports of all 10 sitting tasks | 06:58 | 07:00 | 1 working + 1 waiting |
| Relationships: 3 tries with diagnosis, compares | 07:01 | 07:06 | 4 working + 4 waiting |
| Valuation unit, own item + item cost profile (2 tries), own category + default cost profile | 07:06 | 07:14 | 6 working + 4 waiting |
| Profit center business unit relationship: probes, try 1 | 07:14 | 07:17 | 2 working + 1 waiting |
| Skills (generator + hand-written), REST name probes | 07:22 | 07:25 | 5 working |
| Sign-in again (not counted) | 07:24 | 07:26 | waiting |
| Fresh tests F (3), fixes v1.0.1, R re-tests (3) | 07:24 | 07:35 | 8 working + 8 waiting |
| Cards, evidence, report | 07:27 | 07:38 | 5 working |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| CST_MANAGE_VALUATION_UNITS | tested | FSM CSV | 11 | 4 | VU1 under own VS1 (100004744525877); F VU2F (refused 100004743560732, then 100004744526849) PASS; R VU3R v1.0.1 + own structure VS3R (100004743561513 / 100004743562128) PASS |
| CST_MANAGE_ITEM_COST_PROFILE | tested | FSM CSV (+ own item by REST) | 12 | 3 | IT1: try 1 refused (100004743560658), try 2 (100004744526714); F IT2F (100004744527602) PASS; R IT3R v1.0.1 (100004744527659) PASS |
| CST_MANAGE_DEFAULT_COST_PROFILES | tested | FSM CSV (+ own category by REST) | 10 | 3 | CT1 (100004744525928); F CT2F (100004744526839) PASS; R CT3R v1.0.1 (100004743560815) PASS |
| CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS | failed (3 tries) | FSM CSV | 10 | 5 | none created: 100004744527530, 100004743561172 refused; 100004744525859 OK but 0 rows |
| ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP | open (1 try) | FSM CSV | 5 | 2 | none created: 100004744526727 refused |
| Total | 3 tested, 1 failed, 1 open | | 48 | 17 | |

Minutes are batch shares; sign-in is not counted. All names start with `GAPFILL_AB_`.

## Problems and findings
- **Relationships failed after 3 tries.** 1) `CST_ORG_FROM_DATE_E`: dates must not be before the cost organization's start (own one starts 2026-12-01). 2) `CST-2385837`: an inventory organization must be active and in a profit center business unit; the own project-tracked organization is a copy of a real one and keeps the real business unit. 3) Without the organization row the import says OK but adds nothing. Cause: no own inventory organization in an own profit center business unit. Next: own business unit with the needed functions on the own legal entity, own organization in it; or REST `costOrganizationRelationships` (GET works, write not tried). A book or organization on a real cost organization is unsafe.
- **Profit center business unit relationship open.** Own business unit refused (`JBO-27014 ProfitCenterBuId ... is required`): it is not a profit center business unit. All files of the task are empty; a row for a real business unit would set its intercompany parties for every flow and cannot be removed, so only an own business unit is safe. 2 tries left.
- **Item cost profiles need `CreationSourceCode`** (`MANUAL`); without it `JBO-27014`. `OrganizationCode` is the item master organization. Oracle stores the start date as `0001/01/01`.
- **Valuation units: one unit per segment combination per structure** (`CST_VUNIT_DUP_SEGMENT_E`, found by the fresh tester). With one inventory organization every new test needs a new own structure; all four AUTO/BOTH x ASSET/EXPENSE structures in set COMMON for `COST_ORG_INV_ORG` are now taken.
- **Default cost profiles are safe only for an own empty category** (own category made by REST `itemCategories`, HTTP 201). Without a category the row would change the default for every new item of the cost book.
- **Wording fixes after fresh tests (v1.0.1, all R PASS, no wrong sentence):** the grant check read the Step 1 zip before Step 1, `<TODAY>` listed twice, `<NAME>` undefined in two skills, the one-unit rule, ledger `Name` vs cost organization name.
- I printed a log line holding the submitting user name to my own screen once; it was not saved anywhere. A small error reader (work folder only) now strips it.

## What is left
Relationships (failed, cause and next step on the card) and the profit center business unit relationship (open, 2 tries left).
