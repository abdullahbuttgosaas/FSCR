# CHANGELOG: Manage Receivables Reversal Reason to Category Mappings (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Notes added after the fresh test: Step 4 now says to check the after-export ZIP and use a new folder if none was made (the tester's first after-export made no ZIP and no error); later runs show other counts. Notes only; the F test had passed, so no re-test.

## 1.0.0 (2026-12-07, AB, batch 09)
- Written from the task export (1 CSV, 4 columns, 0 rows). REST standardLookups, commonLookups and setEnabledLookups showed no reversal reason, category or payment standard lookup; Oracle's guide page could not be reached (web agent): the meaning is GUESS.
- Own test: GAPFILL_AB_AR9_RR1 (NSF, ISO20022, N): ProcessId 100004744564069, 1 row processed, 0 failed; compare 0 -> 1, added 1, removed or changed 0.
- Fresh test (Sonnet, F): GAPFILL_AB_AR9_RR2F: ProcessId 100004743594800, PASS first try; read back by AB (1 -> 2, own row only).
