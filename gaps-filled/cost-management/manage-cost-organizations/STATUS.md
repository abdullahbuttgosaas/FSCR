task_code: CST_MANAGE_COST_ORGANIZATIONS
task_name: Manage Cost Organizations
module: Cost Management
status: tested
filled_by: AB
date: 2026-12-03
minutes_to_write: 8
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0 FAIL on the code length; fixed v1.0.1; R v1.0.1 PASS, no wrong sentence)
route: FSM CSV (task-level export and import); read-back export compare and REST
depends_on: a legal entity of your own (common-features/test-legal-entity; GAPFILL_AB_B14_LE1 used)
test_records: GAPFILL_AB_CM4_CO1 (own test, 100004744527018); GAPFILL_AB_CM4_CO2F code GAPFILL_AB_CM4_C2F (fresh F v1.0.0 after 2 refused tries, 100004744526580); GAPFILL_AB_CM4_C3R (R v1.0.1, 100004743560499)
notes: Cost Management batch 04 (sitting 2). Fresh F found a wrong limit: the cost organization code (OrgInformation2) takes at most 18 characters; a 19-character code is refused with FND_CMN_REQ_ATTRIB_API_SERV 'You must provide a value for the Cost Organization Code attribute'. Fixed in v1.0.1 (limit 18, --max-len OrgInformation2=18, rule for the error); R PASS. Compares PASS (own: cost organizations 14 -> 15; F: 15 -> 16; R: 16 -> 17; existing changed 0). REST costOrganizations count 1 (own, F and R). Minutes are batch shares.
