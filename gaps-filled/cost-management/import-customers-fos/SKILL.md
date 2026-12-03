---
task_code: ORA_FOS_IMPORT_CUSTOMER
---
# Import Customers (ORA_FOS_IMPORT_CUSTOMER): screen only

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0. 
**Status: screen-only.** No FSM CSV and no REST resource (VERIFIED 2026-12-03, see Proof).

## What it is and when to use
In the Financial Orchestration setup this task runs the customer import (the Import Customers scheduled process / file-based data import) so that business units can use the new customers as intercompany customers. It is a process run, not a setup record.

## How to do it (screen)
Navigator > Setup and Maintenance > search the task **Import Customers** > Go to Task. Upload the customer import file (template from the Oracle file-based data import guide for Receivables customers), run **Import Customers** (or Import Trading Community Data) and check its report. (GUESS: screen path not walked in this test.)

## Proof that there is no automatic route (2026-12-03)
1. FSM CSV: FSCR's task export refuses it: `CSVExportImportSupportedFlag` is `N` for `ORA_FOS_IMPORT_CUSTOMER` (no ZIP written).
2. REST: GET on `importCustomers`, `customerImports`, `financialOrchestrationCustomers`, `fosCustomers` returns HTTP 404 (not a resource).

## Rules
- Never print user names, tokens or server addresses.
- Use the single-object skills of this module when a record must be made by a script.
