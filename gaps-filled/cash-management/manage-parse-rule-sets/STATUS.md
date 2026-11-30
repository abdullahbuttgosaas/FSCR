task_code: CE_MANAGE_PARSE_RULE_SETS
task_name: Manage Parse Rule Sets
module: Cash Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 9
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ORA_CE_BANK_STMT_PARSE_RULE_SET + CE_BANK_STMT_PARSE_RULE)
depends_on: CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES (own test code, needed as TrxCode)
test_records: GAPFILL_AB_C2_PR1 with one rule, TrxCode GAPFILL_AB_C1_TC1 (set 100004744460259, rule 100004744459359, own test; tries 1-3 refused, nothing created); GAPFILL_AB_C2_PR2F with TrxCode GAPFILL_AB_C1_TC2F (100004743505807, fresh F (v1.0.0))
notes: Cash Management batch 02 (sitting 1). 5 imports, over the 3-try limit; tries 4 and 5 each followed a found cause. Tries 1-2 CE_PR_INVALID_RULE (syntax); try 3 SourceField not valid (ADDENDA); try 4 (ADDENDA_TXT) created the set but the rule was dropped silently (no TrxCode); try 5 added the rule with TrxCode, set changed 0. Rule syntax from the Oracle 26D doc 'Overview of Parse Rule Sets': GAPFILL (X~), ADDENDA_TXT -> CUSTOMER_REFERENCE. F PASS first try. Suggestions NOT applied: inline TCODE check; Step 4 wording 'updates' vs 'changed 0'; leftover-ZIP check.
