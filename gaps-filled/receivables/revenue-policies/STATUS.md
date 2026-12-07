task_code: AR_MANAGE_REVENUE_POLICIES
task_name: Manage Revenue Policies
module: Receivables
status: written
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: n/a (unsafe to test)
route: FSM CSV task import (AR_SYSTEM_OPTIONS.csv)
depends_on: the owner's written approval
test_records: none (not loaded)
notes: Unsafe: revenue policies are columns of AR_SYSTEM_OPTIONS, one row per business unit (19); a test would overwrite a live business unit's options; a new row needs a new business unit.
