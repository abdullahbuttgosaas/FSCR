task_code: ORA_PJS_MANAGE_PROGRAM_OPTIONS
task_name: Manage Program Options
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 2
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (F PASS on v1.0.0; no wrong sentence, wording suggestions only)
route: FSM CSV, test-and-restore of PercentCompleteDerivMethod on the one options row (ORA_PJS_PROGRAM_IMPL_OPTIONS.csv; ORA_PJS_PROGRAM_CURRENCY.csv sent unchanged by the package)
depends_on: none (the one options row exists)
test_records: no new record. Own: change 100004744550063, restore 100004743577193. Fresh F: change 100004743578278, restore 100004744547595
notes: ORA_PJS_COST -> ORA_PJS_EFFORT -> ORA_PJS_COST; before/after compare changed 0 on both files. The import log lists two objects with a 0-row line: not a failure. Suggestions NOT applied: quote the two "rows were processed" lines exactly; mkdir for RUN; steps 3 and 5 can share a call.
