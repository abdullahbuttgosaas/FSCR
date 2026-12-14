task_code: IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS
task_name: Manage Disbursement System Options
module: Payables
status: tested
filled_by: AK
date: 2026-12-07
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: yes (fresh F test-and-restore passed first try, no wrong sentence)
route: FSM setup CSV import, IBY_INTERNAL_PAYER.csv (update of the existing enterprise options row; test-and-restore); no REST resource
depends_on: -
test_records: none created (test-and-restore of SavePaymentFileInDb on the enterprise row: N -> Y -> N, twice; final export equals the first)
notes: one global options row with no name, so the test is a test-and-restore (round trip added 0/changed 0; change read back; old value restored at once; final compare added 0, removed/changed 0)
