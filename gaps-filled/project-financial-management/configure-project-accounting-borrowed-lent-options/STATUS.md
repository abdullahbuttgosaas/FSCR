task_code: PJF_UPDATE_PROJECT_BU_CROSS_CHARGE_IMPLEMENTATION_OPT
task_name: Configure Project Accounting Business Function: Borrowed and Lent Options
module: Project Financial Management
status: failed
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 5
waiting_minutes: 8
fresh_claude_pass: not run (the own test failed; a fresh test needs a working load)
route: FSM CSV (PJF_INSTALLATION.csv); no REST resource tried
depends_on: an own test business unit with a legal entity and the Project Accounting business function (screen step, GUESS)
test_records: none created (refused): 2 tries (BU1 ProcessId 100004744550150, BU3 100004744550165), both refused with the same text
notes: Proven cause: Oracle refuses the new business unit row with: "You must assign a valid legal entity to the business unit before you can configure this project accounting business function." It did so for our own test units GAPFILL_AB_B15_BU1 (no legal entity) and GAPFILL_AB_B15_BU3 (legal entity associated by the Associated Business Entities task). Nothing was created. Next step (GUESS, not tested): on the Manage Business Units page give the own test unit a default legal entity and the Project Accounting business function (Assign Business Functions), then send the same row again. If that works, the tested route is: new PJF_INSTALLATION row copied from a seeded row with Name = the own unit; the three PJF_INSTALLATION tasks share this package.
