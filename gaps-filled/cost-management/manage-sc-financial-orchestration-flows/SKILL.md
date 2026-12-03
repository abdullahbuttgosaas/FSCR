---
task_code: ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS
---
# Manage Supply Chain Financial Orchestration Flows (ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS): add a shipment or procurement flow by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0. 
**Status: FAILED in test for a SHIPMENT flow (3 tries, 2026-12-03); not a working recipe yet.** A DROP_SHIP flow of the same package loads (skill `manage-drop-ship-financial-flows`, tested). Refusals below are VERIFIED.

## What it is and when to use
A financial orchestration flow says which business units trade with each other when goods move between them (shipment flows: selling BU ships from another BU's organization; procurement flows: a buying BU buys for another BU). The header has number, type, priority, status and qualifiers; the primary route (PTR) names the business units; financial routes (FTR) give the intercompany documents, pricing and documentation rules. A test flow must stay `DRAFT` with `AutoActiveFlag` `N`.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your flow number with your prefix |
| `<SELL_BU>`, `<SHIP_BU>` | two DIFFERENT business units (selling and shipping) |
| `<TA_RULES>`, `<PRICING>` | your own documentation and accounting rule set and transfer pricing rule (skills `manage-sc-documentation-accounting-rules`, `manage-sc-transfer-pricing-rules`) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`; in Git Bash give paths as `E:/...`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again. Logs and export file names hold the environment and user names: quote only codes, counts and ProcessIds.

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 20
```
Same package as the drop ship task: `ORA_FOS_TRADE_AGREEMENT_DEFINITION.csv`, `..._TRANSLATION.csv`, `ORA_FOS_TRADE_AGREEMENT_PTR.csv`, `ORA_FOS_TRADE_AGREEMENT_FTR.csv` (VERIFIED).

## Step 2: Rows (what is known)
Header and translation as in the drop ship skill with `AgreementType` `SHIPMENT` (no `DsFwdOwnsChangeEventId`). Route: `BuyingBuName` (shipping BU) must differ from `SellingBuName` (VERIFIED refusal `FOS_FOSTP_PTR_SHPBU_EQ_SELBU`). At least one financial route row is required (VERIFIED refusal `FOS-3465111` "At least one financial route must be created to establish a primary route"). The financial route needs `ReceivablesInvoiceType` (VERIFIED refusal `FOS_FOSTP_FTR_BSR_INVALID_11` "You must specify the Receivables Invoice Type attribute to create intercompany invoices"); the other FTR columns that will be needed next (payment terms, business unit short codes, intercompany customer and supplier of the business units: task "Manage Profit Center Business Unit Party Relationship") are NOT known yet.

## Step 3: Import and read back
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip"
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
Then export again into `<RUN>/export_after` and run `python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>`. Trust only the compare: an import can say `IMPORT RESULT: OK` and still add nothing (VERIFIED in this module).

## What happened in the test (2026-12-03)
| Try | ProcessId | Change | Result |
|---|---|---|---|
| 1 | 100004744525947 | header + translation + route, same BU both sides | refused `FOS_FOSTP_PTR_SHPBU_EQ_SELBU` |
| 2 | 100004743561188 | two different business units | refused `FOS-3465111` (needs a financial route) |
| 3 | 100004744527570 | + financial route with own rule set and own pricing rule | refused `FOS_FOSTP_FTR_BSR_INVALID_11` (needs a Receivables invoice type) |
Nothing was created (compare after try 1 and before try 2: only the drop ship test flow added). REST names tried: `financialOrchestrationFlows`, `supplyChainFinancialFlows` (HTTP 404).

## Rules and limits
- New records only, with your prefix. Never edit, re-send or delete an existing record; never import the full export.
- A dropped connection after an import started: do NOT import again; export and compare first.
- At most 3 tries per task, each after reading the refusal; write down what you changed.
- Keep the test flow DRAFT and never activate it; never change a real flow.
