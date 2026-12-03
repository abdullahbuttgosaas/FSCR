task_code: AP_MANAGE_DISTRIBUTION_SETS
task_name: Manage Distribution Sets
module: Payables
status: tested
filled_by: AK
date: 2026-11-26
minutes_to_write: 9
minutes_to_test: 9
waiting_minutes: 7
fresh_claude_pass: yes (fresh F passed; wrong sentence about the account line breaks fixed; retest R passed with no wrong sentence)
route: FSM setup CSV import, AP_DISTRIBUTION_SET.csv + AP_DISTRIBUTION_SET_LINE.csv in one package; REST read-back payablesDistributionSets
depends_on: an existing business unit and its ledger (REST finBusinessUnitsLOV, ledgersLOV); a valid charge account of that ledger
test_records: FSCRT_AK_GF_DSET2; FSCRT_AK_GF_DSET3; FSCRT_AK_GF_DSET1F; FSCRT_AK_GF_DSET1R
notes: EnterpriseId required on the header (without it AP_AT_LEAST_ONE_CHILD); DSET2 is the round-trip proof (0% skeleton); try 1 FSCRT_AK_GF_DSET1 refused, nothing created
