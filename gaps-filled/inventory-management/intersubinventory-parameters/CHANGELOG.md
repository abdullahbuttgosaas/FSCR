# CHANGELOG: Manage Intersubinventory Parameters (GoSaaS gap fill)

Batch 11, sitting 6, AB. Own test: GAPFILL_AB_IN6_O1 GFAB1 -> GFAB2 (100004743589048; try 1 100004743578508 refused: StartDate required). Fresh tests: F v1.0.0 PASS (100004744559017); R v1.0.1 PASS (100004744557086); R2 v1.0.2 PASS (100004744556884); R3 v1.0.3 PASS (100004744560830); R4 v1.0.4 PASS (100004743591026).

## 1.0.4 (2026-12-06)
- Failed export: the `.out` file says why, look for an `error` line (it can be the first line); stop rule only for one-row-per-organization tasks; `Submitted By` note; run folders of other skills: write the sub-folder for `<RUN>`.
- Final.
## 1.0.3 (2026-12-06)
- Step 4 export written out with a `want 1` check; stop if `<ORG>` already has a row; rename `import` before a second try; Prerequisite wording.
## 1.0.2 (2026-12-06)
- Same-folder retry of a failed export with `ls | wc -l`; zero-match line; Step 4 export in full; import that never started / dropped connection / result by ProcessId.
## 1.0.1 (2026-12-06)
- Pair check moved to Step 1 (it was in the Prerequisites, before the export).
- Task-specific fixes from the first fresh test.
## 1.0.0 (2026-12-06)
- First version: one row for an own organization through the FSM CSV, export compare read-back.
