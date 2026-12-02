task_code: DOO_MANAGE_TRANSFORMATION_RULES
task_name: Manage Product Transformation Rules
module: Order Management
status: written
filled_by: AK
date: 2026-12-01
minutes_to_write: 7
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: not run (unsafe to test, not loaded)
route: FSM CSV (export only)
depends_on: none
test_records: none (nothing loaded)
notes: Unsafe to test: the import overwrites the one shared rule dictionary row (ProdTransform, held in 4 CSVs of the package, used by the transformation, pretransformation, process assignment and approval rules of every order). Rules are XML inside one cell, so no new PREFIX record exists. Test-and-restore not proven: unknown whether the import keeps version and id, and other people's orders would run through the changed dictionary meanwhile. Safe with: an environment of your own, or the dictionary owner's agreement plus a proven unchanged round trip first. Export 100004744484648.
