# CHANGELOG - accounting-automation
- 01/12/2026 Read-only export: one setup row, 3 seeded source exclusions, no ledger exclusions or notifications.
- Safe try: exclusion row for the own test source FSCRT_SS_GF_JS1 alone -> ProcessId 4502911, Succeeded, but the log says the object "was already processed" under the setup object; after-export compare added 0, changed 0. Nothing created.
- Status written (unsafe to test): loading needs the environment's single setup row re-sent (update of an existing shared record).
