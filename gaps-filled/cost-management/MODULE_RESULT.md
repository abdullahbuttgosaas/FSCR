# Cost Management: module result

Module owner: a colleague (had not started). Gaps: 30 (27 route only, 3 neither), from `gaps-filled/gap_index.csv`. No module test `coverage.csv` exists for this module; the gap index gave the tasks and levels. Files: `my_gaps.csv` (decision per task), `MODULE_TRACKER.csv` (live tracker, rebuilt from the cards by `scripts/build_module_tracker.py`), `BATCH_NN_RESULT.md`, one folder per task (`SKILL.md`, `STATUS.md`, `CHANGELOG.md`), `evidence/batch-NN/<TASK_CODE>/` (01 to 05 .txt), `scripts/`.

## Cumulative counts (all sittings)

| Sittings | Tested | Written (unsafe) | Failed | Screen-only | Left (open) | Total |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 10 | 0 | 0 | 0 | 20 | 30 |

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
