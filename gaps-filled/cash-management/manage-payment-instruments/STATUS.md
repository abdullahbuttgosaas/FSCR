task_code: ORA_CE_MANAGE_PAYMENT_INSTRUMENTS
task_name: Manage Payment Instruments
module: Cash Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 6
minutes_to_test: 5
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (ORA_CE_PAYMENT_INSTRUMENT_INFORMATION + _USE)
depends_on: own test legal entity (GAPFILL_AB_B14_LE*); CE_MANAGE_BANKS (own test bank)
test_records: GAPFILL_AB_C3_PI1 VISA/CARD USD on LE1 and BK1 (100004743512663, own test); GAPFILL_AB_C3_PI2F on LE2F and BK2F (100004744470504, fresh F (v1.0.0))
notes: Cash Management batch 03 (sitting 2). Own test PASS first try (0 -> 1, compare PASS). Payables use N, pooling N, no business unit use, no GL accounts, no card number. Network and type codes VISA/CARD were accepted and stored, but their lookups (ORA_CE_PAYMENT_NETWORK_TYPE, ORA_CE_PAYMENT_INSTRUMENT_TYPE) cannot be read by REST, so the skill labels them GUESS. No REST resource (assessment). F PASS (1 -> 2; first after-export gave no ZIP, re-run per skill), no wrong sentence; I read PI2F back in the tester's export. Suggestions NOT applied: tidy the row-count sentence; retry hint in Step 4; ZIP line prints the RUN path.
