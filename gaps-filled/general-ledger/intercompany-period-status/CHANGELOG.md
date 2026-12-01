# CHANGELOG - intercompany-period-status
- 01/12/2026 Read-only: system options export has no intercompany calendar (UserPeriodSetName empty); period-status export 0 rows.
- Try 1: own disabled type FSCRT_SS_GF_ITR, test calendar, Dec-26, status O -> ProcessId 4502967, Succeeded, log "1 rows were processed, 0 failed".
- Read back: after-export compare added 0, changed 0; REST intercompanyPeriodStatuses / intercompanyPeriods -> 404. Not verifiable.
- Status failed (cause: no read-back possible without an intercompany calendar in the shared system options). Next step in STATUS.md.
