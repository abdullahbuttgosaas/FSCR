# CHANGELOG: Manage AutoInvoice Line Ordering Rules

- 2026-11-30 written; own test FSCRT_AM_GF_LO1, import ProcessId 100004743468996: 1 rule + 1 order-by row added, 0 removed or changed.
- 2026-11-30 fresh test (FSCRT_AM_GF_LOF): PASS, ProcessId 100004744444619. Two wrong sentences reported and fixed: the audit-column list (these CSVs have only CreatedBy and LastUpdatedBy) and "INTERFACE_LINE_ATTRIBUTE1..8" (ATTRIBUTE4 is not in the export).
- 2026-11-30 retest (FSCRT_AM_GF_LOR): PASS, ProcessId 100004743490212; no wrong sentence.
- Suggestions not applied: export prints "StatusCode: (unknown)" when it worked; note the 3 free characters after a 12-character prefix.
