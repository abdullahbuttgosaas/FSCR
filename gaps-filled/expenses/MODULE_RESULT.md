# Expenses: module result

Filled by AB with Claude. Prefix `GAPFILL_AB_E<batch>_`. Gap list: 33 Expenses rows of `gaps-filled\gap_index.csv` (28 route only, 5 neither; see `my_gaps.csv`). Order and first judgement from the read-only assessment `EXPENSES_ASSESSMENT.md` (2026-11-30).

## Cumulative counts (all sittings)
| Status | Tasks |
|---|---:|
| tested | 28 |
| written (unsafe to test) | 0 |
| failed | 2 |
| screen-only | 3 |
| open (left) | 0 |
| **Total** | **33** |

Working minutes all sittings: 106 + 124 + 139 + 43 = **412** (33 tasks, about 12 per task); waiting minutes: 37 + 37 + 44 + 12 = **130**.

## Sitting 4 (2026-11-30, batch 07): module finished

### Counts this sitting
3 tasks worked: **2 tested**, 0 written, **1 failed**, 0 screen-only. Nothing open is left.

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 07 | Manage Travel Partner Integrations | tested | 21 | 6 |
| 07 | Link Corporate Expense Policies | tested | 13 | 4 |
| 07 | Manage Corporate Cards | failed | 9 | 2 |
| | **Total** | | **43** | **12** |

Wall clock 21:28 to 21:55.

### Failed tasks
- **Manage Corporate Cards:**
  - Cause: no CSV (flag N), and the REST card resource is GET only.
  - The file route needs an own card program, and the test user is refused file upload.
  - Next step: a person makes a test card issuer on the page, the card programs skill is rerun, then a test card file is uploaded.
- **Manage Corporate Card Programs** (from sitting 2) is still failed for the same reason: it needs that test issuer.

### Test records created (all new, nobody uses them)
- Travel partner integrations `GAPFILL_AB_E7_TP1/TP2F/TP3R` (code `THIRD_PARTY`, no booking sites). TP1's placeholder `SSOLink` is now empty because of a shared partner-level column (see finding 2).
- Policy link option and setting on own test units `GAPFILL_AB_B15_BU3` and `BU4F` (links on `example.invalid`).
- ProcessIds: `BATCH_07_RESULT.md` and each `STATUS.md`.

### Findings (details in BATCH_07_RESULT.md)
1. Travel Partner Integrations is not unsafe: an own PREFIX name makes a new record, and no partner credentials are needed.
2. Rows of one partner code share partner-level columns such as `SSOLink`. Tests must use a code that no live partner uses; the skill checks this.
3. The corporate policy link is a business-unit option and setting (`ENABLE_TA_URL`, `TERMS_AGREEMENTS_URL`), loaded through the cash advance settings package.

## Sitting 3 (2026-11-30, batches 05 and 06)

### Counts this sitting
10 tasks worked: **8 tested**, 0 written, 0 failed, **2 screen-only**.

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 05 | Manage Corporate Card Transaction Submission Policies | tested | 14 | 4 |
| 05 | Manage Corporate Card Usage Policies | tested | 12 | 4 |
| 05 | Manage Expense Report Audit Selection Rules | tested | 14 | 4 |
| 05 | Manage Expense Report Audit and Receipt Rule Assignments | tested | 12 | 4 |
| 05 | Manage Terms and Conditions of Expense Reimbursement | tested | 19 | 6 |
| 06 | Manage Corporate Card Expense Types Mapping | tested | 21 | 6 |
| 06 | Manage Expense Report Audit Rules by Expense Templates and Types | tested | 21 | 6 |
| 06 | Manage Cumulative Mileage Determinants | tested | 20 | 5 |
| 06 | Manage Expense Audit List Membership | screen-only | 3 | 3 |
| 06 | Manage Expense Approval Rules | screen-only | 3 | 2 |
| | **Total** | | **139** | **44** |

Wall clock 18:50 to 19:09 and 21:00 to 21:30. From 19:09 to 21:00 the work stopped at the org's monthly Claude spend limit (the first fresh round was cut off before any import; nothing created); after the reset the sign-in was renewed and the testers resumed. Tests ran in parallel, so the task minutes add up to more than the wall clock.

### Failed tasks
None this sitting. Still failed from sitting 2: Manage Corporate Card Programs (needs a test issuer made on the page).

### Test records created (all new, nobody uses them)
- Settings on own test units `GAPFILL_AB_B15_BU1/BU2F/BU3/BU4F/BU5R`: card age limit (`CC_TRX_AGE_LIMIT`), card usage limits (MISC), terms option + setting, cumulative mileage determinants.
- Audit selection rules `GAPFILL_AB_E5_AS1/AS2F/AS3R` and receipt rules `GAPFILL_AB_E5_RA1/RA2F/RA3R`, each assigned to an own test unit.
- Terms lookup codes `GAPFILL_AB_E5_TC1/TC2F/TC3R` (type `ORA_EXM_TERMS_AGRMT`).
- Expense templates and types `GAPFILL_AB_E6_TPL1/TYP1`, `TPL2F/TYP2F`, `TPL3R/TYP3R` with card mappings of own codes `GAPFILL_AB_E1_CET1/CET2F/CET3R`.
- Expense-type audit rule sets `GAPFILL_AB_E6_ATR1/ATR2F/ATR3R`, each assigned to its own unit.
- ProcessIds: `BATCH_05_RESULT.md`, `BATCH_06_RESULT.md` and each `STATUS.md`.

