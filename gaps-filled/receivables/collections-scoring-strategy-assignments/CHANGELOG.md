# CHANGELOG: Manage Collections Scoring and Strategy Assignments (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Note added after the fresh test: the business unit can also be read from the Name column of a non-seeded row of this export. Note only; the F test had passed, so no re-test.
- Tester suggestions not applied: S and H are already defined from GAPS; wildcard expansion works in Git Bash.

## 1.0.0 (2026-12-07, AB, batch 09)
- Written from the task export (3 seeded rows, one per business level) and Oracle's refusals.
- Try 1 GAPFILL_AB_AR9_SA1 (no business unit, no profile class): refused "You must enter the Business Unit attribute" (ProcessId 100004743594650); export proved nothing created.
- Try 2 GAPFILL_AB_AR9_SA2 (Name = business unit): refused "You must enter the Profile Class attribute" (ProcessId 100004744562854); export proved nothing created.
- Try 3 GAPFILL_AB_AR9_SA3 (Name1 = DEFAULT): PASS, ProcessId 100004743594760; compare 3 -> 4, added 1, removed or changed 0.
- Fresh test (Sonnet, F): GAPFILL_AB_AR9_SA4F: ProcessId 100004744562901, PASS first try; read back by AB (4 -> 5, own row only).
