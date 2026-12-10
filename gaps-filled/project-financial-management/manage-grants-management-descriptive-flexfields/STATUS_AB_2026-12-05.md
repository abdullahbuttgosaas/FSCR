task_code: ORA_GMS_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS
task_name: Manage Grants Management Descriptive Flexfields
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, no wording change)
route: FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment), built with dff_context_package.py and --parent-json (flexfield row read by REST); read-back by second export
depends_on: a character value set (Text 150, read live) and a column registered for GMS_AWARD_HEADERS_DFF
test_records: GAPFILL_AB_PF19_GM (ProcessId 100004744544181); FSCRT_AB_GF_GMF (ProcessId 100004744548419, fresh F)
notes: Batch 19. Try 1 ATTRIBUTE15: ProcessId 100004744544181, 3 rows, PASS. Fresh F passed first run. Suggestions not applied (no failure, no wrong sentence): state the expected row counts of the Case B before-export; say plainly that two contexts may use the same column; grep -c exits 1 when it prints 0 (expected); the builder prints a mixed-slash path (cosmetic); give a ready variable block per step.
