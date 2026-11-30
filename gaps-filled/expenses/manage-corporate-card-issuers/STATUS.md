task_code: EXM_MANAGE_CORPORATE_CARD_ISSUERS
task_name: Manage Corporate Card Issuers
module: Expenses
status: screen-only
filled_by: AB
date: 2026-11-30
minutes_to_write: 4
minutes_to_test: 8
waiting_minutes: 4
fresh_claude_pass: n/a (screen-only, nothing created)
route: none that can create an issuer (the CSV only references an existing issuer party; REST hubOrganizations refuses the usage); page only
depends_on: none
test_records: none created (refused tries GAPFILL_AB_E4_ISS1 ProcessId 100004743493334, ISS2 100004743491793, ISS3 100004743491872: 0 rows processed each; REST POST ISS4 HTTP 400)
notes: Expenses batch 04 (sitting 2). screen-only: the CSV route exists (export flag Y, 7 files) but is proven unable to create a new issuer. Proof (2026-11-30, read only except the refused tries): (1) Read-only export of EXM_MANAGE_CORPORATE_CARD_ISSUERS: 7 files; the metadata names only 2 business objects, EXM_CORPORATE_CARD_ISSUER and ORA_EXM_SETUP_PARTY_REFERENCE, both on node /SetupPartyReferenceVO with IncludeExternalDataFlag Y (a reference to an existing party). The export lists the 1 issuer party of the environment (REST hubOrganizations q=PartyUsageCode='CREDIT_CARD_PROVIDER' count 1; usage and site CreatedByModule AP_SUPPLIERS_API). (2) Three imports of a new issuer row: try 1 row in EXM_CORPORATE_CARD_ISSUER.csv only (ProcessId 100004743493334); try 2 the same row also in ORA_EXM_SETUP_PARTY_REFERENCE.csv (100004743491793); try 3 (round trip) every column of the working issuer row copied, only name, site name and numbers changed (100004743491872). Each: both objects 'Completed successfully' but 'A total of 0 rows were processed' and the after-export compare shows added 0, removed 0, changed 0; REST hubOrganizations q=OrganizationName LIKE 'GAPFILL_AB_E4%' count 0. (3) REST POST hubOrganizations with PartyUsageCode CREDIT_CARD_PROVIDER and an address (GAPFILL_AB_E4_ISS4): HTTP 400 ZCH-105165 'The operation can't assign the party usage code to the party because the party usage doesn't support an unconditional assignment'; nothing created. (4) No Expenses REST resource for issuers (assessment 2026-11-30: expenseCardIssuers, expenseCorporateCardIssuers, corporateCardIssuers, cardIssuers all HTTP 404). Cause: issuers are made only by the page's own API (AP_SUPPLIERS_API); the CSV only references them. Next step if wanted: a person creates one test issuer on the page (PREFIX name, site name without a trailing space); that also unblocks Manage Corporate Card Programs.
