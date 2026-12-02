task_code: FA_MANAGE_DISTRIBUTION_SET
task_name: Manage Asset Distribution Sets
module: Fixed Assets
status: written
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 0
waiting_minutes: 3
fresh_claude_pass: not run (written, unsafe to test)
route: FSM CSV (task export + import), export compare read-back (not run live)
depends_on: an existing asset book (needs FA System Controls, ledger, calendars)
test_records: none created (proof try GAPFILL_AB_F4_DS1 refused)
notes: unsafe to test: uses up a permanent slot. needs an asset book; none exists, and a book needs System Controls (uses up a permanent slot); proof try ProcessId 100004743540970 refused: FA_SHARED_BOOK_NOT_EXIST (The book doesn't exist); nothing created
