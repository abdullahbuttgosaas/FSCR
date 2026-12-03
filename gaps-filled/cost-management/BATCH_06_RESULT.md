# Cost Management, batch 06 result (AB, sitting 3)

Prefix `GAPFILL_AB_CM6_`. Five supply chain financial orchestration and setup tasks: two flows, the global system options, and two tasks with no CSV export.

## Time log (2026-12-03, PC)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Exports (made with batch 05, 06:58 to 07:00); export refusals of 2 tasks | 06:59 | 07:00 | 1 working |
| Drop ship flow and shipment flow (3 tries), compares | 07:16 | 07:22 | 5 working + 5 waiting |
| REST probes (screen-only proof, system options read) | 07:21 | 07:23 | 2 working + 1 waiting |
| Skills (5) | 07:23 | 07:26 | 5 working |
| Fresh test F, fix v1.0.1, R re-test (drop ship) | 07:24 | 07:31 | 2 working + 4 waiting |
| Cards, evidence, screen-only.csv, report | 07:27 | 07:39 | 6 working |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW | tested | FSM CSV | 9 | 3 | DS1 DRAFT (100004744527559); F DS2F (100004744526822) PASS; R DS3R v1.0.1 (100004743560774) PASS |
| ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS | failed (3 tries) | FSM CSV | 9 | 5 | none created: 100004744525947, 100004743561188, 100004744527570 refused |
| ORA_FOS_MANAGE_SYSTEM_OPTIONS | written (unsafe) | FSM CSV + REST read | 3 | 1 | none (no load) |
| ORA_FOS_IMPORT_CUSTOMER | screen-only | none | 3 | 1 | none |
| ORA_CST_QUICK_SETUP | screen-only | none | 3 | 1 | none |
| Total | 1 tested, 1 failed, 1 written, 2 screen-only | | 27 | 11 | |

Minutes are batch shares; sign-in is not counted.

## Problems and findings
- **Drop ship flows load as DRAFT** with `AutoActiveFlag` N, same business unit on both sides and no financial route; never used by a transaction.
- **Shipment flows failed after 3 tries:** `FOS_FOSTP_PTR_SHPBU_EQ_SELBU` (shipping and selling business unit must differ), `FOS-3465111` (needs a financial route), `FOS_FOSTP_FTR_BSR_INVALID_11` (the route needs a Receivables invoice type). Cause: intercompany invoicing setup (invoice type, and likely the open profit center business unit relationships). Nothing created (compares).
- **System options: written (unsafe).** One global row (export and REST `financialOrchestrationSystemOptions` show 1 row); any load edits the shared row. Safe only on an own environment or as an approved test-and-restore.
- **Screen-only with proof:** Import Customers and Quick Setup: FSCR export refused (`CSVExportImportSupportedFlag` N, no ZIP), REST names tried all HTTP 404 (names on each card and in `screen-only.csv`).

## What is left
Shipment and procurement flows (failed, cause on the card).