### Findings (details in the batch reports)
1. Terms and Conditions (flag N) loads through other Expenses packages: lookup code, then option + setting on the unit.
2. A new own rule and its assignment go in one import (rule + assignment rows).
3. A template with card mapping on needs a default expense type, or the whole template is refused.
4. Cumulative mileage determinants are per business unit (legal entity stored empty).
5. `read_import_log.py` gives a false FAIL for two tasks (last row total is 0); the export compare is the proof.
6. New helper `scripts/bu_rows.py` (rows for a unit + code; for units that already hold other settings).

### Left for the next sitting (3 open)
1. Manage Travel Partner Integrations: judge against the unsafe rule (needs a real travel partner's endpoints and account).
2. Manage Corporate Cards and Link Corporate Expense Policies: flag N; route not ruled out (card file processing; policy link setting).
3. Card programs (failed) after a test issuer is made on the page.

## Sitting 2 (2026-11-30, batches 03 and 04)

### Counts this sitting
10 tasks worked: **8 tested**, 0 written, **1 failed**, **1 screen-only**.

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 03 | Manage Travel Itinerary Validation Rules | tested | 15 | 4 |
| 03 | Manage Expense Report Auditing Lookup Types | tested | 8 | 3 |
| 03 | Manage Corporate Card Issuer Product Codes | tested | 8 | 3 |
| 03 | Manage Personal Expense Categorization | tested | 11 | 3 |
| 03 | Manage Corporate Card Expense Type Mapping Rules | tested | 12 | 3 |
| 04 | Manage Corporate Card Issuers | screen-only | 12 | 4 |
| 04 | Manage Corporate Card Programs | failed | 17 | 5 |
| 04 | Manage Policies by Expense Category | tested | 11 | 4 |
| 04 | Manage Delegations | tested | 16 | 4 |
| 04 | Manage Cash Advance and Authorization Policies | tested | 14 | 4 |
| | **Total** | | **124** | **37** |

Wall clock 17:54 to 18:36 (sign-in 17:55). Tests ran in parallel, so the task minutes add up to more than the wall clock.

### Failed tasks
- Manage Corporate Card Programs: every import refused with `You must provide a value for the Card Issuer Site attribute` (also a round trip of a working program); nothing created. Cause (GUESS): the only issuer's site name ends with a space. Next step: a person creates one test issuer on the page (PREFIX name, site without a trailing space), then rerun `manage-corporate-card-programs/SKILL.md`.

### Test records created (all new, nobody uses them)
- Travel itinerary rule sets `GAPFILL_AB_E3_TVR1` to `TVR5R` (rules disabled, no partner).
- Lookup codes `GAPFILL_AB_E3_ARS1/ARS2F` (EXM_AUDIT_REASON), `GAPFILL_AB_E3_MPC1/MPC2F` (EXM_MC_PRODUCT_CODE).
- Personal expense rows for own codes `GAPFILL_AB_E1_CET1/CET2F/CET3R`.
- Mapping rules `GAPFILL_AB_E3_MAP1/MAP2F/MAP3R` (own SIC code to own card expense type).
- Draft miscellaneous policies `GAPFILL_AB_E4_MP1/MP2F` (no lines).
- Delegations between own test workers, comments `GAPFILL_AB_E4_DL1/DL2F/DL3R`.
- Cash advance settings on own test units `GAPFILL_AB_B15_BU1/BU2F/BU5R`.
- ProcessIds: `BATCH_03_RESULT.md`, `BATCH_04_RESULT.md` and each `STATUS.md`.

### Findings (details in the batch reports)
1. Keep every file of a hierarchical package in the ZIP (`--only` gave errors though rows were created).
2. Build the package from the same task's export (another task's package: HTTP 400).
3. Issuers: the CSV only references an existing party; REST refuses the usage (screen-only).
4. Delegation row values come from REST publicWorkers; new helper `scripts/delegation_row.py`.
5. Expenses accepts business-unit settings on an own test BU; option rows go in `EXM_SETUP_OPTION.csv`.

### Left for the next sitting (13 open)
1. Business-unit tasks (8), now proven possible on an own test BU: card transaction submission and usage policies, terms and conditions, report audit rules (own rule on own BU), audit rules by templates and types, audit rule assignments, card expense types mapping, cumulative mileage determinants.
2. Judge: Travel Partner Integrations (partner credentials), Corporate Cards and Link Corporate Expense Policies (flag N), Expense Audit List Membership and Expense Approval Rules (likely screen-only, proof on their own cards).
3. Card programs (failed) after a test issuer is made on the page.

