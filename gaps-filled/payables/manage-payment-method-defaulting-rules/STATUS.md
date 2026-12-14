task_code: IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES
task_name: Manage Payment Method Defaulting Rules
module: Payables
status: tested
filled_by: AK
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 6
waiting_minutes: 4
fresh_claude_pass: yes (fresh F passed first try; wording clarified, retest R passed, no wrong sentence)
route: FSM setup CSV import, ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.csv + IBY_FD_PAYMENT_METHOD_DEFAULTING_RULE.csv (5 condition rows per rule); no REST resource (404)
depends_on: IBY_MANAGE_PAYMENT_METHODS (a payment method); a business unit id read live by REST finBusinessUnitsLOV
test_records: FSCRT_AK_GF_PMR1; FSCRT_AK_GF_PMR1F; FSCRT_AK_GF_PMR1R
notes: new rules at the lowest priority (max + 1) only; an earlier rule with all conditions "any" exists, so the test rules are never reached at run time; existing rules unchanged (export compare)
