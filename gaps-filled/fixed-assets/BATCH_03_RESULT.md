# Fixed Assets, batch 03 result (AB, sitting 1)

## Time log (2026-12-02)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Lookup reads, payment increase and property tries (waiting 6) | 18:12 | 18:20 | 2 working + 6 waiting |
| Business unit, ledger and key flexfield checks; 5 read-only exports (waiting 5) | 18:22 | 18:27 | 5 working + 5 waiting |
| 3 alias proof tries (in parallel) | 18:27 | 18:29 | 2 working + 3 waiting |
| 5 skills written (template) + cards | 18:33 | 18:42 | 9 |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| ORA_MANAGE_PAYMENT_INCREASE_CONFIGURATION | written (unsafe to test) | FSM CSV | 4 | 3 | none; proof try 100004744498447 refused |
| ORA_FLA_MANAGE_PROPERTY_CONFIGURATION | written (unsafe to test) | FSM CSV | 4 | 3 | none; proof try 100004743540875 refused |
| ORA_FA_MANAGE_ASSET_CATEGORY_ALIAS | written (unsafe to test) | FSM CSV | 4 | 3 | none; proof try 100004744500486 refused |
| ORA_FA_MANAGE_ASSET_KEY_ALIAS | written (unsafe to test) | FSM CSV | 4 | 3 | none; proof try 100004744497779 refused |
| ORA_FA_MANAGE_ASSET_LOCATION_ALIAS | written (unsafe to test) | FSM CSV | 4 | 3 | none; proof try 100004744499714 refused |

## Problems and findings
- **Lease tasks need Lease Accounting system options.** `ORA_FLA_SYSTEM_OPTION.csv` has 0 rows: no business unit has them. Our own test business units have no ledger, so they cannot take them. Turning Lease Accounting on for a real business unit is a shared setting that cannot be put back. So both are written (unsafe to test).
- **Aliases need a key flexfield structure instance.** The Manage Fixed Assets Key Flexfields export and the System Controls export are empty. Oracle answers `Unable to find the StructureInstanceCode`. System Controls is one enterprise row with no delete: making it uses up a permanent slot.
- Every proof try created nothing (0 objects succeeded).

## What is left
Nothing in this batch. Next step for all 5: test on an environment where the prerequisite already exists.
