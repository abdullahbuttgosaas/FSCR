task_code: PJC_UPDATE_PAYABLES_ACCOUNT_RULES
task_name: Update Payables Account Rules
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS, wording fixed, fresh R PASS)
route: FSM CSV (XLA_ADR_RULE + DETAIL + TRANSLATION), round trip: copy of one working rule under a new code; read-back by second export
depends_on: an existing enabled account rule of the application with exactly one detail row and no condition rows (to copy)
test_records: GAPFILL_AB_PF17_AP1 (ProcessId 100004744542036); GAPFILL_AB_PF17_AP1F (100004744543119, fresh F); GAPFILL_AB_PF17_AP1R (100004743575939, fresh R)
notes: Batch 17. First try passed. Built with clone_record_package.py from AB's own export of this task. Fresh test: F passed; testers' fixes applied (counts grow, which rule to pick, grep for NAME); R after the fixes. Unapplied suggestions: say that grep exits 1 when it prints 0; say that earlier test rules show as 'no'.
