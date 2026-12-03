# CHANGELOG - intercompany-ledger-balancing-options
- 01/12/2026 Own test try 1 (source FSCRT_SS_GF_JS1, category FSCRT_SS_GF_JC1): ProcessId 4504081 Failed, FUN_ACCT_CLEARING_OPT_INVALID (ClearingOption and ManyToManyOption codes swapped). Nothing created.
- 02/12/2026 Codes read from standardLookups FUN_INTRA_ACCT_CLEAR_OPT / FUN_INTRA_ACCT_M_M_OPT / FUN_INTRA_ACCT_BAL_OPT. Try 2: ProcessId 4507092, Succeeded 1/1, compare PASS (1 row, 0 changed). Skill written from the run files.
- 02/12/2026 Fresh test (JS1F/JC1F): ProcessId 4507136, Succeeded 1/1, compare PASS (1 row, 0 changed). No wrong sentence.
- Small fixes: one placeholder naming for the segment values; full path for inspect_export.py. Suggestions not applied: how to choose ledger and legal entity (still GUESS); exact key check instead of --match.
