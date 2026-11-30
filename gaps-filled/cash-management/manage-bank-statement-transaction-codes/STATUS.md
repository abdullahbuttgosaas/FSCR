task_code: CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES
task_name: Manage Bank Statement Transaction Codes
module: Cash Management
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 3
minutes_to_test: 3
waiting_minutes: 3
fresh_claude_pass: yes (fresh F PASS on v1.0.0 with wording notes; fixed; re-test R PASS on v1.0.1, no wrong sentence)
route: FSM CSV (CE_BANK_TRANSACTION_CODE)
depends_on: none (new stand-alone code)
test_records: GAPFILL_AB_C1_TC1 MSC (100004743505101, own test); GAPFILL_AB_C1_TC2F MSC (100004743499792, fresh F (v1.0.0)); GAPFILL_AB_C1_TC3R MSC (100004743500928, re-test R (v1.0.1))
notes: Cash Management batch 01 (sitting 1). Own test PASS first try (14 -> 15, compare PASS). No REST resource (3 names 404). F PASS; tester found the key described two ways and a wrong '17 characters' example; fixed in v1.0.1; R PASS, no wrong sentence. TC1 is used by own parse rule set GAPFILL_AB_C2_PR1 (batch 02); TC2F by GAPFILL_AB_C2_PR2F. Suggestions NOT applied: Step 1 free check on code only; print column count.
