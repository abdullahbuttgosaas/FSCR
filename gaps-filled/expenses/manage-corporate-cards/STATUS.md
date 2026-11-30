task_code: EXM_MANAGE_CORPORATE_CARDS
task_name: Manage Corporate Cards
module: Expenses
status: failed
filled_by: AB
date: 2026-11-30
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 2
fresh_claude_pass: no (failed: nothing to test; the skill holds read-only checks only)
route: none the test user can run: own task CSV flag N (export refused); REST expenseCreditCardTransactions is GET only; GUESS: cards come from an issuer transaction file upload + Upload Corporate Card Transactions process
depends_on: EXM_MANAGE_CORPORATE_CARD_PROGRAMS (failed: no own card program), uploadFileToUcm for the test user (refused)
test_records: none (read-only checks: own export refused; REST describe GET only; 6 REST names HTTP 404)
notes: Expenses batch 07 (sitting 4). FAILED, nothing created. Try 1: read-only export of EXM_MANAGE_CORPORATE_CARDS refused ('CSVExportImportSupportedFlag: N', no ZIP). Try 2: REST expenseCreditCardTransactions GET 200 (0 rows) and describe lists only GET for collection and item (no POST). Try 3: other REST names all HTTP 404 (expenseCorporateCards, corporateCards, expenseCreditCards, expenseCards, expenseCardholders, expenseCorporateCardholders). Proven cause: no CSV, no REST create; the file route needs an own card program (card programs failed: 'Card Issuer Site' refusal) and a file upload (uploadFileToUcm refused for the test user, Sourcing evidence). A card in a real program would reach real people and payables, so it is not tried. Next step: a person creates a test card issuer (site name with no trailing space), reruns manage-corporate-card-programs, then the admin allows uploadFileToUcm or a person uploads one test transaction file; then write and test the load steps.
