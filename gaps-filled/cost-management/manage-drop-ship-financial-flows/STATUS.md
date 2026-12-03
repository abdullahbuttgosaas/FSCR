task_code: ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW
task_name: Drop Ship Financial Flows
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 5
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS, one duplicate line; R v1.0.1 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare
depends_on: none (refers to existing business units and an organization)
test_records: GAPFILL_AB_CM6_DS1 (own test, 100004744527559); GAPFILL_AB_CM6_DS2F (fresh F v1.0.0, 100004744526822); GAPFILL_AB_CM6_DS3R (R v1.0.1, 100004743560774)
notes: Cost Management batch 06 (sitting 3). No retries. The flow stays DRAFT and never activates itself. Compares PASS (own: headers, translations, routes 2 -> 3; F: 3 -> 4; R: 4 -> 5; financial routes 0; existing changed 0). no REST resource (financialOrchestrationFlows, supplyChainFinancialFlows HTTP 404). Minutes are batch shares.
