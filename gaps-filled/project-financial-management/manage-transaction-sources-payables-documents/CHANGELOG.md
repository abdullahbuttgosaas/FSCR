# CHANGELOG: Manage Project Transaction Sources: Payables Documents

## 1.0.0 (2026-12-07, AA)
- First version (template of sitting 7 (`scripts/gen/gen_s9_skills.py` + `s9_tasks.py`)). Own test `FSCRT_AA_GF_PD2`, ProcessId 100004744566813: PASS. Earlier tries: FSCRT_AA_GF_PD1 (100004744567891, try 1 with the documents' own AcctSourceCode AP_INV: PJF_SETUP_PJC_DOC_ACCT_SRC_ERR, nothing created).
- Fresh F: `FSCRT_AA_GF_PDF`, ProcessId 100004743599351: PASS; reported wrong sentence: Prerequisite 1 said the Payables documents carry AP_INV; the Payment document carries AP_PAY.

## 1.0.2 (2026-12-07, AA)
- Fixed: Prerequisite 1 now names AP_PAY for the Payment document beside AP_INV; Step 2 says SOURCE is fixed and only confirmed; Step 3 says the builder may print the files in another order.
- Fresh R: `FSCRT_AA_GF_PDR`, ProcessId 100004744568541: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Say the builder may print the files in another order (applied in 1.0.2).
- Do not expect ProcessIds to increase over time.
- Give the expected document count of SOURCE (6) in Step 1.
- Say in Step 5 that the source after-count is the before-count plus 1.
