task_code: ORA_FV_MANAGE_AGENCY_LOCATION_CODES
task_name: Manage Agency Location Codes
module: General Ledger
status: written
filled_by: SS
date: 01/12/2026
minutes_to_write: 4
minutes_to_test: 2
waiting_minutes: 3
fresh_claude_pass: no
route: FSM CSV import (not loaded)
depends_on: lookups ORA_FV_AGENCY_TYPE and ORA_FV_DISBURSING_TYPE (seeded)
test_records: none (try FSCRT_SS_GF_AL1 refused, ProcessId 4503346, nothing created)
notes: Unsafe to test under the naming rule: AgencyLocationCode allows at most 8 characters (FND_CMN_VALUE_EXCEED_MAX_ATTB), the required test prefix alone is 12; the object has no disable flag, so any loaded code stays in the shared list. Would be safe with an approved 8-character test code.
