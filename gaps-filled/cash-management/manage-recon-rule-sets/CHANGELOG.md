# Changelog: Manage Bank Statement Reconciliation Rule Sets (GoSaaS gap fill)

- 1.0.0 (2026-12-01, AB): written after own test `GAPFILL_AB_C2_RS1` ProcessId 100004743505263. Fresh F `GAPFILL_AB_C2_RS2F` ProcessId 100004744460473: PASS, 1 wrong sentence (NextRuleOrder 'every set shows this pattern').
- 1.0.1 (2026-12-01, AB): NextRuleOrder sentence corrected (send 2; read-back shows 3 for CSV-made sets; not a change). Re-test R GAPFILL_AB_C2_RS3R (100004744460555, re-test R (v1.0.1)).
- Tester suggestions not applied: inline check that the two rules exist; note that the build prints the RUN path.
