# CHANGELOG: Manage Project Transaction Sources: Cross-Charge Indicator

## 1.0.1 (2026-12-03, AA)
- Template wording fixed in v1.0.1 after the F tests (reported by testers of the same template): Step 2 'first command' when there was one; Step 4 '(see Prerequisites)' when no message is listed; Step 5 'every row_check line ends with CHECK: PASS'; row_check values not quoted (a value with a space, e.g. INDIRECT COST, split); work types scope sentence; first-export counts labelled.
- Re-test R: `FSCRT_AA_GF_TSR`, ProcessId 100004744521407: PASS, no wrong sentence.

## 1.0.0 (2026-12-03, AA)
- First version. Own test `FSCRT_AA_GF_TS1`, ProcessId 100004744522939: PASS.
- Fresh F: `FSCRT_AA_GF_TSF`, ProcessId 100004744524105: PASS.

## Tester suggestions (not applied)
- Wrap each block in one bash script with variables at the top (zsh needs `bash -c`).
- Say the START date format (the export's StartDate column, e.g. 2026/01/01) and drop START where it is unused.
- Note that the import log counts only the top object ("1 rows") even when child rows are sent.
