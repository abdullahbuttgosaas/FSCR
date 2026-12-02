# Manufacturing: module result

## Sitting 1 (AB, 2026-12-03, PC)

Prefix `GAPFILL_AB_MF1_` (fresh-test plant codes `GAPFILL_AB_MF_`). All 5 gaps of the module (gap_index.csv) judged and filled in 1 batch (BATCH_01_RESULT.md). The module owner had not started; they can continue later with the standard people prompt, but nothing is open.

| Status | Count | Tasks |
|---|---|---|
| tested | 5 | production value sets, smart operations configurations (reason codes), intercompany and contract manufacturing suppliers, manufacturing plant data access for users, associate supplier with contract manufacturing plant |
| written (unsafe to test) | 0 | |
| failed | 0 | |
| screen-only | 0 | |
| left (open) | 0 | |

### Minutes per task (working = write + own test + fresh tests; waiting = Oracle waits; batch shares)

| Task | Write | Test | Wait |
|---|---|---|---|
| ORA_WIS_MANAGE_PRODUCTION_VALUE_SETS | 3 | 4 | 3 |
| ORA_WIE_SMART_OPERATIONS_CONFIGURATIONS | 4 | 4 | 3 |
| ORA_RCS_MANAGE_SUPPLIER | 4 | 4 | 1 |
| ORA_RCS_MANAGE_MFG_PLANT_DATA_ACCESS_FOR_USERS | 5 | 10 | 1 |
| ORA_RCS_ASSOCIATE_SUPPLIER_W_MFG_ORG | 6 | 14 | 6 |
| Total | 22 | 36 | 14 |

Sign-in (once, 4 minutes) is not counted.

### Failed tasks
None. (The contract plant fresh test F failed with a proven cause, a project-tracked template plant; fixed in v1.0.1 and re-tested PASS.)

### What is left for the next sitting (or the module owner)
Nothing is open. Optional:
1. Supplier sites: if the environment owner makes the test account a procurement agent (manage suppliers) on an own test business unit, re-test `manage-ic-cm-suppliers` Step 5 (site) and use an own supplier site in the contract plant skill.
2. Smart operations plant and work center parameters are not covered (one row per existing plant); only on an own plant, if ever needed.

### Lessons learned
- Own inventory organizations can be made by the `INV_MANAGE_INVENTORY_ORGANIZATIONS` CSV (copy a self-master plant row without project tracking: `scripts/plant_row.py`), where REST create was refused.
- A task CSV whose export lists only "flagged" rows may insert instead of update for unflagged records (`FND_CMN_RCRD_VAL`): look for a REST child that sets the flag first.
- REST PATCH answering 200 is not proof: the parent-level contract flag PATCH changed nothing; always read back.
- Data access contexts: read valid values from the `securityContextValues` child of any grant of that context; not every organization of the type is in it.
- Supplier sites need a spend-authorized supplier and a procurement agent with manage-suppliers rights in the business unit.
- Value set skills copy across modules unchanged except the module id (read live from a module lookup type).

### Test records created (all new; nothing existing changed)
Value sets VS1, VS2F; reason codes RC1, RC2F; suppliers SUP1 (prospective), SUP2, SUP3F, SUP4R (spend-authorized, numbers 12341 to 12344) with addresses A1 to A4R; test users U1, U2F, U3R, U4R, U5R (no sign-in, @example.com) each with Production Supervisor and one Manufacturing plant grant; inventory organizations GAPFILL_AB_MF1_O1 (plain plant), GAPFILL_AB_MF1_O2 (contract plant), GAPFILL_AB_MF_O3F (plain, project-tracked), GAPFILL_AB_MF_O4R (contract plant). Suppliers, users and organizations cannot be deleted. ProcessIds are on each card and in BATCH_01_RESULT.md.

### Cumulative (all sittings)

| Sitting | Tested | Written (unsafe) | Failed | Screen-only | Open |
|---|---|---|---|---|---|
| 1 (2026-12-03) | 5 | 0 | 0 | 0 | 0 |
| Total | 5 | 0 | 0 | 0 | 0 |
