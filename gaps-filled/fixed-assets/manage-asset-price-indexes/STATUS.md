task_code: ORA_FA_MANAGE_ASSET_PRICE_INDEXES
task_name: Manage Asset Price Indexes
module: Fixed Assets
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: yes (PI1F pass, no wrong sentence)
route: FSM CSV (ORA_FA_PRICE_INDEX + ORA_FA_PRICE_INDEX_VALUE); own fiscal year and calendar made first through FSCR tasks
depends_on: an asset calendar (own GAPFILL_AB_CA1 on fiscal year GAPFILL_AB_F2_FY1)
test_records: GAPFILL_AB_F2_PI1, GAPFILL_AB_F2_PI1F; prerequisites GAPFILL_AB_F2_FY1 (fiscal year), GAPFILL_AB_CA1 (calendar)
notes: calendar name max 15 characters; price index needs a calendar name; test records stay
