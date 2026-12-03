# CHANGELOG - treasury-account-symbols
- 02/12/2026 Own test try 1 FSCRT_SS_GF_TA1: ProcessId 4507159 reported Succeeded 2/2, but the log shows "Completed with warnings": the row was skipped because its parent Federal Account Symbol (FedAccountSymbolTitle) does not exist. REST count 0, compare 0 added, 0 changed.
- Not loaded further: the parent Federal Account Symbol keys allow 3 + 4 characters (AgencyIdentifier, MainAccountCode), so no prefixed parent can be created. Skill written with the load steps marked GUESS.
