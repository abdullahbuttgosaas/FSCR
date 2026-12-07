task_code: AR_MANAGE_RECEIVABLES_ACTIVITIES
task_name: Manage Receivables Activities
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 8
minutes_to_test: 6
waiting_minutes: 8
fresh_claude_pass: yes (F passed first try; notes only added after, no re-test needed)
route: FSM CSV task import (AR_RECEIVABLES_ACTIVITY.csv, one new row)
depends_on: an existing business unit and its ledger name (read from the export)
test_records: GAPFILL_AB_AR9_RA1, GAPFILL_AB_AR9_RA2F (type ADJUST, AccountingAffectFlag N, Status I)
notes: Non-accounting ADJUST activity needs no GL account; loaded inactive. No REST resource (receivablesActivities HTTP 404): export compare is the proof. ProcessIds 100004743594666 (own), 100004744564082 (fresh F).
