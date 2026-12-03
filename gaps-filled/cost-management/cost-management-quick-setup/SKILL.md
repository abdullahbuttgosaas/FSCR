---
task_code: ORA_CST_QUICK_SETUP
---
# Quick Setup (Cost Management) (ORA_CST_QUICK_SETUP): screen only

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0. 
**Status: screen-only.** No FSM CSV and no REST resource (VERIFIED 2026-12-03, see Proof).

## What it is and when to use
A guided setup page that creates the basic cost setup in one go (cost organization, books, valuation structures and units, cost profiles, default cost profiles) from a few answers. Each of those objects also has its own task with an FSM CSV in this module; use those skills to make or read the objects one by one.

## How to do it (screen)
Navigator > Setup and Maintenance > Cost Management > **Quick Setup** (task `ORA_CST_QUICK_SETUP`) > Go to Task, then follow the guided pages and Submit. (GUESS: screen path not walked in this test.) Read the result with the exports of the single tasks (for example `CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS`, `CST_MANAGE_VALUATION_UNITS`, `CST_MANAGE_DEFAULT_COST_PROFILES`).

## Proof that there is no automatic route (2026-12-03)
1. FSM CSV: FSCR's task export refuses it: `CSVExportImportSupportedFlag` is `N` for `ORA_CST_QUICK_SETUP` (no ZIP written).
2. REST: GET on `costQuickSetups`, `quickSetups`, `costingQuickSetup` returns HTTP 404 (not a resource).

## Rules
- Never print user names, tokens or server addresses.
- Use the single-object skills of this module when a record must be made by a script.
