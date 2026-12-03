# Cost Management: module result

Module owner: a colleague (had not started). Gaps: 30 (27 route only, 3 neither), from `gaps-filled/gap_index.csv`. No module test `coverage.csv` exists for this module; the gap index gave the tasks and levels. Files: `my_gaps.csv` (decision per task), `MODULE_TRACKER.csv` (live tracker, rebuilt from the cards by `scripts/build_module_tracker.py`), `BATCH_NN_RESULT.md`, one folder per task (`SKILL.md`, `STATUS.md`, `CHANGELOG.md`), `evidence/batch-NN/<TASK_CODE>/` (01 to 05 .txt), `scripts/`.

## Cumulative counts (all sittings)

| Sittings | Tested | Written (unsafe) | Failed | Screen-only | Left (open) | Total |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 10 | 0 | 0 | 0 | 20 | 30 |
| 1 + 2 | 19 | 1 | 0 | 0 | 10 | 30 |
| 1 + 2 + 3 | 23 | 2 | 2 | 2 | 1 | 30 |

## Sitting 3 (AB, 2026-12-03, PC; batches 05 and 06)

Prefixes `GAPFILL_AB_CM5_` (batch 05) and `GAPFILL_AB_CM6_` (batch 06). 10 tasks worked: 4 tested, 1 written (unsafe), 2 failed (3 tries each), 2 screen-only, 1 open (1 try, cause known). One new sign-in during the sitting.

| Task | Status | Working min | Waiting min | Test records (own; fresh F; R) |
|---|---|---:|---:|---|
| CST_MANAGE_VALUATION_UNITS | tested | 11 | 4 | CM5_VU1; VU2F; VU3R (+ own structure CM5_VS3R) |
| CST_MANAGE_ITEM_COST_PROFILE | tested | 12 | 3 | own items CM5_IT1; IT2F; IT3R |
| CST_MANAGE_DEFAULT_COST_PROFILES | tested | 10 | 3 | own categories CM5_CT1; CT2F; CT3R |
| ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW | tested | 9 | 3 | CM6_DS1; DS2F; DS3R (all DRAFT) |
| ORA_FOS_MANAGE_SYSTEM_OPTIONS | written (unsafe) | 3 | 1 | none (one shared global row) |
| CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS | failed | 10 | 5 | none (3 tries) |
| ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS | failed | 9 | 5 | none (3 tries) |
| ORA_FOS_IMPORT_CUSTOMER | screen-only | 3 | 1 | none |
| ORA_CST_QUICK_SETUP | screen-only | 3 | 1 | none |
| ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP | open | 5 | 2 | none (1 try) |
| Total | 4 tested, 1 written, 2 failed, 2 screen-only, 1 open | 75 | 28 | |

Minutes are batch shares; sign-in is not counted. ProcessIds are on each card and in `BATCH_05_RESULT.md` / `BATCH_06_RESULT.md`.

### Records made in sitting 3 (all stay; none is used by real work)
- Valuation units `GAPFILL_AB_CM5_VU1`, `VU2F`, `VU3R` under own structures (`GAPFILL_AB_CM2_VS1`, `VS2F`, new `GAPFILL_AB_CM5_VS3R`) on the cost organization the account has a grant on.
- Items `GAPFILL_AB_CM5_IT1`, `IT2F`, `IT3R` (REST, master and one inventory organization) with item cost profile rows.
- Categories `GAPFILL_AB_CM5_CT1`, `CT2F`, `CT3R` (REST, no items) with default cost profile rows.
- Drop ship flows `GAPFILL_AB_CM6_DS1`, `DS2F`, `DS3R` (DRAFT, auto-activate N).

### Lessons
1. A cost organization made by CSV is not in the relationships export until it has a book, and a book is only taken together with an inventory organization of a profit center business unit (`CST-2385837`); dates must not be before the cost organization start.
2. Item cost profiles need `CreationSourceCode` `MANUAL`; Oracle stores start dates `0001/01/01`.
3. A valuation structure takes one unit per segment combination (`CST_VUNIT_DUP_SEGMENT_E`).
4. Shipment flows need a financial route with a Receivables invoice type; drop ship flows do not.
5. Default cost profile tests are safe only with an own empty category.

