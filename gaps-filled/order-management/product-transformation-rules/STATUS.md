task_code: DOO_MANAGE_TRANSFORMATION_RULES
task_name: Manage Product Transformation Rules
module: Order Management
status: written
filled_by: AK
date: 2026-12-03
minutes_to_write: 12
minutes_to_test: 0
waiting_minutes: 4
fresh_claude_pass: not run (unsafe to test, not loaded)
route: FSM CSV (export only; import proven to rewrite the dictionary)
depends_on: none
test_records: none created (unchanged round trip of the seeded ProdTransform dictionary only, import 100004743566145)
notes: Unsafe to test (re-judged in sitting 3): (a) the import overwrites the one seeded, shared rule dictionary ProdTransform used by every order that enters Order Management (the transformation step); rules are XML inside that record, so no new PREFIX record exists and a dictionary under another name is not this task's record. (b) It cannot be put back: Round-trip proof (2026-12-03, Manage Product Transformation Rules): the exported ProdTransform dictionary was imported unchanged (import 100004743566145, 1 row, 0 failed); the after-export 100004744540088 was not identical: Oracle rewrote two internal counters (data model UpdateNumber 199->95, linked base dictionary UpdateNumber 950->969), rules 0->0, all else equal. So no import can put the old value back and test-and-restore cannot be proven. The round trip itself was this task's only load; nothing else was changed. Safe with: an environment of your own, or the rules' owner accepting changed internal counters plus a window with no other orders. Export 100004744538693.
