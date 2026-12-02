task_code: ORA_MNT_MANAGE_FAILURE_SETS
task_name: Manage Failure Sets
module: Maintenance
status: tested
filled_by: AB
date: 2026-12-02
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (F, R and R2 passed; R2 reported no wrong sentence)
route: FSM CSV (ORA_MNT_FAILURE_SET + translation); read-back export compare + REST assetFailureSets
depends_on: none (new non-default failure set, no chains, no asset links)
test_records: GAPFILL_AB_M1_FS1 (own test, 100004744494209); GAPFILL_AB_M1_FS2F (100004744493598, fresh F v1.0.0); GAPFILL_AB_M1_FS3R (100004744494309, R v1.0.1); GAPFILL_AB_M1_FS4R (100004744495309, R2 v1.0.2)
notes: Maintenance Batch 01 (sitting 1). Minutes are batch shares (5 tasks in parallel). Versions: 1.0.0 fresh F PASS; 1.0.1 (wording: clean --grep result, helpers run from any folder) R PASS; 1.0.2 (sign-in sentence: rest_read.py adds the cache flags itself; capital letter) R2 PASS. Tester suggestions not applied are in CHANGELOG.md. Own test PASS first try; every compare RESULT: PASS (existing changed 0); REST count 1 each.
