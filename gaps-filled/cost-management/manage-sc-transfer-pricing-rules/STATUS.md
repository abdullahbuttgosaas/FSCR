task_code: ORA_FOS_DEFINE_TRANSFER_PRICING_RULES
task_name: Manage Supply Chain Financial Orchestration Transfer Pricing Rules
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 2
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: none
test_records: GAPFILL_AB_CM3_TP1 (own test, 100004744526306); GAPFILL_AB_CM3_TP2F (fresh F v1.0.0, 100004744526402)
notes: Cost Management batch 03 (sitting 2). No retries. Compares PASS (own: rules 2 -> 3; fresh: 3 -> 4; existing changed 0). no REST resource (transferPricingRules HTTP 404). Minutes are batch shares.
