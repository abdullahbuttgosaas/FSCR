task_code: IBY_MANAGE_FLEXFIELDS:_FUNDS_CAPTURE
task_name: Manage Funds Capture Flexfields
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 8
minutes_to_test: 6
waiting_minutes: 7
fresh_claude_pass: yes (F passed first try; notes only added after, no re-test needed)
route: FSM CSV task import (descriptive flexfield package; parent row unchanged from the export, context + segment new)
depends_on: an IBY descriptive flexfield (IBY_PAYMENT_METHODS, read live by REST descriptiveFlexfields)
test_records: contexts GAPFILL_AB_AR9_FCX1, GAPFILL_AB_AR9_FCX2F (+ segments FSG1, FSG2F) on IBY_PAYMENT_METHODS, disabled
notes: Case B (flexfield already listed: shares the IBY export scope with the Payables disbursement and connectivity flexfield tasks); ATTRIBUTE1 registered; compare RESULT PASS; EnabledFlag N; DEPLOYED before and after, no deploy run. ProcessIds 100004744562840 (own), 100004743592354 (fresh F).
