task_code: ORA_RCS_ASSOCIATE_SOURCE_ORGANIZATION_WITH_INVENTORY_ORGANIZATION
task_name: Associate Source Organization with Inventory Organization
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 10
minutes_to_test: 11
waiting_minutes: 11
fresh_claude_pass: yes (F v1.1.0 PASS (100004743590807)); v1.1.1 adds only notes suggested by the tester (row count grows, name equals code), no re-test needed
route: FSM CSV ORA_RCS_SOURCE_ORGANIZATION.csv (task export + import); read back by REST inventoryOrganizations/<id>/child/invOrgParameters and export compare
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (two own test organizations); INV_MANAGE_INTERORGANIZATION_PARAMETERS (shipping network source -> destination, VERIFIED required)
test_records: own: GAPFILL_AB_IN6_O2 <- GAPFILL_AB_IN6_O1 (100004744563078); tester F: GAPFILL_AB_IN6_O4 <- GAPFILL_AB_IN6_O3 (100004743590807). Sitting 6 tries created nothing.
notes: Inventory Management batch 15 (sitting 8, AB), retry of the failed card of sitting 6 (asked by AB). Cause of the sitting 6 failure proven: no shipping network from source to destination. Same row as sitting 6 try 2 (O2 <- O1), with the network O1 -> O2 now present (made in sitting 7): OK, 1 row. REST: SourceType 1, SourceOrganizationCode GAPFILL_AB_IN6_O1; export compare PASS (5 -> 6, existing changed 0). Tester F used the network O3 -> O4 (sitting 7): PASS; Claude read back O4 by REST (SourceType 1, source O3). First before-export lost the connection (WinError 10060) and was run again.
