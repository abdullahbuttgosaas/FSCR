task_code: CE_MANAGE_CASH_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS
task_name: Manage Cash Management Descriptive Flexfields
module: Cash Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 3
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (descriptive flexfield file set); parent row from REST descriptiveFlexfields
depends_on: none (new disabled context on CE_EXTERNAL_TRANSACTIONS)
test_records: context GAPFILL_AB_C2_CX1 / segment GAPFILL_AB_C2_SG1 on ATTRIBUTE15, disabled (100004743505716, own test); GAPFILL_AB_C2_CX2F / GAPFILL_AB_C2_SG2F on ATTRIBUTE14, disabled (100004744459433, fresh F (v1.0.0))
notes: Cash Management batch 02 (sitting 1). Export was empty before the test (Case A), so the parent row came from REST (--parent-json). Contexts are disabled; nothing was deployed (DeploymentStatus DEPLOYED before and after). F ran Case B (own CX1 present) and PASS; I checked both contexts EnabledFlag N in the export. Suggestions NOT applied: say what Case B compare looks like; column reuse rule untested; label 'shown on no page' GUESS.