## Sitting 1 (2026-11-30, batches 01 and 02)

### Counts this sitting
10 tasks worked: **10 tested**, 0 written, 0 failed, 0 screen-only.

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 01 | Manage Corporate Card Expense Types | tested | 15 | 5 |
| 01 | Manage Merchant Category Codes | tested | 10 | 4 |
| 01 | Manage MIS Industry Codes | tested | 10 | 4 |
| 01 | Manage Standard Industrial Classification Codes | tested | 10 | 4 |
| 01 | Manage Employee Matching Rules | tested | 11 | 4 |
| 02 | Manage Travel Policy Lookup Types | tested | 9 | 3 |
| 02 | Manage Expense Report Audit Rules | tested | 13 | 4 |
| 02 | Manage Expense Audit List Rules | tested | 9 | 3 |
| 02 | Manage Expense Report Receipt and Notification Rules | tested | 9 | 3 |
| 02 | Manage Descriptive Flexfields for Expense Reports | tested | 10 | 3 |
| | **Total** | | **106** | **37** |

Wall clock 16:40 to 17:34 (54 minutes, including about 18 minutes of sitting set-up and 0.5 minute sign-in, not task time). Tests ran in parallel, so the task minutes add up to more than the wall clock.

### Failed tasks
None.

### Test records created (all new, nobody uses them)
- Lookup codes (Financials generic lookups): `GAPFILL_AB_E1_CET1/CET2F/CET3R` (EXM_CARD_EXPENSE_TYPE), `MCC1/MCC2F/MCC3R` (EXM_MERCHANT_CATEGORY_CODE), `MIS1/MIS2F/MIS3R` (EXM_MIS_INDUSTRY_CODE), `SIC1/SIC2F/SIC3R` (EXM_SIC_CODE), `EMR1` (enabled), `EMR2F/EMR3R` (disabled) (EXM_EMP_MATCH_RULE); `GAPFILL_AB_E2_FT1` (EXM_FUEL_TYPE), `GAPFILL_AB_E2_VT2F` (EXM_VEHICLE_TYPE).
- Expenses rules, none assigned to a business unit: audit rules `GAPFILL_AB_E2_AR1/AR2F/AR3R`, audit list rules `ALR1/ALR2F`, receipt and notification rules `RCR1/RCR2F`.
- Flexfield `EXM_EXPENSE_REPORT_HEADER`: disabled contexts `GAPFILL_AB_E2_CTX1` (segment `SEG1`, ATTRIBUTE_CHAR2) and `CTX2F` (segment `SEG2F`, ATTRIBUTE_CHAR3); no deployment.
- ProcessIds: in `BATCH_01_RESULT.md`, `BATCH_02_RESULT.md` and each `STATUS.md`. One refused try created nothing (100004743491169).

### Findings (details in the batch reports)
1. Expenses lookup tasks use the Financials generic lookup package; `ChangeSinceLastRefresh` = N is required on code and translation rows.
2. REST `expand=lookupCodes` shows only 25 codes; read `child/lookupCodes?limit=500`.
3. A level-S lookup type (`EXM_EMP_MATCH_RULE`) still accepts a new code by CSV; its skill loads test codes disabled.
4. Travel Policy Lookup Types exports the whole Expenses module's lookups: no overlapping imports.
5. Expenses rules are top-level rows keyed by name; a rule without an assignment row is safe. No REST resource for them.
6. Expenses flexfield columns are `ATTRIBUTE_CHARn`; a disabled context needs no deployment.
7. New helpers in `expenses\scripts\`: `generic_lookup_package.py`, `lookup_readback.py`; copies (Expenses-owned) of `build_csv_package.py`, `compare_exports.py`, `read_import_log.py` (judges the last status line), `scope_lookup_types.py`, `build_module_tracker.py`, `lookup_type_row.py`, `dff_context_package.py`.

### Left for the next sitting (23 open, in order)
1. Easy/medium, no business unit: Travel Itinerary Validation Rules, Expense Report Auditing Lookup Types, Corporate Card Issuer Product Codes (read the lookup types live first), Personal Expense Categorization (needs an own card expense type code: `GAPFILL_AB_E1_CET1` exists), Card Expense Type Mapping Rules, Card Issuers, Card Programs, Policies by Expense Category, Delegations (two own test workers).
2. Business-unit tasks (9): the first must build an own `GAPFILL_AB_` test business unit and prove Expenses accepts settings on it (cash advance policies first), then card submission and usage policies, terms and conditions, audit selection rules, audit rules by templates and types, audit and receipt rule assignments (own rules `AR1` and `RCR1` exist), card expense types mapping, cumulative mileage determinants.
3. Judge: Travel Partner Integrations (partner credentials), Corporate Cards and Link Corporate Expense Policies (flag N, route not ruled out), Expense Audit List Membership and Expense Approval Rules (likely screen-only: write the proof on their own cards).
