task_code: ORA_RCS_ASSOCIATE_CUSTOMER_WITH_INVENTORY_ORGANIZATION
task_name: Associate Customer with Inventory Organization
module: Inventory Management
status: tested
filled_by: AB
date: 2026-12-07
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (F v1.0.0 PASS on its 2nd import try (100004743591799; try 1 100004744562533 refused, a person-type account); R v1.0.1 PASS first try (100004744557872); v1.0.2 adds only a data note after R (where to look when the listed accounts are used up), no re-test needed)
route: FSM CSV task-level import (ORA_RCS_CUSTOMER_AS_ORGANIZATION_FOR_INTERNAL_MATERIAL_TRANSFER.csv), links one test customer account (company type, linked to no organization) to an own organization; read back by export compare and a REST read of the account (unchanged)
depends_on: INV_MANAGE_INVENTORY_ORGANIZATIONS (own test organization); a test customer account of a company party, linked to no organization (no REST route creates customer accounts)
test_records: own: GAPFILL_AB_IN6_O1 linked to team test account 22050 (100004743591567); tester F: GAPFILL_AB_IN6_O3 + test account 22051 (100004743591799); tester R: GAPFILL_AB_IN6_O4 + test account 21541 (100004744557872)
notes: Inventory Management batch 13 (sitting 7, AB). The link is stored with the organization; each linked customer account's LastUpdateDate was the same before and after (own test, F, R). No customer account was created (REST customerAccounts, hubCustomerAccounts, customerAccountsLOV: HTTP 404); existing test accounts were only referenced. Tester F found a gap: a person-type account is refused ('Valid PartyId is not available so skipping the row'; check_import_log prints an empty Message Text) -> fixed in 1.0.1, R passed first try. R used a ZZ_TEST_ company test account because the FSCRT_ company accounts were all linked by then: judged a data note, not a wrong sentence (R finished without help) -> 1.0.2 note. Claude read back F and R records (export compare PASS, customer unchanged).
