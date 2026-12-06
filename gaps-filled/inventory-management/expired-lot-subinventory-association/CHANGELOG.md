# CHANGELOG: Associate Expired Lot Subinventories and Locators with Inventory Organizations (GoSaaS gap fill)

Batch 12, sitting 6, AB. Own test: GAPFILL_AB_IN6_O1 -> GFAB2 (100004743589389; FSCR stopped waiting, result fetched by ProcessId: OK; not imported twice). Fresh tests: F v1.0.0 PASS (100004743579980); R v1.0.1 PASS (100004744560484); R2 v1.0.2 PASS (100004744560795); R3 v1.0.3 PASS (100004743590207); R4 v1.0.4 PASS (100004743590286); R5 v1.0.5 PASS (100004744559698).

## 1.0.5 (2026-12-06)
- `mkdir -p` for the `<RUN>/sub` folder; pointer to the subinventory skill names its Prerequisite 2 too, then re-read `LocatorControl`; Step 2 bracket about a check removed (the note asks for none); expected `Total Objects Succeeded: 1`; privacy line names script output.
## 1.0.4
- Keep the OrganizationId from the Prerequisite 1 check (run again after creating the organization).
- Failed export: the `.out` file says why, look for an `error` line (it can be the first line); stop rule only for one-row-per-organization tasks; `Submitted By` note; run folders of other skills: write the sub-folder for `<RUN>`.
## 1.0.3 (2026-12-06)
- Step 4 export written out with a `want 1` check; stop if `<ORG>` already has a row; rename `import` before a second try; Prerequisite wording.
## 1.0.2 (2026-12-06)
- Subinventory and organization made in their own run folders.
- Same-folder retry of a failed export with `ls | wc -l`; zero-match line; Step 4 export in full; import that never started / dropped connection / result by ProcessId.
## 1.0.1 (2026-12-06)
- LocatorControl check for `<SUB>`; import may finish inside the wait.
- Task-specific fixes from the first fresh test.
## 1.0.0 (2026-12-06)
- First version: one row for an own organization through the FSM CSV, export compare read-back.
