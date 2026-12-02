task_code: ORA_MNT_MANAGE_MAINTENANCE_WORK_CENTERS
task_name: Manage Maintenance Work Centers
module: Maintenance
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 6
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 and R v1.0.1 passed; R reported no wrong sentence)
route: FSM CSV (ORA_WIS_WORK_CENTER + translation); read-back export compare + REST workCenters
depends_on: ORA_MNT_MANAGE_MAINTENANCE_WORK_AREAS (own test work area); a maintenance-enabled organization (read live)
test_records: GAPFILL_AB_M1_WC1 under GAPFILL_AB_M1_WA1 (own test, 100004744493832); GAPFILL_AB_M1_WC2F under WAX2F (fresh F v1.0.0, 100004743537520; prerequisite work area 100004744494414); GAPFILL_AB_M1_WC3R under WAP3R (R v1.0.1, 100004743537738; prerequisite work area 100004744496055)
notes: Maintenance batch 02 (sitting 1). Minutes are batch shares. Versions: 1.0.0 fresh F PASS; 1.0.1 (wording: own work area must be one you created and noted; compare prints every prefix value of the one new row) R PASS with no wrong sentence. Own test PASS first try; every compare RESULT: PASS (existing changed 0). REST ResourceCount 0 for each.
