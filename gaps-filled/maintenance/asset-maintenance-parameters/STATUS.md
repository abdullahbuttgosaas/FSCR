task_code: ORA_ASSET_MAINTENANCE_PARAMETERS
task_name: Asset Maintenance Parameters
module: Maintenance
status: written
filled_by: AB
date: 2026-12-02
minutes_to_write: 5
minutes_to_test: 0
waiting_minutes: 2
fresh_claude_pass: n/a (written, unsafe to test)
route: REST assetSystemOptions (FSCR names it for the sister task ORA_MANAGE_ASSET_MAINTENANCE_PARAMS); no FSM CSV (flag N, export refused)
depends_on: the environment owner's decision on maintenance system options
test_records: none (not loaded)
notes: Maintenance batch 03 (sitting 1). written (unsafe to test). Which setting would change: the ONE asset system options row of the environment (no organization key; describe VERIFIED): default master organization for asset maintenance, organization relationships flag, resource enforcement, online forecast and work order options. REST GET count 0 on 2026-12-02 (no row yet, or not visible). Why it cannot be put back: a create sets it for everybody and the resource has no delete (get, create, upsert, update only), so the earlier state cannot be restored; test-and-restore is impossible. Safe way: none (one row per environment, no PREFIX record possible). What would make it safe: an environment where Maintenance is ours, or the owner's written OK with the values. Read step VERIFIED; set step GUESS.
