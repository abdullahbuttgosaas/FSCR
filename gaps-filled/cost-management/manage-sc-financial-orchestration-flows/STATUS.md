task_code: ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS
task_name: Manage Supply Chain Financial Orchestration Flows
module: Cost Management
status: failed
filled_by: AB
date: 2026-12-03
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: no (not run: no working load to test)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES, ORA_FOS_DEFINE_TRANSFER_PRICING_RULES (own ones exist), a Receivables intercompany invoice type, profit center business unit relationships
test_records: none created (3 tries: 100004744525947, 100004743561188, 100004744527570 all refused)
notes: Cost Management batch 06 (sitting 3). FAILED after 3 tries (SHIPMENT flow GAPFILL_AB_CM6_FL1, DRAFT, auto-activate N). Try 1: FOS_FOSTP_PTR_SHPBU_EQ_SELBU (shipping and selling business unit equal). Try 2 (two different business units): FOS-3465111 at least one financial route needed. Try 3 (+ financial route with own rule set GAPFILL_AB_CM3_TA1 and own pricing rule GAPFILL_AB_CM3_TP1): FOS_FOSTP_FTR_BSR_INVALID_11 Receivables invoice type needed. Compares: before try 2 only the drop ship test flow was added; after try 3 only the drop ship fresh test flow; existing changed 0. Cause: the financial route needs intercompany invoice setup (Receivables invoice type, and likely the profit center business unit party relationships, which are open). The same package with type DROP_SHIP loads (tested in ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW). Minutes are batch shares.
