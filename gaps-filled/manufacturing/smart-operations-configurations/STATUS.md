task_code: ORA_WIE_SMART_OPERATIONS_CONFIGURATIONS
task_name: Smart Operations Configurations
module: Manufacturing
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 PASS, no wrong sentence)
route: FSM CSV (ORA_WIE_WORKSTATION_REASON_CODE + translation); read-back export compare + REST workstationReasonCodes
depends_on: none (status and loss category pair read live from workstationReasonCodes)
test_records: GAPFILL_AB_MF1_RC1 (own test, 100004743559465); GAPFILL_AB_MF1_RC2F (fresh F v1.0.0, 100004744524569)
notes: Manufacturing batch 01 (sitting 1). New workstation reason code only; the per-plant and per-work-center production execution parameter rows were not loaded (one row per existing plant, would change other people's plants). The export lists only added reason codes (seeded RUN, SETUP etc. only by REST). Minutes are batch shares.
