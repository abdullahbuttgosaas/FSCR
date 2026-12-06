# CHANGELOG: Manage Shipping Parameters (GoSaaS gap fill)

Batch 11, sitting 6, AB. Own test: GAPFILL_AB_IN6_O1 (100004744556253; tries 100004744550877, 100004743578549, 100004743589150 refused: WeightUomClass, PickSequenceRuleId, GroupByFobFlag required; then column compare with working row M000). Fresh tests: F v1.0.0 PASS (100004743579989); R v1.0.1 PASS (100004744559488); R2 v1.0.2 PASS (100004744559595); R3 v1.0.3 PASS (100004744561962); R4 v1.0.4 PASS (100004743591409).

## 1.0.4 (2026-12-06)
- Group-by flags sentence, counts marked as of 2026-12-06.
- Failed export: the `.out` file says why, look for an `error` line (it can be the first line); stop rule only for one-row-per-organization tasks; `Submitted By` note; run folders of other skills: write the sub-folder for `<RUN>`.
- Final.
## 1.0.3 (2026-12-06)
- Step 4 export written out with a `want 1` check; stop if `<ORG>` already has a row; rename `import` before a second try; Prerequisite wording.
## 1.0.2 (2026-12-06)
- Check of the pick rule names and currency with `inspect_export.py --grep` (VERIFIED 8 / 5 / 11 matches).
- Same-folder retry of a failed export with `ls | wc -l`; zero-match line; Step 4 export in full; import that never started / dropped connection / result by ProcessId.
## 1.0.1 (2026-12-06)
- Task-specific fixes from the first fresh test.
## 1.0.0 (2026-12-06)
- First version: one row for an own organization through the FSM CSV, export compare read-back.
