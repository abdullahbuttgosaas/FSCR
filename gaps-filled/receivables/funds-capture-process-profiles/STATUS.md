task_code: IBY_MANAGE_FUNDS_CAPTURE_PROCESS_PROFILES
task_name: Manage Funds Capture Process Profiles
module: Receivables
status: failed
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 8
minutes_to_test: 16
waiting_minutes: 14
fresh_claude_pass: n/a (failed)
route: FSM CSV task import (system EFT profile unchanged + new user EFT profile) refused
depends_on: a payment system account (IBY_MANAGE_PAYMENT_SYSTEMS) and transmission configurations (IBY_MANAGE_TRANSMISSION_CONFIGURATIONS)
test_records: none created (GAPFILL_AB_AR11_FCP1, FCP2, FCP3 refused; exports after show no rows added)
notes: Try 1 BepAccountId required (Key1 + Suffix = payment system account); tries 2-3 IBY_FCPP_TRANS_INCOMPLETE (transmission configuration for all required transaction types), also with outbound + inbound configurations. Next: export one screen-made user EFT profile to see which configuration goes in which column. ProcessIds 100004744564280, 100004743595201 (log recovered), 100004744565194.
