# CHANGELOG: Manage Project Transaction Sources

## 1.0.0 (2026-12-07, AA)
- First version (template of sitting 7 (`scripts/gen/gen_s9_skills.py` + `s9_tasks.py`)). Own test `FSCRT_AA_GF_PS1`, ProcessId 100004744568235: PASS.
- Fresh F: `FSCRT_AA_GF_PSF`, ProcessId 100004744569039: PASS; reported wrong sentence: Prerequisite 1 implied every predefined document carries a non-PA AcctSourceCode (the Payroll documents already carry PA); Step 4 did not explain that the document 'rows processed' line counts 1 for 2 documents.

## 1.0.2 (2026-12-07, AA)
- Fixed: 1.0.1: Prerequisite 1 no longer implies every predefined document carries a non-PA code, and Step 4 says the document 'rows processed' line counts 1 for several documents (R test FSCRT_AA_GF_PSR, ProcessId 100004743598524, PASS). 1.0.2: AP_PAY named beside AP_INV, SOURCE called fixed in Step 2, builder print order noted (R test below).
- Fresh R: `FSCRT_AA_GF_PS2R`, ProcessId 100004744568576: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Say the builder may print the files in another order.
- Say SOURCE is fixed, so Step 2 only confirms it.
- Note that RUN must be empty (the unzip takes the first ZIP it finds).
- Note that the -c one-liners use single quotes (they break inside bash -c '...').
- Say the before-export lists earlier FSCRT test sources.
