task_code: AR_MANAGE_REVENUE_CONTINGENCY_ASSIGNMENT_RULES
task_name: Manage Revenue Contingency Assignment Rules
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 10
minutes_to_test: 6
waiting_minutes: 12
fresh_claude_pass: yes (F passed first try; a wrong count of log lines was corrected after, number only, no re-test needed)
route: FSM CSV task import (rule context row unchanged + new QUERY_GROUP + new disabled QUERY); built by scripts/rule_rows.py
depends_on: the seeded rule context AR_REVENUE_DEFERRAL_REASONS (sent unchanged); a real rule also needs a revenue contingency (AR_MANAGE_REVENUE_CONTINGENCIES)
test_records: rule sets GAPFILL_AB_AR10_QG1, GAPFILL_AB_AR10_QG2F with disabled rules GAPFILL_AB_AR10_Q1, GAPFILL_AB_AR10_Q2F
notes: Rules have no conditions and no result (not in the tested columns; GUESS: set on the page). Oracle fills a placeholder SelectStatement. Seeded context row changed 0 in both compares. First export had no ZIP (WinError 10060), re-run. ProcessIds 100004743593877 (own), 100004744564242 (fresh F).
