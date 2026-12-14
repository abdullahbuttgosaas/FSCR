task_code: IBY_MANAGE_PAYMENT_PROCESS_PROFILES
task_name: Manage Payment Process Profiles
module: Payables
status: tested
filled_by: AK
date: 2026-12-07
minutes_to_write: 9
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (fresh F passed first try, no wrong sentence)
route: FSM setup CSV import, ORA_IBY_PAYMENT_PROCESS_PROFILE.csv + 8 child CSVs (clone of a non-seeded profile with scripts/clone_ppp_rows.py); REST read-back paymentProcessProfilesLOV
depends_on: IBY_MANAGE_PAYMENT_METHODS (the payment method the usage rule names); a non-seeded profile with an existing format (e.g. seeded check format IBY_PAY_CHK_STANDARD_1) to clone
test_records: FSCRT_AK_GF_PPP1; FSCRT_AK_GF_PPP1F
notes: usage restricted to one own test payment method (ApplicableValueTo), so the new profile is never chosen for other payments; electronic profiles with transmission or payment system not tested
