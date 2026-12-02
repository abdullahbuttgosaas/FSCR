task_code: ORA_MNT_MANAGE_MAINTENANCE_DESCRIPTIVE_FLEXFIELDS
task_name: Manage Maintenance Descriptive Flexfields
module: Maintenance
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 8
minutes_to_test: 16
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0, R v1.0.1 and R2 v1.0.2 passed; R2 reported no wrong sentence)
route: FSM CSV (task import: flexfield parent row unchanged + new disabled context + segment) on asset-tracking flexfield CSE_FAILURE_EVENTS; read-back REST descriptiveFlexfields (expand=contexts.segments); export stays empty
depends_on: ORA_MNT_MANAGE_MAINTENANCE_VALUE_SETS (own character value set); flexfield read live by REST
test_records: GAPFILL_AB_M1_CTX1 / SEG1 on value set VS1 (own test; try 1 100004744495438 refused FND-2637, nothing created; try 2 100004744495455 OK); GAPFILL_AB_M1_CTX2F / SEG2F on VS5F (fresh F v1.0.0, 100004743537723; prerequisite VS5F 100004744496032); GAPFILL_AB_M1_CTX3R on VS6R (first R v1.0.1 run, stopped by AB before its report; context exists, disabled); GAPFILL_AB_M1_CTX4R / SEG4R on VS7R (R v1.0.1, 100004743538690; VS7R 100004743539331); GAPFILL_AB_M1_CTX5R / SEG5R on VS8R (R2 v1.0.2, 100004743538850; VS8R 100004743538802); all contexts disabled, deployment status DEPLOYED before and after
notes: Maintenance batch 02 (sitting 1). The MNT application shows no flexfield by REST and the task export is empty; the import accepts a disabled context on CSE_FAILURE_EVENTS (columns ATTRIBUTE_CHARn). F passed on the REST read-back but reported 3 gaps: no log after a dropped connection, no segment check, rule vs parent row. Fixed in v1.0.1 (log recovery by ProcessId VERIFIED on the F ProcessId: Completed successfully; segment read expand=contexts.segments VERIFIED; parent-row rule). The first R run of v1.0.1 was stopped on AB's instruction (CTX3R created, no report); a second R run of v1.0.1 (CTX4R) PASSED but found an undefined <NAME> placeholder, the export retry rule limited to HTTP 500, and the rule contradicting the parent row; fixed in v1.0.2; R2 (CTX5R) PASSED with no wrong sentence.
