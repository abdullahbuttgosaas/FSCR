task_code: ORA_PJF_CONFIGURE_PROJECT_NUMBERING
task_name: Configure Project Numbering
module: Project Financial Management
status: failed
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 5
waiting_minutes: 8
fresh_claude_pass: not run (the own test failed; a fresh test needs a working load)
route: FSM CSV (ORA_PJF_PROJECT_AUTO_NUMBERING_DETAIL.csv); no REST resource tried
depends_on: an own test business unit with a legal entity and the Project Accounting business function (screen step, GUESS)
test_records: none created (refused): 6 tries on own unit GAPFILL_AB_B15_BU1 (ProcessIds 100004744550103, 100004743577205, 100004744547508, 100004743579134, 100004743577216, 100004744550130); the parent row ORA_PJF_PROJECT_AUTO_NUMBERING.csv (TableName PA_PROJECTS) was copied unchanged each time
notes: Proven cause: With NumberType NUMERIC, N, Numeric or NUM Oracle says "The value of the attribute Type isn't valid" (the coded values are not the meanings). With MethodCode A and NumberType N the type error is gone and Oracle names two required attributes: SourceCode and DeterminantValueId (JBO-27014), i.e. it cannot resolve the unit name to a project business unit. Nothing was created. The unit has no project accounting business function (the three Configure Project Accounting tasks show Oracle refuses that function for our own units until a legal entity is assigned). Next step: first give the own test unit the Project Accounting function (see the Borrowed and Lent Options task), then retry with MethodCode A, NumberType N and DeterminantName = the unit; read the SourceCode value from a row the screen makes (export after one row is made on the Configure Project Numbering page).
