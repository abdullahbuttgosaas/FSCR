task_code: CE_MANAGE_BANK_ACCOUNTS
task_name: Manage Bank Accounts
module: Cash Management
status: failed
filled_by: AB
date: 2026-12-01
minutes_to_write: 7
minutes_to_test: 9
waiting_minutes: 14
fresh_claude_pass: n/a (failed, nothing created)
route: FSM CSV (CE_BANK_ACCOUNT_INFORMATION + 7 child files); REST cashBankAccounts POST also tried
depends_on: own test legal entity GAPFILL_AB_B14_LE1, own bank GAPFILL_AB_C1_BK1 and branch GAPFILL_AB_C1_BR1; Cash Manager data access to the legal entity for the signed-in user (missing)
test_records: none created. Tries for GAPFILL_AB_C3_BA1: 1 REST POST network error before connecting (cashBankAccountsLOV checked over 10 minutes: not there); 2 REST POST HTTP 400; 3 CSV ProcessId 100004743506456 refused; 4 CSV ProcessId 100004743506599 refused
notes: Cash Management batch 03 (sitting 2). failed. Cause (proven as far as our access allows, 2026-12-01): Oracle does not accept our own legal entity GAPFILL_AB_B14_LE1 as the bank account owner. REST POST cashBankAccounts: 'HTTP 400: The value of the attribute AccountOwnerOrgId isn't valid.' CSV try 3: JBO-27014 AccountOwnerOrgId, AccountOwnerPartyId, AccountClassification, BankBranchNameT required; try 4 with AccountClassification INTERNAL, BankBranchNameT and the LE name in Name and LegalEntityNameT: still JBO-27014 AccountOwnerOrgId and AccountOwnerPartyId. The legal entity exists (legalEntitiesLOV count 1) and the same legal entity was accepted as owner of a payment instrument the same day, so the check is specific to bank accounts. REST dataSecurities: 0 grants on GAPFILL_AB_B14_LE1, while other legal entities hold Cash Manager grants; the test user sees 0 bank accounts in cashBankAccounts and in the export while cashBankAccountsLOV lists 20, so even a created account could not be read back. No round trip possible (export 0 rows, no working record visible). Next step: AB decides whether the test user may get a Cash Manager data access grant on GAPFILL_AB_B14_LE1 (REST dataSecurities; granting a real user data access is outside the gap-fill rules), then re-run skill Step 3 once (try-4 row) and read back by REST cashBankAccounts.
