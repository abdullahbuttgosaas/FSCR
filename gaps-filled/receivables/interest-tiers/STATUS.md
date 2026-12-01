task_code: AR_MANAGE_INTEREST_TIERS
task_name: Manage Interest Tiers
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_ITF, first run)
route: FSM CSV task import (IEX_AGING_BUCKET, _LINE, _LINE_TRANSLATION; AgingType INTTIER)
depends_on: none
test_records: FSCRT_AM_GF_IT1, FSCRT_AM_GF_ITF (module-test record FSCRT_AM_TIER also exists)
notes: Same package as Manage Aging Methods; tested after it. No REST resource.
