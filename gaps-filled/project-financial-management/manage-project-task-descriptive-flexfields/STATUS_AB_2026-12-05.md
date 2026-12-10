task_code: ORA_PJT_MANAGE_TASK_DESCR_FLEX
task_name: Manage Project Task Descriptive Flexfields
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, no wording change)
route: FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment), built with dff_context_package.py; read-back by second export
depends_on: a character value set (Text 150, read live) and a column registered for PJF_TASK_STRUCTURE_DFF
test_records: GAPFILL_AB_PF20_TK (ProcessId 100004743573981); FSCRT_AB_GF_TKF (ProcessId 100004744543424, fresh F)
notes: Batch 20. Try 1 ATTRIBUTE5: ProcessId 100004743573981, 3 rows, PASS (the export showed ATTRIBUTE1 and ATTRIBUTE2 already used by other contexts). Fresh F passed first run. Suggestions not applied (no failure, no wrong sentence): state the expected row counts of the Case B before-export; say plainly that two contexts may use the same column; grep -c exits 1 when it prints 0 (expected); the builder prints a mixed-slash path (cosmetic); give a ready variable block per step.
