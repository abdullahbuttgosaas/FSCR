# CHANGELOG

- 2026-12-03 v1.0.0 written by AB from the live export and own test GAPFILL_AB_CM3_TA1 (12 document lines copied from an existing rule set), ProcessId 100004743560289.
- 2026-12-03 fresh test F: GAPFILL_AB_CM3_TA2F, ProcessId 100004744521822, PASS (tester listed source rule sets with own code).
- 2026-12-03 v1.0.1: ta_rule_set_rows.py --list and the step to pick <SOURCE>; counts grow.
- 2026-12-03 R re-test: GAPFILL_AB_CM3_TA3R, ProcessId 100004744527028, PASS; wrong sentence reported: the log's 2 objects are the rule set and its Document object (not translation).
- 2026-12-03 v1.0.2: Rules sentence corrected.
- 2026-12-03 R2 re-test: GAPFILL_AB_CM3_TA4R, ProcessId 100004744526544, PASS, no wrong sentence.
- Tester suggestions not applied (each would need a re-test): --list could mark or skip prefix rule sets; say the document detail object reports '1 rows processed' though N lines are sent; say <TODAY> is a required helper argument.
