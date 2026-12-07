task_code: ORA_JL_MANAGE_BANK_COLLECTION_DOCUMENT_UPDATE_CODES_FOR_BRAZIL
task_name: Manage Bank Update Codes for Brazil
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 10
minutes_to_test: 5
waiting_minutes: 10
fresh_claude_pass: yes (F passed by read-back after a status-poll timeout; notes only added after, no re-test needed)
route: FSM CSV task import (ORA_JL_AR_BANK_ADJUSTMENT_CODE.csv); read back by second export and compare
depends_on: an own Brazilian bank (made by REST cashBanks POST in Step 0)
test_records: bank GAPFILL_AB_AR16_BRBK1 (party 133381, bank number 987); codes 91 (GAPFILL_AB_AR16_OC1) and 95 (GAPFILL_AB_AR16_OC2F)
notes: No Brazilian bank existed (20 US banks), so an own test bank was made by REST (HTTP 201). Only REMITTANCE / REMITTANCE type loaded. In the fresh test the import status poll timed out (connection), the read-back proved the row; the skill now says what to do then.