### Next sitting (1 open + 2 failed with a known next step)
1. `ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP` (open, 2 tries left): an own business unit that Oracle lists as a profit center business unit (with business functions), own supplier (exists) and own customer.
2. `CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS` (failed): same own profit center business unit, then an own inventory organization in it; or REST `costOrganizationRelationships`.
3. `ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS` (failed): a Receivables intercompany invoice type and the business unit relationships of item 1.

## Sitting 2 (AB, 2026-12-03, PC; batches 03 and 04)

Prefixes `GAPFILL_AB_CM3_` (batch 03) and `GAPFILL_AB_CM4_` (batch 04). 10 tasks worked: 9 tested, 1 written (unsafe), 0 failed, 0 screen-only. The sitting was stopped once by the usage limit (04:47 to 06:30) and continued after a new sign-in; nothing was redone.

| Task | Status | Working min | Waiting min | Test records (own; fresh F; R) |
|---|---|---:|---:|---|
| CST_MANAGE_COST_COMPONENT_MAPPINGS | tested | 10 | 3 | CM3_MP2; MP4F; MP5R |
| CST_MANAGE_OVERHEAD_EXPENSE_POOLS | tested | 6 | 2 | CM3_EP1; EP2F |
| ORA_FOS_MANAGE_TRADE_QUALIFIER | tested | 6 | 2 | CM3_QS1; QS2F |
| ORA_FOS_DEFINE_TRANSFER_PRICING_RULES | tested | 6 | 2 | CM3_TP1; TP2F |
| ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES | tested | 14 | 4 | CM3_TA1; TA2F; TA3R; TA4R |
| ORA_RCS_MANAGE_PROJECT_TYPE_COST_EXCLUSIONS | tested | 9 | 5 | CM4_PT1; PT2F; PT3R; PT4R (each an own project type + its row) |
| CST_MANAGE_COST_ORGANIZATIONS | tested | 8 | 4 | CM4_CO1; CO2F (code C2F); C3R |
| ORA_CST_MANAGE_COST_ORG_DATA_ACCESS | tested | 6 | 2 | users CM4_U1, U2F with grants on CM4_CO1 |
| ORA_RCS_MANAGE_PROJECT_ATTRIBUTE_DEFAULTS | tested | 10 | 5 | rows on own orgs MF_O3F, CM4_O1; O2F; O3R |
| ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES | written (unsafe) | 4 | 1 | none |
| Total | 9 tested, 1 written | 79 | 30 | |

Minutes are batch shares; sign-in and the stop are not counted. ProcessIds are on each card and in `BATCH_03_RESULT.md` / `BATCH_04_RESULT.md`. Failed: none.

### Written (unsafe): Manage Default Expenditure Types
Only 4 seeded SCM transaction type rows exist (no new prefix row possible); a test would set a shared default that every project-tracked transaction of that type uses, and an FSM CSV import is not known to clear the value back to empty, so it cannot be put back. Safe on an environment we own, or after proof that an empty `ExpenditureTypeName` import clears the value (then test-and-restore).

### Test records created in sitting 2 (all new; nobody uses them)
- Cost component mapping groups `GAPFILL_AB_CM3_MP2`, `MP4F`, `MP5R` (FREIGHT to own element `GAPFILL_AB_CM1_CE1`); try `MP1` created nothing.
- Overhead expense pools `GAPFILL_AB_CM3_EP1`, `EP2F`.
- Financial orchestration qualifiers `GAPFILL_AB_CM3_QS1`, `QS2F`; transfer pricing rules `TP1`, `TP2F`; documentation and accounting rule sets `TA1`, `TA2F`, `TA3R`, `TA4R` (no flow uses them).
- Project types `GAPFILL_AB_CM4_PT1`, `PT2F`, `PT3R`, `PT4R` and their cost exclusion rows (no project uses these types).
- Cost organizations `GAPFILL_AB_CM4_CO1`, `GAPFILL_AB_CM4_CO2F` (code `GAPFILL_AB_CM4_C2F`), `GAPFILL_AB_CM4_C3R` on own test legal entity `GAPFILL_AB_B14_LE1` (no inventory organization or book attached).
- Test users `GAPFILL_AB_CM4_U1`, `U2F` (Cost Accountant only, `@example.com` mailboxes, nobody signs in) with data access to `GAPFILL_AB_CM4_CO1`.
- Inventory organizations `GAPFILL_AB_CM4_O1`, `O2F`, `O3R` (project-tracked copies) and project attribute default rows on them and on `GAPFILL_AB_MF_O3F` (an active project referenced, not changed).

