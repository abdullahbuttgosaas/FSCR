task_code: ORA_EXM_MANAGE_TRAVEL_POLICY_LOOKUP_TYPES
task_name: Manage Travel Policy Lookup Types
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 3
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (Financials generic lookup package, module scope EXM) + REST standardLookups/<TYPE>/child/lookupCodes read-back
depends_on: none (seeded lookup types EXM_FUEL_TYPE, EXM_VEHICLE_TYPE)
test_records: GAPFILL_AB_E2_FT1 (100004744454508, own test, EXM_FUEL_TYPE); GAPFILL_AB_E2_VT2F (100004743492310, fresh F (v1.0.0), EXM_VEHICLE_TYPE)
notes: Expenses batch 02 (sitting 1). Own test PASS: 1 row processed, 0 failed; REST EXM_FUEL_TYPE codes 2 -> 3, type unchanged; export compare PASS (22 -> 23 code rows over the module scope). The task's export scope is the whole Expenses module (APPLICATION / EXM): all Expenses lookup codes added on the environment are exported, so imports of the other Expenses lookup tasks must not overlap (own test run after batch 01 round R). Skill made from the batch-01 lookup template v1.0.1 (the 5 batch-01 skills were proven byte-identical after the change). Round F (v1.0.0): PASS, no wrong sentence. Suggestions NOT applied: list the 3 scope lines and the 5 files exactly as printed.
