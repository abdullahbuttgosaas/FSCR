task_code: ORA_MNT_MANAGE_MAINTENANCE_LOOKUPS
task_name: Manage Maintenance Lookups
module: Maintenance
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (F, R and R2 passed; R2 reported no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP type row unchanged + new code); read-back export compare + REST standardLookups/lookupCodes
depends_on: none (seeded user-level type ORA_MNT_WO_SUB_TYPE, read live)
test_records: GAPFILL_AB_M1_LK1 on ORA_MNT_WO_SUB_TYPE, all disabled (own test, 100004744493428); GAPFILL_AB_M1_LK2F (100004744495077, fresh F v1.0.0); GAPFILL_AB_M1_LK3R (100004744493771, R v1.0.1); GAPFILL_AB_M1_LK4R (100004743538048, R2 v1.0.2)
notes: Maintenance Batch 01 (sitting 1). Minutes are batch shares (5 tasks in parallel). Versions: 1.0.0 fresh F PASS; 1.0.1 (wording: clean --grep result, helpers run from any folder), before-export case (b), build script name in Rules R PASS; 1.0.2 (sign-in sentence: rest_read.py adds the cache flags itself; capital letter) R2 PASS. Tester suggestions not applied are in CHANGELOG.md. Own test PASS first try; every compare RESULT: PASS (existing changed 0); REST count 1 each.
