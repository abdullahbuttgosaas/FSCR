task_code: ORA_JL_MANAGE_BANK_INSTRUCTIONS_FOR_BRAZIL
task_name: Manage Bank Instructions for Brazil
module: Receivables
status: failed
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 8
minutes_to_test: 12
waiting_minutes: 15
fresh_claude_pass: n/a (failed)
route: FSM CSV task import (ORA_JL_AR_BANK_INSTRUCTION.csv, BankInstructionService)
depends_on: a Brazilian bank (own test bank made by REST cashBanks)
test_records: none created (3 refused tries, after-export 0 rows)
notes: 3 tries on own Brazil test bank GAPFILL_AB_AR16_BRBK1 (bank number 987, party 133381): try 1 (code 91) JBO-27020 set method for EnableBoolean cannot be resolved (left empty); try 2 (code 92, EnableBoolean true) JBO-26041 generic SQL error; try 3 (code 93, + PartyId) same JBO-26041. After-export 0 rows: nothing created. Likely cause (GUESS): BankInstructionType '1' is not a valid type, or another hidden mandatory column. Next step: make one bank instruction on the page for the test bank, export it to read the real type value and filled columns, then one last import.
