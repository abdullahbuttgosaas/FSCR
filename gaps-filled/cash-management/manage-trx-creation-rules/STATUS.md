task_code: CE_MANAGE_BANK_STATEMENT_TRANSACTION_CREATION_RULES
task_name: Manage Bank Statement Transaction Creation Rules
module: Cash Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 5
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (CE_CASHFLOW_MAPPING_RULE)
depends_on: own test legal entity (common-features/test-legal-entity, GAPFILL_AB_B14_LE*); CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES (own code)
test_records: GAPFILL_AB_C3_TR1 on LE1 with TC1, no accounting (100004744470145, own test); GAPFILL_AB_C3_TR2F on LE2F with TC2F (100004743512857, fresh F (v1.0.0))
notes: Cash Management batch 03 (sitting 2). Own test PASS first try (8 -> 9, compare PASS). Rule with AccountingFlag N needs no BU, ledger or GL segments; on own legal entity and own transaction code; on no bank account. No REST resource for the rule (assessment 2026-11-30). F PASS (9 -> 10), no wrong sentence; I read TR2F back in the tester's export. Suggestions NOT applied: name a separate folder for the transaction code check; say NAME TAKEN is the good result there; print the column count.
