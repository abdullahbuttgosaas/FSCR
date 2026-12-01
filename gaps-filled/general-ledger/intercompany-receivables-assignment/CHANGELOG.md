# CHANGELOG - intercompany-receivables-assignment
- 01/12/2026 Try 1 with the disabled own type FSCRT_SS_GF_ITR: ProcessId 4502979, refused FUN_TRX_TYPE_NOT_FOUND "The transaction type doesn't exist"; nothing created.
- Diagnosis: the mapping only finds enabled types. Prerequisite created instead of editing the old type: new enabled type FSCRT_SS_GF_IT2 (ProcessId 4502992).
- Try 2 mapping for FSCRT_SS_GF_IT2 in an existing business unit, system-option customer and memo line: ProcessId 4502997, Succeeded, compare PASS (added 1, 0 changed).
- Fresh test (new enabled type FSCRT_SS_GF_IT3, 4503018; mapping 4503043): PASS, no wrong sentence.
- Tester note: the intercompany-transaction-types skill says "use N while testing"; this skill's Prerequisite 2 already says EnabledFlag Y explicitly. Not changed.
- Tester suggestions not applied: separate folders for the system-options export and the type (one ZIP per folder); ArMemoName goes into MemoLineName; AllowInvoicingFlag Y untested; add an inspect read-back step.
