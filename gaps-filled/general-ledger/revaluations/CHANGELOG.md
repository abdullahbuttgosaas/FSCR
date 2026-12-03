# CHANGELOG - revaluations
- 01/12/2026 Try 1 FSCRT_SS_GF_RE1: ProcessId 4502926 Failed, GL_REVAL_DAYS_TO_RL_FWD (days to roll forward blank). Nothing created.
- 01/12/2026 Try 2 FSCRT_SS_GF_RE2: ProcessId 4502932 Failed, JBO-27014 (FromCurrencyOptionCode, ConversionRateOptionCode, RangeModeFlag required). Nothing created.
- 02/12/2026 Try 3 FSCRT_SS_GF_RE3: ProcessId 4507180 Failed, GL_REVAL_FRM_CURR_OPT_COD (sent ALL). Nothing created.
- 02/12/2026 Try 4 FSCRT_SS_GF_RE4 (codes A / D / Y, one-account range, never run): ProcessId 4507194, Succeeded 2/2, compare PASS (2 rows, 0 changed).
- 02/12/2026 Fresh test FSCRT_SS_GF_RE5F: ProcessId 4507218, Succeeded 2/2, compare PASS (2 rows, 0 changed). No wrong sentence.
- Small fix: ledgersLOV command gets limit=500 (first page held only 25 of 68 ledgers). Open (GUESS): other currency/rate option codes; gain/loss accounts are not shown by the export.