### Lessons learned (sitting 2)
1. Cost component mappings need `ObjectVersionNumber` 1 on every row, else "Insufficient data received from the service" and nothing is created.
2. Cost organization code (`OrgInformation2`) takes at most 18 characters; a longer one gives the misleading "You must provide a value for the Cost Organization Code".
3. Project attribute defaults accept only project-tracked organizations; make one with `scripts/project_plant_row.py` (copy of a project-tracked self-master org row).
4. Cost organization data access = REST `dataSecurities`, context `Cost organization`, role Cost Accountant; a new cost organization is in the value list at once.
5. `financialOrchestrationQualifiers` is a REST resource (read only here); FOS rules and cost objects otherwise have none.
6. `inspect_export.py --grep` shows at most 3 matching rows; use `--rows N` for a full check.
7. My skill generator passes JSON strings: write long multi-line sections from a plain file, never by string replace (a replace left literal `
` in commands once; caught by the R tester).

### What is left for the next sitting (10 open, my suggested order)
1. `CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS`, `CST_MANAGE_DEFAULT_COST_PROFILES`, `CST_MANAGE_VALUATION_UNITS`, `CST_MANAGE_ITEM_COST_PROFILE`: the own cost organization `GAPFILL_AB_CM4_CO1`, own cost books, profiles, valuation structures and project-tracked organizations now exist. Rows naming a cost organization need the SIGNED-IN account's grant on it (sitting 1 lesson 2): check `scripts/cost_org_access.py`; a grant for the signing-in person is real-user access, so ask AB first, or treat as written (unsafe) with that reason.
2. `ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP` (own test business unit from common-features).
3. `ORA_FOS_MANAGE_SYSTEM_OPTIONS` (one global row: test-and-restore or written unsafe).
4. `ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS`, `ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW` (long chains; own qualifier, pricing and documentation rules now exist).
5. `ORA_FOS_IMPORT_CUSTOMER`, `ORA_CST_QUICK_SETUP` (level neither: prove CSV export and REST on the card before calling them screen-only).

## Sitting 1 (AB, 2026-12-03, PC; batches 01 and 02)

Prefix `GAPFILL_AB_CM1_` (batch 01) and `GAPFILL_AB_CM2_` (batch 02). Route for all 10: FSM CSV task-level import of only new rows; proof = before/after export compare (only prefix rows added, existing changed 0); REST read-back where a resource exists (landed cost charges, reference types, routes; standard lookups).

| Task | Status | Working min | Waiting min | Test records (own; fresh F; R) |
|---|---|---:|---:|---|
| CST_MANAGE_COST_ELEMENTS | tested | 6 | 2 | CM1_CE1; CM1_CE2F |
| CST_MANAGE_COST_ANALYSIS_GROUPS | tested | 6 | 2 | CM1_AG1/AC1; CM1_AG2F/AC2F |
| ORA_CML_SET_UP_CHARGE_NAMES | tested | 6 | 2 | CM1_CH1; CM1_CH2F |
| ORA_CML_SET_UP_REFERENCE_TYPES | tested | 6 | 2 | CM1_RT1; CM1_RT2F |
| ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES_LOOKUPS | tested | 6 | 2 | CM1_LK1/LC1; CM1_LK2F/LC2F |
| CST_MANAGE_COST_BOOKS | tested | 6 | 3 | CM2_BK1; CM2_BK2F |
| CST_MANAGE_VALUATION_STRUCTURES | tested | 9 | 3 | CM2_VS1; CM2_VS2F |
| ORA_CML_SET_UP_ROUTES | tested | 6 | 3 | CM2_RO1; CM2_RO2F |
| CST_MANAGE_OVERHEAD_COST_ELEMENT_GROUPS | tested | 15 | 4 | CM2_OG1; CM2_OG2F; CM2_OG3R |
| CST_MANAGE_COST_PROFILES | tested | 7 | 2 | CM2_CP1; CM2_CP2F |
| Total | 10 tested | 73 | 25 | 21 records |

Sitting wall clock 02:30 to 03:08 (sign-in 1 minute, not counted). All names above carry the prefix `GAPFILL_AB_`. ProcessIds are on each card and in the batch reports. Failed: none.

