# Manufacturing, batch 01 result (AB, sitting 1)

Prefix `GAPFILL_AB_MF1_` (fresh testers `GAPFILL_AB_MF_` for plant codes, max 18 characters). One batch of all 5 Manufacturing gaps, easiest first. The module owner had not started; no earlier cards.

## Time log (2026-12-03, PC)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Read context, gap index, helpers | 01:50 | 01:55 | 5 working |
| Sign-in (not counted in any task) | 01:55 | 01:59 | 4 waiting |
| 5 read-only exports + REST probes | 01:59 | 02:03 | 2 working + 2 waiting |
| Own tests: value sets, reason code, supplier, data access | 02:03 | 02:09 | 6 working + 2 waiting |
| Own test: contract plant chain (2 plants, 3 CSV tries, REST PATCH, round trip) | 02:09 | 02:18 | 6 working + 3 waiting |
| 5 skills written, helper plant_row.py | 02:18 | 02:22 | 4 working |
| Fresh tests F (5 in parallel), fixes and re-tests R, R2, R3 | 02:22 | 02:32 | 10 working (sub-agents ran in parallel) |
| Cards, evidence, tracker, reports | 02:28 | 02:36 | 6 working |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| ORA_WIS_MANAGE_PRODUCTION_VALUE_SETS | tested | FSM CSV | 7 | 3 | VS1 (100004744519741); fresh VS2F (100004744521547) PASS |
| ORA_WIE_SMART_OPERATIONS_CONFIGURATIONS | tested | FSM CSV | 8 | 3 | RC1 (100004743559465); fresh RC2F (100004744524569) PASS |
| ORA_RCS_MANAGE_SUPPLIER | tested | REST suppliers | 8 | 1 | SUP1 12341, SUP2 12342; F SUP3F 12343; R SUP4R 12344 PASS |
| ORA_RCS_MANAGE_MFG_PLANT_DATA_ACCESS_FOR_USERS | tested | REST dataSecurities | 15 | 1 | users U1, U2F, U3R, U4R, U5R (one grant each); R3 PASS |
| ORA_RCS_ASSOCIATE_SUPPLIER_W_MFG_ORG | tested | REST invOrgParameters PATCH + task CSV read-back | 20 | 6 | plants O1, O2 (own), O3F (F, failed), O4R (R) PASS; CSV tries 100004744524521, 100004744519752, 100004744519761; round trip 100004744525006 |
| Total | 5 tested | | 58 | 14 | |

Minutes are batch shares; sign-in is not counted.

## Problems and findings
- **Own inventory organizations by CSV:** the Maintenance sitting found REST create of organizations refused; the task `INV_MANAGE_INVENTORY_ORGANIZATIONS` CSV creates one from a copied self-master plant row (new code, name, master, item definition org). New helper `scripts/plant_row.py`.
- **Contract plant:** the task CSV only updates plants that are already contract plants (it inserts otherwise: `FND_CMN_RCRD_VAL`); needs a supplier site ("Contract mfg Flag required data is not available"). The first link is REST `invOrgParameters` PATCH with flag + `SupplierId` + `SupplierSiteId`. `ContractMfgFlag Y` in the inventory organization CSV and a parent-level PATCH are silently ignored. A project-tracked plant cannot be a contract plant (`RCS-3360261`).
- **Supplier sites:** only spend-authorized suppliers (`POZ-2130320`); the signed-in account is not a procurement agent in any business unit we tried (`POZ-2130514`). Not fixed on purpose: making it one would grant a real user access. The contract plant tests used existing test suppliers' unused sites (linking our own plant does not change the supplier).
- **Plant data access:** valid plants come from `dataSecurities/<id>/child/securityContextValues` (codes and names of plants; not every manufacturing plant; one entry when code = name). Took three wording rounds.
- **Smart operations:** only reason codes tested; plant and work center parameter rows are one per existing plant (not loaded).

## What is left
Nothing in this batch.
