task_code: IBY_MANAGE_INTERNAL_PAYEES
task_name: Manage Internal Payees
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 10
minutes_to_test: 8
waiting_minutes: 12
fresh_claude_pass: yes (F passed; one wrong sentence fixed, R passed)
route: FSM CSV task import (IBY_INTERNAL_PAYEE.csv only); read back by export compare
depends_on: none for an inactive payee with no business unit assignment
test_records: payees GAPFILL_AB_AR11_IP2, GAPFILL_AB_AR11_IP3F, GAPFILL_AB_AR11_IP4R (inactive, no BU, no routing); IP1 refused, not created
notes: Ecappid is required (222 accepted). Business unit mapping, routing rules and default routes not tested. One after-export had no ZIP (WinError 10060), re-run. ProcessIds 100004743592621 (refused), 100004743595150 (own), 100004744564372 (F), 100004744565247 (R).
