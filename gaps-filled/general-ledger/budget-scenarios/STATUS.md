task_code: GL_DEFINE_BUDGET
task_name: Define Budget Scenarios
module: General Ledger
status: tested
filled_by: SS
date: 26/11/2026
minutes_to_write: 10
minutes_to_test: 6
waiting_minutes: 6
fresh_claude_pass: yes (BS1F pass with 2 wrong sentences, fixed; BS1R pass)
route: REST POST valueSets/{code}/child/values (CSV route would re-send the seeded value set row: not allowed)
depends_on: the scenario value set (seeded Accounting Scenario)
test_records: FSCRT_SS_GF_BS1, FSCRT_SS_GF_BS1F (ValueId 454618), FSCRT_SS_GF_BS1R (ValueId 454619)
notes: No FSM ProcessId (REST route). The CSV attempt with the parent row was stopped before upload: re-sending an existing record breaks the pack rule. Minutes approximate.
