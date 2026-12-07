task_code: ORA_ZCA_MANAGE_PUID_SEQ
task_name: Manage Public Unique Identifier Sequence Generation
module: Receivables
status: written
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 9
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: n/a (written, unsafe to test)
route: FSM CSV task import (ORA_PUBLIC_UNIQUE_IDENTIFIER_SEQUENCE.csv: ObjectCode, Prefix, Radix); radix codes from lookup ZCA_PUID_ENCODING (REST)
depends_on: written approval of the environment owner; object code read on the setup page
test_records: none (not loaded)
notes: Unsafe to test: a row sets the prefix and radix of the public ID of EVERY new record of a shared object (accounts, contacts and so on) for all users; the export shows 0 rows, so the old value cannot be read, and the CSV cannot delete a row, so the change cannot be put back (no test-and-restore). No PREFIX object can be made: the object list is fixed. Safe: an owned environment with written approval, or an object the owner confirms nobody creates records of; or, when the export lists the object, test-and-restore with the listed old value.
