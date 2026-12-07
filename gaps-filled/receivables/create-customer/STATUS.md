task_code: AR_CREATE_CUSTOMER
task_name: Create Customer
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 10
minutes_to_test: 4
waiting_minutes: 6
fresh_claude_pass: yes (F passed first try; notes only added after, no re-test needed)
route: REST crmRestApi accounts POST (party Type ZCA_CUSTOMER + PrimaryAddress); read back by REST accounts and child PrimaryAddress
depends_on: none (a real US city in the geography)
test_records: customers GAPFILL_AB_AR14_CUST1 (party 133379), GAPFILL_AB_AR14_CUST2F (party 133380), each with one DALLAS TX address
notes: Party and address only: no REST resource for the Receivables customer account or account sites (customerAccounts, receivablesCustomerAccounts: HTTP 404); those stay on the page. FSM CSV not possible (catalog flag N, export makes no package). First POST with Address1 refused HTTP 400 (nothing created); AddressLine1 is the name.
