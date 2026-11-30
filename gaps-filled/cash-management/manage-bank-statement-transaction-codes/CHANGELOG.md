# Changelog: Manage Bank Statement Transaction Codes (GoSaaS gap fill)

- 1.0.0 (2026-11-30, AB): written after own test `GAPFILL_AB_C1_TC1` ProcessId 100004743505101. Fresh F `GAPFILL_AB_C1_TC2F` ProcessId 100004743499792: PASS with wording notes.
- 1.0.1 (2026-12-01, AB): key sentence matches the builder (refuses NAME with any type); name-length sentence corrected (17 and 18 characters accepted, maximum unknown); counts grow; ProcessIds not in time order. Re-test R `GAPFILL_AB_C1_TC3R` ProcessId 100004743500928: PASS, no wrong sentence.
- Tester suggestions not applied: Step 1 free check on TrxCode only; print column count; say approval can be given in advance.
