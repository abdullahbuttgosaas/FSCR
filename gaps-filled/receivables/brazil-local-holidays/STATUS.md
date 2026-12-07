task_code: ORA_JL_MANAGE_LOCAL_HOLIDAYS_FOR_BRAZIL
task_name: Manage Local Holidays for Brazil
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 8
minutes_to_test: 5
waiting_minutes: 10
fresh_claude_pass: yes (F passed first try; notes only added after, no re-test needed)
route: FSM CSV task import (ORA_JL_BUSINESS_DAY_CAL.csv); read back by second export and compare
depends_on: none
test_records: SP / SAO PAULO (GAPFILL_AB_AR16_HOL1), RJ / RIO DE JANEIRO (GAPFILL_AB_AR16_HOL2F)
notes: City calendar row only (State, City, Description); holiday dates are not in the export (GUESS: page or job). Export status COMPLETED_WARNINGS but the CSV is complete. Key State + City (GUESS).
