task_code: ORA_FV_MANAGE_BUSINESS_EVENT_TYPE_CODES
task_name: Manage Business Event Type Codes
module: General Ledger
status: written
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 2
waiting_minutes: 2
fresh_claude_pass: no
route: FSM CSV import (not loaded); REST fedBusinessEventTypeCodes exists
depends_on: none known (federal setup untested)
test_records: none (try FSCRT_SS_GF_BE1 refused, ProcessId 4503362, JBO-27040; nothing created)
notes: Unsafe to test under the naming rule: BusinessEventTypeCode allows at most 8 characters (REST describe precision 8; JBO-27040), the test prefix alone is 12. A loaded code stays in the shared federal list. Would be testable with an approved 8-character test code; federal setup may be a second blocker.
