task_code: AR_MANAGE_TRANSMISSION_FORMATS_FOR_LOCKBOX
task_name: Manage Transmission Formats for Lockbox
module: Receivables
status: tested
filled_by: AM (Claude)
date: 2026-11-30
minutes_to_write: 8
minutes_to_test: 3
waiting_minutes: 4
fresh_claude_pass: yes (FSCRT_AM_GF_TFF, first run)
route: FSM CSV task import (AR_TRANSMISSION_FORMAT, _RECORD_FORMAT, _FIELD_FORMAT)
depends_on: none
test_records: FSCRT_AM_GF_TF1, FSCRT_AM_GF_TFF
notes: Copy of the seeded DEFAULT format via scripts/copy_record_rows.py. No REST resource.
