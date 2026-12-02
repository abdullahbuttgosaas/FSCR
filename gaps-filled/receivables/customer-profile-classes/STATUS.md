task_code: AR_MANAGE_RECEIVABLES_CUSTOMER_PROFILE_CLASSES
task_name: Manage Receivables Customer Profile Classes
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 7
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_PCF, first run)
route: FSM CSV task import (AR_CUSTOMER_PROFILE_CLASS)
depends_on: IEX_MANAGE_COLLECTORS (existing collector), AR_MANAGE_RECEIVABLES_PAYMENT_TERMS (existing payment term)
test_records: FSCRT_AM_GF_PC1, FSCRT_AM_GF_PCF
notes: Uses the seeded Default Collector and the earlier test payment term FSCRT_AM_NET30 by name only. No REST resource.
