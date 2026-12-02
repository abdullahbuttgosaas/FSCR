task_code: ORA_MNT_MAINT_RES_INSTANCES
task_name: Manage Maintenance Resource Instances
module: Maintenance
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 6
waiting_minutes: 3
fresh_claude_pass: yes (F v1.0.0 and R v1.0.1 passed; R reported no wrong sentence)
route: FSM CSV (ORA_EQUIPMENT_RESOURCE_INSTANCE); read-back export compare + REST productionResources.ResourceInstancesCount (no instance resource: HTTP 404)
depends_on: ORA_MNT_MANAGE_MAINTENANCE_RESOURCES (own EQUIPMENT resource); a maintenance-enabled organization (read live)
test_records: GAPFILL_AB_M1_EQ1 of GAPFILL_AB_M1_RS1 (own test, 100004744494352); GAPFILL_AB_M1_EQ2F of RS4F (fresh F v1.0.0, 100004744494452; prerequisite resource 100004744492824); GAPFILL_AB_M1_EQ3R of RSP3R (R v1.0.1, 100004743538260; prerequisite resource 100004743538100)
notes: Maintenance batch 02 (sitting 1). Minutes are batch shares. Versions: 1.0.0 fresh F PASS; 1.0.1 (wording: own resource must be one you created and noted; compare prints every prefix value of the one new row) R PASS with no wrong sentence. Own test PASS first try; every compare RESULT: PASS (existing changed 0). ResourceInstancesCount 0 -> 1 each.
