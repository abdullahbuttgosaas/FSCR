# CHANGELOG: Manage Work Types: Billing Indicator

## 1.0.1 (2026-12-03, AA)
- Template wording fixed in v1.0.1 after the F tests (reported by testers of the same template): Step 2 'first command' when there was one; Step 4 '(see Prerequisites)' when no message is listed; Step 5 'every row_check line ends with CHECK: PASS'; row_check values not quoted (a value with a space, e.g. INDIRECT COST, split); work types scope sentence; first-export counts labelled.
- Re-test R: `FSCRT_AA_GF_WTBR`, ProcessId 100004744519627: PASS, no wrong sentence.

## 1.0.0 (2026-12-03, AA)
- First version. Own test `FSCRT_AA_GF_WTB2`, ProcessId 100004744520983: PASS. Earlier tries: FSCRT_AA_GF_WTB1 (100004744522845, try 1: JBO-27014 TpAmtTypeCode is required, nothing created).
- Fresh F: `FSCRT_AA_GF_WTBF`, ProcessId 100004743559036: PASS.

## Tester suggestions (not applied)
- Wrap each block in one bash script with variables at the top (zsh needs `bash -c`).
- Say the START date format (the export's StartDate column, e.g. 2026/01/01) and drop START where it is unused.
- Note that the import log counts only the top object ("1 rows") even when child rows are sent.
