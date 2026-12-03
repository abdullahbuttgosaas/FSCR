# CHANGELOG: Manage Project Types: Capitalization Options

## 1.0.2 (2026-12-03, AA)
- Wrong sentence fixed (reported by the fresh F tester): COSTTYPE allowed B, which Oracle refuses with a plain SOURCE. COSTTYPE is now R only; the B refusal (empty message code) is listed under Prerequisites.
- `scripts/read_import_log.py` now prints messages whose Message Code is empty (the F tester could not see the cause).
- Re-test R: `FSCRT_AA_GF_PTCR`, ProcessId 100004744521450: PASS, no wrong sentence.

## 1.0.1 (2026-12-03, AA)
- Template wording fixed in v1.0.1 after the F tests (reported by testers of the same template): Step 2 'first command' when there was one; Step 4 '(see Prerequisites)' when no message is listed; Step 5 'every row_check line ends with CHECK: PASS'; row_check values not quoted (a value with a space, e.g. INDIRECT COST, split); work types scope sentence; first-export counts labelled.
- Fresh F: `FSCRT_AA_GF_PTCF`, ProcessId 100004744521430: FAIL (cost type B refused; see 1.0.2).

## 1.0.0 (2026-12-03, AA)
- First version. Own test `FSCRT_AA_GF_PTC3`, ProcessId 100004744523321: PASS. Earlier tries: FSCRT_AA_GF_PTC1 (100004744522723, try 1: PJF_SETUP_GRP_METHOD_MISSING, nothing created); FSCRT_AA_GF_PTC2 (100004744523292, try 2: PJF_SETUP_COST_TYPE_MISS, nothing created).

## Tester suggestions (not applied)
- Wrap each block in one bash script with variables at the top (zsh needs `bash -c`).
- Say the START date format (the export's StartDate column, e.g. 2026/01/01) and drop START where it is unused.
- Note that the import log counts only the top object ("1 rows") even when child rows are sent.
