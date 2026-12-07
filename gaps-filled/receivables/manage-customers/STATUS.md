task_code: AR_MANAGE_CUSTOMERS
task_name: Manage Customers
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 8
minutes_to_test: 4
waiting_minutes: 5
fresh_claude_pass: yes (F passed; one wrong sentence fixed, R passed)
route: REST crmRestApi accounts GET + PATCH on own test customer (Comments); read back by REST
depends_on: a test customer of your own (gap skill create-customer)
test_records: Comments changed on own customers GAPFILL_AB_AR14_CUST1 (own test and F) and GAPFILL_AB_AR14_CUST2F (R)
notes: Own records only (Step 1 stops unless the name starts with PREFIX). Account and site changes not reachable by REST (404). FSM CSV not possible (catalog flag N).