### Test records created (all new; nobody uses them)
- Cost elements `GAPFILL_AB_CM1_CE1`, `CE2F` (OVERHEAD, set COMMON).
- Cost analysis groups `GAPFILL_AB_CM1_AG1`, `AG2F` with codes `AC1`, `AC2F`.
- Landed cost charges `GAPFILL_AB_CM1_CH1`, `CH2F`; reference types `RT1`, `RT2F`; routes `GAPFILL_AB_CM2_RO1`, `RO2F`.
- SCM common user lookup types `GAPFILL_AB_CM1_LK1`, `LK2F` with codes `LC1`, `LC2F`.
- Cost books `GAPFILL_AB_CM2_BK1`, `BK2F` (not attached to any cost organization).
- Valuation structures `GAPFILL_AB_CM2_VS1` (COMMON, BOTH, EXPENSE), `VS2F` (COMMON, AUTO, EXPENSE).
- Cost profiles `GAPFILL_AB_CM2_CP1` (on VS1), `CP2F` (on VS2F); not assigned as defaults or to items.
- Overhead cost element groups `GAPFILL_AB_CM2_OG1`, `OG2F`, `OG3R` in the one cost organization the test account has a Cost Accountant grant on (no overhead rule uses them).

### Lessons learned
1. Cost accounting objects have no REST resource (`costElements`, `costBooks`, `valuationStructures`, `costProfiles`, `costAnalysisGroups`, `costElementGroups`: HTTP 404); landed cost ones do (`landedCostCharges`, `landedCostReferenceTypes`, `landedCostRoutes`). `costOrganizations` and `costOrganizationsLOV` exist (read only here).
2. Rows naming a cost organization are refused unless the signed-in account has a data grant on it (`CostOrganizationId isn't valid`). Use `scripts/cost_org_access.py` first. If the remaining cost organization tasks need a cost organization the account cannot use, the safe way is an own test cost organization (Manage Cost Organizations) plus a grant on it for an own test user, never a new grant for a real person.
3. Valuation structures: the attribute set must be new within the reference data set (`CST_VSTRC_DUPLICATE_STRUCT_E`).
4. `ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES_LOOKUPS` exports the same user lookups as the Inventory SCM common lookups task: run those tests one after the other.
5. Oracle read timeouts during FSCR's import poll: never import again; prove by export compare and fetch the log later with `shared/.../get_setup_task_csv_import_result.py --task-code <T> --process-id <P> --output <FILE>`.
6. Skills were rendered from one template, so one wording fix touches all ten. Tester suggestions not applied (each needs a re-test): Step 3 dropped-connection / no-log wording (3 testers), export command for a prerequisite checked in another task's export, `--rows` with `--grep`, Step 1 row counts that read as fixed.

### What is left for the next sitting (20 open, my suggested order, easiest first)
1. `CST_MANAGE_COST_COMPONENT_MAPPINGS` (needs own cost elements: done).
2. `CST_MANAGE_OVERHEAD_EXPENSE_POOLS` (own overhead element).
3. `ORA_FOS_MANAGE_TRADE_QUALIFIER`, `ORA_FOS_DEFINE_TRANSFER_PRICING_RULES`, `ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES` (new stand-alone financial orchestration rules expected).
4. `ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES`, `ORA_RCS_MANAGE_PROJECT_ATTRIBUTE_DEFAULTS`, `ORA_RCS_MANAGE_PROJECT_TYPE_COST_EXCLUSIONS` (check the export first).
5. `CST_MANAGE_COST_ORGANIZATIONS` (own test cost organization on an own test legal entity / business unit), then `CST_MANAGE_VALUATION_UNITS`, `CST_MANAGE_DEFAULT_COST_PROFILES`, `CST_MANAGE_ITEM_COST_PROFILE`, `CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS` (need a cost organization the account may use; see lesson 2).
6. `ORA_CST_MANAGE_COST_ORG_DATA_ACCESS` (neither: REST `dataSecurities` on an own test user, like Manufacturing plant data access).
7. `ORA_FOS_MANAGE_SYSTEM_OPTIONS` (one global row: test-and-restore or written unsafe), `ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP`, `ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS`, `ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW` (long chains).
8. `ORA_FOS_IMPORT_CUSTOMER`, `ORA_CST_QUICK_SETUP` (neither: prove CSV and REST before calling them screen-only).
Optional: one wording pass over the 10 skills (lesson 6) with R re-tests.
